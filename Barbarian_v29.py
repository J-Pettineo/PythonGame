# Barbarian
# (c) 2017, Jeff Pettineo

from sys import exit
from random import randint
import time, re, os, pickle, collections, itertools, random
from Varlib import Varlib
from Fn import Fn
#from Barbarian_instructions import Barbarian_instructions 
from pprint import pprint

# NOTES ----------
# PICKLE INDIVIDUAL OBJECTS 
#  ERASE The entire ordered dict of hero items when monster wins 

class Scene(object):
	def enter(self):
		print "You enter."
		exit(1)

# ---------------------------- HERO CLASS ------------------------- # 
class Hero(object):
	#This holds the hero's stats
	#max/minstats
	maxbankbox = 40 
	maxcombat = 100
	mincombat = 20
	maxlife = 500
	max_ar = 100
	maxdodge = 100
	mindodge = 20
	maxpack = 40
	maxbase = 50
	maxenergy = 100
	minenergy = 0
	exhausted = False   
	
	#starting stats
	energy = 0
	wepdmg = 0
	life = 500
	armor = 0
	gold = 200
	dodge = 50
	combat = 50
	crit = 10
	maxcrit = 50
	num_attacks = 1
	
	#bonus stats
	bosseskilled = 0
	dungeondiff = 3
	monsterskilled = 0
	itemsfound = 0
	dungeonscleared = 0
	totalmoves = 0
	totaldamage = 0
	totalrounds = 0
	fame = 1200
	shame = 0 
	num_cards = 5
	
	retire = True 
	truestroke = True  
	simulatebattles = False  
	#regroup = False 
	#efficiency = Hero.fame/Hero.totalmoves
	
	firstwep = 'COPPER DAGGER'
	startingtown = Varlib.towns[randint(0, len(Varlib.towns)-1)]
	startingland = Varlib.homeland[randint(0, len(Varlib.homeland)-1)]
	startingmonster = Varlib.monsters[randint(0, len(Varlib.monsters)-1)]
	startingtrinket = Varlib.commonobjects[randint(0, len(Varlib.commonobjects)-1)]
	
	specials = ['STUN', 
	'SLASH',  
	'DOUBLESTRIKE', 
	'TRIPLESTRIKE', 
	'TRUESTROKE',
	'HEAL']
	
	
	possible_conditions = ['STUNNED', 'BLEEDING']
	conditions = []
	battledeck = []
	discards = []
	exiles = []
	hand = [] 
	battlestatus = [] 
	bankbox = []
	bankmoney = 0
	
	rank = collections.OrderedDict() 
	rank["Peon"] = 0
	rank["Wanderer"] = 100
	rank["Adventurer"] = 250 
	rank["Blademaster"] = 500
	rank["Knight"] = 1000
	rank["Champion"] = 2000
	rank["Titan"] = 5000
	rank["Paragon"] = 1000000000
	
	finalboss = False  
	pack = []
	activewep = {'Weapon': ''}
	armor_slots = {'Head': '', 'Body': '', 'Hands': '', 'Legs': '', 'Feet': ''}
	armor_slots = collections.OrderedDict(armor_slots)
	
	@staticmethod
	def herostats():
		print """
		YOUR STATUS:
		ARMOR: \t%d
		GOLD: \t%d
		DODGE: \t%d
		COMBAT: \t%d
		LIFE: \t%d
		FAME: \t%d
		CRIT: \t%d""" % (Hero.armor, 
		Hero.gold, 
		Hero.dodge, 
		Hero.combat, 
		Hero.life,
		Hero.fame,
		Hero.crit)
		
class Boss(Hero):
	pass
		
class Intro(Scene):
		
	def enter(self):
		
		Fn.clearscreen() 
		print """
		**********************************************************************************************
		**** Welcome to "Barbarian" ****
		(c) 2017 by Jeff Pettineo 
			
		You were born in the land of %s. As a child you dreamed of slaying %ss.
		Instead, you had to settle to work on your parents' farm, %s %s. 
		One day, a horde of %s %ss stole your collection of fine antique %s. 
		Fueled by revenge, you pick up your favorite %s and journey to the town of %s.
		
		Your goal: amass 2000 fame and exact revenge on the %s leader 
		who stole your fine antique %s.
		
		You earn fame by travelling to dungeons and defeating the denizens within ... 
		Use the menu to make your choices. Visit the Inn to heal and for more detailed instructions. 
		Good luck, adventurer!   
		***********************************************************************************************""" % (Hero.startingland,
		Varlib.monsters[randint(0, len(Varlib.monsters)-1)], 
		Varlib.actionverbs[randint(0, len(Varlib.actionverbs)-1)], 
		Varlib.commonobjects[randint(0, len(Varlib.commonobjects)-1)], 
		Varlib.monstertype[randint(0, len(Varlib.monstertype)-1)], 
		Hero.startingmonster,
		Hero.startingtrinket, 
		Hero.firstwep,
		Hero.startingtown,
		Hero.startingmonster,
		Hero.startingtrinket)
		
		Hero.activewep['Weapon'] = Hero.firstwep
		#print Hero.activewep
		return 'maintown'
		print "-"*80
	
# ----------------------- MAIN MENU ------------------------- # 	
class MainTown(Scene):
	
	def enter(self):
		print """
		Walking though the streets of %s, the cpaital of %s
		you inhale the stench of death and rot. 
		
		Primed for adventure and scoopin' up loots, you must decide 
		how best to use your skills\n""" % (Hero.startingtown, Hero.startingland)
		
		print """
		Will you visit the ...:
		
		1 - BANK\tFor the times when you don't want to hold all your own money. \n
		2 - DUNGEON\tSeek fame and fortune in some dank and tortuous labyrinths of %s. \n
		3 - EMPORIUM\tSell stuff. Buy stuff. Window shop. \n
		4 - INN\t\tGet a good night's rest at the ... Good Night's Rest Inn. Save or Load a Game. \n
		5 - REVENGE\tFight the leader of the %s, the bastards who stole your %s. Must have 1,000 fame. \n
		6 - STATUS\tCheck your STATS, your STATUS and your GAME SCORE. Equip stuff. \n 
		7 - SETTINGS\t Set difficulty level and response speed.\n
		""" % (Hero.startingtown, Hero.startingmonster, Hero.startingtrinket)
		
		townchoice = raw_input(' >')
		if townchoice == "1":
			b = Bank()
			b.enter()
		if townchoice == "2":
			z=Dungeon()
			z.enter()
		elif townchoice == "3":
			w=Shop()
			w.enter()
		elif townchoice == "4":
			y=Inn()
			y.enter()
		elif townchoice == "5":
			#q = Quest()
			#q.enter()
			print "You are not ready for revenge."
			self.enter()
		elif townchoice == "6":
			x=Status()
			x.enter()
		elif townchoice == "7":
			st=Settings()
			st.enter()
		else:
			mt=MainTown()
			mt.enter()	
			
class Settings(Scene):

	def enter(self):
		print """
		Would you like to:
		1 - Set Difficulty Level
		2 - Simulate all Battles? (Currently %s) 
		3 - RETURN to Main Menu
		""" % (Hero.simulatebattles)
		
		try:
			settingchoice = raw_input(' >')
		except ValueError:
			self.enter()
		else:
			if settingchoice == "1":
				print "Set difficulty level between 1 and 9 with 9 being the hardest."
				try:
					levelchoice = int(raw_input('1-9 >'))
				except ValueError:
					self.enter()
				else:
					if levelchoice == 0 or levelchoice > 9:
						self.enter()
					else:
						Hero.dungeondiff = levelchoice
						print """You have set the diffiuclty level at %d. 
						It will remain at this level until changed again.""" % (levelchoice)
						#print Hero.dungeondiff
						self.enter()
			elif settingchoice == "2":
				if Hero.simulatebattles == False:
					print "Battles will now be simulated."
					Hero.simulatebattles = True
				else:
					print "Battles will no longer be simulated."
					Hero.simulatebattles = False
				self.enter()		
			elif settingchoice == "3": 
				mt = MainTown()
				mt.enter()
			else: 
				self.enter()

class Bank(Scene):

	def enter(self):		
		print """
		
		Welcome. Please select one of the following: 
		1 - Deposit FUNDS
		2 - Deposit ITEMS
		3 - Withdraw FUNDS
		4 - Withdraw ITEMS 
		5 - Get a balance and list of stored items
		6 - Return to Town """
		
		try:
			bankchoice = raw_input(' >')
		except ValueError:
			self.enter()
		else:
			if bankchoice == "1":
				if Hero.gold == 0:
					print "You have no funds to deposit..  Go make something of yourself."
					self.enter()
				else: 
					print "You hold %d. How much would you like to deposit?" % (Hero.gold)
					try:
						moneychoice = int(raw_input(' >'))
					except ValueError:
						self.enter()
					else:
						if moneychoice > Hero.gold:
							print "You do not have that much."
							self.enter()
						elif moneychoice == 0:
							self.enter()
						else:
							Hero.bankmoney += moneychoice 
							Hero.gold -= moneychoice 
							print "You have deposited %d" % (moneychoice)
							print "Your balance is now %d and your current carrying amount is %d" % (Hero.bankmoney, Hero.gold)
							self.enter()
			elif bankchoice == "2":
				if len(Hero.pack) == 0:
					print "\nYour pack is empty.\n"
					self.enter()
				elif len(Hero.bankbox) >= 40:
					print "\nYour bankbox is full. Don't be a hoarder!"
					self.enter()
				else:
					print "You carry the following:"
					Fn.listitems(Hero.pack)
					print "Which items would you like to deposit in the bank stash?"
					try:
						itemchoice = int(raw_input(' >'))
					except ValueError:
						self.enter()
					else:
						print "You have placed a %s in the bank box" %(Hero.pack[itemchoice])
						Hero.bankbox.append(Hero.pack[itemchoice])
						del Hero.pack[itemchoice]
						print "\nYou now havew the following in your bank box:\n"
						Fn.listitems(Hero.bankbox)
						if len(Hero.pack) == 0:
							print "Your pack is now empty"
						else:
							print "\nYou now have the following in your pack:\n"
							Fn.listitems(Hero.pack)
						self.enter()
			elif bankchoice == "3":
				if Hero.bankmoney == 0:
					print "You got nothinggggg!"
					self.enter()
				else:
					print "How much would you like to withdraw of the current %d gold holding?" % (Hero.bankmoney)
					try:
						moneydraw = int(raw_input(' >'))
					except ValueError:
						self.enter()
					else:
						if moneydraw > Hero.bankmoney:
							print "You haven't stashed that much."
							self.enter()
						else:
							Hero.gold += moneydraw
							Hero.bankmoney -= moneydraw
							print "You now carry %d gold and your bank box holds %d gold." % (Hero.gold, Hero.bankmoney)
							self.enter()
			elif bankchoice == "4":
				if len(Hero.bankbox) == 0:
					print "Msybe you could find some items in a dungeon or in the shop. Then, we would be happy to store them."
				elif len(Hero.pack) >= 40:
					print """Seems like you are so laden with trinkets and famcy weaponry 
					that you wouldn't even be able to walk out of here ... 
					Might I suggets visiting the Emporium to peddle your unnecessary wares..."""
				else: 
					Fn.listitems(Hero.bankbox)
					print "Which item would you like to withdraw?" 
					try:
						withdrawitem = int(raw_input(' >'))
					except ValueError:
						self.enter()
					else:
						if withdrawitem > len(Hero.bankbox):
							self.enter()
						else: 
							print "You selected the %s" %(Hero.bankbox[withdrawitem])
							Hero.pack.append(Hero.bankbox[withdrawitem])
							del Hero.bankbox[withdrawitem]
							print "You now have the following in your pack:"
							Fn.listitems(Hero.pack)
							self.enter()	
			elif bankchoice == "5":
				print "Your balance is %d" %(Hero.bankmoney)
				print "Your current holdings are:"
				Fn.listitems(Hero.bankbox)
				self.enter()
			elif bankchoice == "6":
				ttt=MainTown()
				ttt.enter()
			else:
				self.enter()
		
class Status(Scene):

	def enter(self):
	
		print """
		Would you like to ...
		1 - EQUIP
		2 - CHECK YOUR STATUS (STATS AND SCORE)
		3 - GO BACK TO TOWN"""
		
		statuschoice = raw_input(' >')
		if statuschoice == "1":
			self.equip()
		elif statuschoice == "2":
			Hero.herostats()
			self.calcall()
			self.wepcheck()
			print "DIFF:\t The difficulty is currently set at %d " % (Hero.dungeondiff)
			self.enter()
		elif statuschoice == "3":
			c = MainTown()
			c.enter()
		else:
			print "Odd choice. Try something else."
			st = Status()
			st.enter()
			
	def displayequip(self):
		print "You carry the following:"
		Fn.listitems(Hero.pack)
		print "You have the following currently equipped:"
		for k, v in Hero.armor_slots.iteritems():
			print '%r: %r' % (k, v)
		print Hero.activewep
		
	def equip(self):
		self.displayequip()
		if len(Hero.pack) == 0:
			print "\nYour pack is empty.\n"
			st = Status()
			st.enter()
		else:
			print "\nWhich item from your pack would you like to equip? (Hit 'E' to Exit). \n"
			Fn.listitems(Hero.pack)
			try:
				equipchoice = int(raw_input(' >'))
			except ValueError:
				self.enter()
				#check to see if this is in range of list -----
			else:
				if equipchoice > len(Hero.pack)-1:
					self.enter()
				elif equipchoice == 'E' or equipchoice == "e":
					self.enter()	
				# don't know why I put this part in.  ------ 432 to 438 
				else:
					print "You chose %d " % (equipchoice)
					checker = Hero.pack[equipchoice].split()
					print checker
					if checker[1] in Varlib.head:
						if Hero.armor_slots['Head'] != '':
							Hero.pack.append(Hero.armor_slots['Head'])	
						Hero.armor_slots['Head'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\nIt's not the same as putting your thinking cap on, eh?!\n"
					elif checker[1] in Varlib.body:
						if Hero.armor_slots['Body'] != '':
							Hero.pack.append(Hero.armor_slots['Body'])
						Hero.armor_slots['Body'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\nThat'll look good on you.\n"
					elif checker[1] in Varlib.legs:
						if Hero.armor_slots['Legs'] != '':
							Hero.pack.append(Hero.armor_slots['Legs'])
						Hero.armor_slots['Legs'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\nShiny!\n"
					elif checker[1] in Varlib.feet:
						if Hero.armor_slots['Feet'] != '':
							Hero.pack.append(Hero.armor_slots['Feet'])
						Hero.armor_slots['Feet'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\nFancy footwear...\n"
					elif checker[1] in Varlib.hands:
						if Hero.armor_slots['Hands'] != '':
							Hero.pack.append(Hero.armor_slots['Hands'])
						Hero.armor_slots['Hands'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\nLikw  a glove! ...\n"
					elif checker[1] in Varlib.weps:
						if Hero.activewep['Weapon'] != '':
							Hero.pack.append(Hero.activewep['Weapon'])
						Hero.activewep['Weapon'] = Hero.pack[equipchoice]
						Status.calcall(self)
						print "\n: The blade is still sharp!\n"
					del Hero.pack[equipchoice]
					print "Equip another - y or n?"
					anotherequip = raw_input(' >')
					if anotherequip == "y":
						self.equip()
					else:
						Status.enter(self)

	def calcall(self):
		if Hero.armor_slots['Head'] != '':
			headcheck = Hero.armor_slots['Head'].split()
			print Varlib.matmod[headcheck[0]]
			headar = Varlib.matmod[headcheck[0]] * 2
		else:
			headar = 0
		if Hero.armor_slots['Body'] != '':
			bodycheck = Hero.armor_slots['Body'].split()
			bodyar = Varlib.matmod[bodycheck[0]] * 2
		else:
			bodyar = 0
		if Hero.armor_slots['Hands'] != '':
			handscheck = Hero.armor_slots['Hands'].split()
			handsar = Varlib.matmod[handscheck[0]] * 2
		else:
			handsar = 0
		if Hero.armor_slots['Legs'] != '':
			legscheck = Hero.armor_slots['Legs'].split()
			legsar = Varlib.matmod[legscheck[0]] * 2
		else:
			legsar = 0
		if Hero.armor_slots['Feet'] != '':
			feetcheck = Hero.armor_slots['Feet'].split()
			feetar = Varlib.matmod[feetcheck[0]] * 2
		else: 
			feetar = 0
		if Hero.activewep['Weapon'] != '':
			wepchecker = Hero.activewep['Weapon'].split()
			wepdmg = Varlib.wepdmg[wepchecker[1]] + .1*Hero.combat + Varlib.matmod[wepchecker[0]]
			Hero.wepdmg = wepdmg
			print Hero.wepdmg

		print "HEAD: \t%s %d" % (Hero.armor_slots['Head'], headar)
		print "BODY: \t%s %d" % (Hero.armor_slots['Body'], bodyar)
		print "HANDS: \t%s %d" % (Hero.armor_slots['Hands'], handsar)
		print "LEGS: \t%s %d" % (Hero.armor_slots['Legs'], legsar)
		print "FEET: \t%s %d" % (Hero.armor_slots['Feet'], feetar)
		print "WEP: \t%s %d" % (Hero.activewep['Weapon'], wepdmg)
		print "-"*80
		self.totalar = headar + bodyar + handsar + legsar + feetar
		Hero.armor = self.totalar
		print "AR:\t Your total ARMOR RATING is %d " % (self.totalar)
		Status.checktitle(self, Hero.fame)
		#print Hero.armor
		
	def wepcheck(self):
		wepchecker = Hero.activewep['Weapon'].split()
		wepdmg = Varlib.wepdmg[wepchecker[1]] + int(.1*Hero.combat) + Varlib.matmod[wepchecker[0]]
		Hero.wepdmg = wepdmg
		print "DMG: \tYour WEAPON does %d damage" % (wepdmg)
	
	def armorcheck(self, body_part):
		archecker = Hero.armor_slots[body_part].split()
		body_part_ar = Varlib.matmod[archecker[0]] * 2
		print "The AR of your %s is %d" % (Hero.armor_slots[body_part], body_part_ar)
	
	@staticmethod
	def checktitle(self, somefame):
		for i in range(0,len(Hero.rank)-1):
			if somefame >= Hero.rank.values()[int(i)] and somefame < Hero.rank.values()[int(i+1)]: 
				title = Hero.rank.keys()[i]
				print "RANK\t You have achieved the rank of %s" % title
			else:
				pass

	
class Tavern(Scene):
	def enter(self):
		print "play dice"
		pass

class Monster(object):
	def __init__(self, monstertype, monstername, monsterhit, monsterdodge, monsterlife, monstercrit, monsterdmg):
		self.monstertype = monstertype
		self.monstername = monstername
		self.monsterhit = monsterhit
		self.monsterdodge = monsterdodge
		self.monsterlife = monsterlife
		self.monstercrit = monstercrit
		self.monsterdmg = monsterdmg
		
	monstercondition = []
		#Add monster comabt and monster deck

class Dungeon(Scene):
	#generate a random dungeon to explore	
	
	def enter(self):
		print """
		The dank, dusty dungeon is no place for an average man.
		But with your yearning for battle and the chance to 
		gain fame and fortune, you decide to brave the nastiness 
		that awaits you. \n"""
		self.combatsim()
	
	def builddeck(self, special_num, regular_num):
		print "------------"
		del Hero.battledeck[:]
		for i in range(0, special_num):
			for spell in Hero.specials:
				Hero.battledeck.append(spell)
		for i in range (0,regular_num):
			Hero.battledeck.append('ATTACK')
		random.shuffle(Hero.battledeck)
		#print "Shuffled deck: %s" % Hero.battledeck
		#print "Length of deck is %d" % len(Hero.battledeck)
	
	def drawdeck(self, num_cards):
		print "------------"
		while len(Hero.hand) < num_cards and len(Hero.battledeck) >=1:
			Hero.hand.append(Hero.battledeck[0])
			del Hero.battledeck[0]
		print "your hand:"
		for i in range(0, len(Hero.hand)):
			print i, Hero.hand[i]
			
	def describeroom(self):
		print """
		You walk into a %s room with %s lining the walls.
		You see %s in the corner. The smell of old %s fills 
		your nose and your heart races in anticipation.""" % (Varlib.roomsize[randint(0, len(Varlib.roomsize)-1)], 
		Varlib.roomdecor[randint(0, len(Varlib.roomdecor)-1)],
		Varlib.roomobjects[randint(0, len(Varlib.roomobjects)-1)],
		Varlib.roomobjects[randint(0, len(Varlib.roomobjects)-1)])
		
	#def createdungeon(self):
	#		self.combatsim()
		
	def combatsim(self):
		#print "final boss activated? " % Hero.finalboss 
		#if Hero.finalboss == True:
		#	rooms = 1
		for rooms in range(1,Hero.dungeondiff+1): 
			print "\t\nROOM %d:\n" % (rooms)
			self.describeroom()
			#makemonster()
			#if Hero.finalboss == True: 
				#m1 = Monster(Hero.startingmonster, Hero.maxlife*2, Hero.dodge*2, Hero.maxlife*2, Hero.crit//2, Hero.dmg*2)
			#else:
			m1 = Monster(Varlib.monstertype[randint(0,len(Varlib.monstertype)-1)], 
			Varlib.monsters[randint(0,len(Varlib.monsters)-1)], 
			Hero.dungeondiff*10-randint(0,9), 
			Hero.dungeondiff*10-randint(0,9), 
			Hero.dungeondiff*25+randint(1,9), 
			Hero.dungeondiff//2, 
			Hero.dungeondiff*10//2+randint(0,9))
			print """
			\n
			You face a ... %s!!!
			HIT: %d
			DODGE: %d
			LIFE: %d
			CRIT: %d
			DAMAGE: %d\n""" % (m1.monstertype + ' ' + m1.monstername, m1.monsterhit, m1.monsterdodge, m1.monsterlife, m1.monstercrit, m1.monsterdmg)
			hero_evasion = Hero.dodge*.1
			monster_evasion = m1.monsterdodge*.1
			myhitchance = ((Hero.combat - monster_evasion)/Hero.combat)*100
			monsterhitchance = m1.monsterhit
			round = 0
			monsterkilled = False
			self.builddeck(1,4)
			print "battle deck: %s" % Hero.battledeck
			while Hero.life > 0 and m1.monsterlife > 0:
				round+=1
				if round == 1:
					Hero.exhausted = False
				Hero.truestroke = False
				print "Truestroke ability is now %s" % (Hero.truestroke) 
				del Monster.monstercondition[:]	
				print "\n%s %s %s %d" % (m1.monstertype, m1.monstername, "|"*int((m1.monsterlife//8)), m1.monsterlife)
				print "\nYOU: %s %d\n" % ("|"*int((Hero.life//8)), Hero.life)
				print "\nround %d\n" % (round)
				#print "You hit on a roll of %d or less\n" % (myhitchance)
				print "Is hero exhausted ? %s" % Hero.exhausted
				if Hero.exhausted == True:
					Hero.num_cards = 4
				elif Hero.exhausted == False: 
					Hero.num_cards = 5
				self.drawdeck(Hero.num_cards)
				self.pickacard()
				for swings in range(1,Hero.num_attacks+1):	
					print "\nYou take a mighty swing ....\n"
					myhitroll = randint(0,100)
					#print "You roll a %d\n" % (myhitroll)
					if m1.monsterlife > 0 and myhitroll <= myhitchance: 
						if myhitroll <= Hero.crit:
							print "\t\nCRITICAL HIT!\n"
							print Hero.truestroke
							if Hero.truestroke == True:
								print "\nYou summon all of your might to best the foe in one blow.\n"
								print "Truestroke abiliy is now %s" % Hero.truestroke
								print "With a critical hit, your attack becomes a killing blow!"
								m1.monsterlife = 0
							else:		
								st = Status()
								st.wepcheck()
								print "\nYou %s the %s for 2x damage, yielding %d DMG\n" % (Varlib.fightverbs[randint(0, len(Varlib.fightverbs)-1)], m1.monstername, Hero.wepdmg*2)
								m1.monsterlife -= Hero.wepdmg*2
								print "\n%s life is now %d\n" % (m1.monstertype + ' ' + m1.monstername, m1.monsterlife)
						elif myhitroll > Hero.crit:
							print "You hit!\n"
							st = Status()
							st.wepcheck()
							m1.monsterlife -= Hero.wepdmg
							print "Monster life is now %d\n" % (m1.monsterlife)
						if "BLEEDING" in Monster.monstercondition:
							bleeddamage = randint(Hero.wepdmg/2,Hero.wepdmg)
							print "\nYour SLASHING attack causes the monster to bleed, yielding %d damage.\n" % (bleeddamage)
							m1.monsterlife -= bleeddamage
							print "Monster now has %d life." % (m1.monsterlife)
							if m1.monsterlife <= 0:
								monsterkilled = True 
					elif m1.monsterlife >0 and myhitroll > myhitchance:
							print "\nYou miss!\n"	
				
				if m1.monsterlife <= 0:
					monsterkilled = True
					Hero.num_attacks = 0
					del Hero.discards[:]
					del Hero.hand[:]
					Hero.monsterskilled += 1
					Hero.exhausted = False 
					print "\nYou %s your foe\n" % (Varlib.destroyverbs[len(Varlib.destroyverbs)-1])
					#---------------------Generates loot ----------------
					self.loots(randint(1,Hero.dungeondiff))
					#---------------------Gernates fame -----------------
					self.fame(Hero.dungeondiff*10 + randint(0,9))

							
				if monsterkilled == False:
					if "STUNNED" in Monster.monstercondition:
						print "\nMonster is stunned and cannot attack!!!"
					else:
						print "\n\t%s attacks!!!" % (m1.monstertype + ' ' + m1.monstername)
						#print "%s's chance to hit is %d\n" % (m1.monstertype + ' ' + m1.monstername, monsterhitchance)
						#print "%s lunges toward you..." % (m1.monstertype + ' ' + m1.monstername)
						#if Hero.hand[handchoice] == "PARRY":
						#	print "Your defensive stance makes it harder for %s to hit" % (m1.monstertype + ' ' + m1.monstername)
						#	monsterhitroll = randint(98-Hero.discards,100)
						#else:
						monsterhitroll = randint(0,100)
						#print "%s rolls a %d" % (m1.monstertype + ' ' + m1.monstername, monsterhitroll)
						if monsterhitroll <= monsterhitchance and monsterhitroll <= m1.monstercrit:
							print "CRITICAL HIT!\n"
							print "%s does twice damage for %d damage\n" % (m1.monstertype + ' ' + m1.monstername, m1.monsterdmg*2)
							print "Your life is now %d\n" % (Hero.life - (m1.monsterdmg*2))
							if Hero.life < 0:
								dd = Death()
								dd.enter()
						elif monsterhitroll <= monsterhitchance and monsterhitroll > m1.monstercrit:
							print "\n%s hits\n" % (m1.monstertype + ' ' + m1.monstername) + "and does %d damage\n" % (m1.monsterdmg - randint(0,Hero.armor))
							Hero.life -= m1.monsterdmg
							#print "Your life is now %d\n" % (Hero.life)
							if Hero.life < 0:
								dd = Death()
								dd.enter()
						else:
							print "\n\t%s misses!" % (m1.monstertype + ' ' + m1.monstername)
							if Hero.simulatebattles == False: 
								Fn.anykey()
							#else:
							#	Fn.clearscreen()
		
		#---------------------Checks for skill increases --------------------------
		if Hero.combat < 100:
			combatpossibility = Hero.maxcombat - Hero.combat
		 	checkroll = randint(0, combatpossibility)
		 	if checkroll <= combatpossibility:
		 		combatimprove = randint(1,3) 
		 		Hero.combat += combatimprove 
		 		print "\nYour skill in %s has improved by %d. It is now %d." % ("COMBAT", combatimprove, Hero.combat)
		if Hero.dodge < 100:
		 	dodgepossibility = Hero.maxdodge - Hero.dodge
		 	checkroll = randint(0, dodgepossibility)
		 	if checkroll <= dodgepossibility:
		 		dodgeimprove = randint(1,3)
		 		Hero.dodge += dodgeimprove 
		 		print "\nYour skill in %s has improved by %d. It is now %d.\n" % ("EVASION", dodgeimprove, Hero.dodge)
		if Hero.crit < Hero.maxcrit:
		 	critposs = Hero.maxcrit - Hero.crit
		 	checkroll = randint(0,critposs)
		 	if checkroll <= critposs:
		 		Hero.crit += 1
		 		print "Your ability to strike critically has improved by 1. It is now %d" % Hero.crit 
		self.dungeoncleared()
					



	def pickacard(self):
		print "\nPick a card to execute a move.\n"
		if Hero.simulatebattles == False:
			if len(Hero.hand) == 0:
				del Hero.battledeck[:]
				del Hero.discards[:]
				del Hero.hand[:]
				print "You have run out of options and must regroup."
				print "You will lose some of your tactical flexibility."
				self.builddeck(1,4)
				Hero.num_cards = 4 			
				Hero.exhausted = True
				print "Battledeck:"
				print Hero.battledeck
				print "Hand:"
				print Hero.hand
				Hero.num_attacks = 0
			else:
				try:
					handchoice = int(raw_input(' >'))
				except ValueError:
					self.pickacard()
				else:
					if int(handchoice) > len(Hero.hand)-1:
						self.pickacard()
					else:
						#if lenherohand == 1:
						#handhcoice = 0
							
						if Hero.hand[handchoice] == "ATTACK":
							Hero.num_attacks = 1
						elif Hero.hand[handchoice] == "DOUBLESTRIKE":
							Hero.num_attacks = 2
						elif Hero.hand[handchoice] == "TRIPLESTRIKE":
							Hero.num_attacks = 3 
						elif Hero.hand[handchoice] == "STUN":
							Hero.num_attacks = 1
							Monster.monstercondition.append("STUNNED")
						elif Hero.hand[handchoice] == "SLASH":
							Hero.num_attacks = 1
							Monster.monstercondition.append("BLEEDING")
						elif Hero.hand[handchoice] == "TRUESTROKE":
							Hero.num_attacks = 1
							print "You have the potential to dismantle your opponent with one stroke!"
							Hero.truestroke = True 
							print Hero.truestroke
						elif Hero.hand[handchoice] == "HEAL":
							Hero.num_attacks = 0
							healamount = randint((len(Hero.battledeck)*2),(len(Hero.battledeck)*4))
							Hero.life += healamount
							print "You take a brief respite to heal yourself for %d damage." % (healamount)
							print "Hero life is %d before adjustment" % (Hero.life) 
							if Hero.life > Hero.maxlife:
								Hero.life = Hero.maxlife 
							print "Your life is now %d." % (Hero.life)

					#	elif Hero.hand[handchoice] == "PARRY":
					#		Hero.num_attacks = 0
						else:
							self.pickacard()
					
						print "\t\nYou picked %s" % (Hero.hand[handchoice])	
						Hero.discards.append(Hero.hand[handchoice])
						Hero.totalmoves += 1
						print "\t\nCards in battledeck:  %d" % len(Hero.battledeck)
						print "\t\nDISCARDS: %s" % (Hero.discards) 
						del Hero.hand[handchoice]			
					
		elif Hero.simulatebattles == True:
			
			handchoice = 0

			if len(Hero.hand) == 0:
				del Hero.battledeck[:]
				del Hero.discards[:]
				del Hero.hand[:]
				print "You have run out of options and must regroup."
				print "You will lose some of your tactical flexibility."
				self.builddeck(1,5)
				Hero.num_cards = 4 			
				Hero.exhausted = True
				print "Battledeck:"
				print Hero.battledeck
				print "Hand:"
				print Hero.hand
				Hero.num_attacks = 0
			elif len(Hero.hand) == 1:
				handchoice = 0	
			else:
				if "TRIPLESTRIKE" in Hero.hand:
					Hero.hand[handchoice] == "TRIPLESTRIKE"
				elif "DOUBLESTRIKE" in Hero.hand:
					Hero.hand[handchoice] == "DOUBLESTRIKE"
				else:
					handchoice = randint(0,len(Hero.hand)-1) 
		
				if Hero.hand[handchoice] == "DOUBLESTRIKE":
					Hero.num_attacks = 2
				elif Hero.hand[handchoice] == "TRIPLESTRIKE":
					Hero.num_attacks = 3 
				elif Hero.hand[handchoice] == "ATTACK":
					Hero.num_attacks = 1
				elif Hero.hand[handchoice] == "STUN":
					Hero.num_attacks = 1
					Monster.monstercondition.append("STUNNED")
				elif Hero.hand[handchoice] == "SLASH":
					Hero.num_attacks = 1
					Monster.monstercondition.append("BLEEDING")
				elif Hero.hand[handchoice] == "TRUESTROKE":
					Hero.num_attacks = 1
					print "You have the potential to dismantle your opponent with one stroke!"
					Hero.truestroke = True 
					print Hero.truestroke
				elif Hero.hand[handchoice] == "HEAL":
					Hero.num_attacks = 0
					healamount = randint((len(Hero.battledeck)*2),(len(Hero.battledeck)*4))
					Hero.life += healamount
					print "You take a brief respite to heal yourself for %d damage." % (healamount)
					#print "Hero life is %d before adjustment" % (Hero.life) 
					if Hero.life > Hero.maxlife:
						Hero.life = Hero.maxlife 
					print "Your life is now %d." % (Hero.life)
				else:
					self.pickacard()
						
				print "\t\nYou picked %s" % (Hero.hand[handchoice])	
				Hero.discards.append(Hero.hand[handchoice])
				Hero.totalmoves += 1
				print "\t\nCards in battledeck:  %d" % len(Hero.battledeck)
				print "\t\nDISCARDS: %s" % (Hero.discards) 
				del Hero.hand[handchoice]

	def fame(self, newfame):
		newfame = Hero.dungeondiff*10 + randint(0,9)
		Hero.fame += newfame 
		print "\nYou have also gained %d FAME for a total of %d." % (newfame, Hero.fame)
	
	#@staticmethod
	#def skillincrease(self, skillname, someskill, maxskill, variance):
	#	if someskill < maxskill:
	#		posschange = maxskill - someskill
	#		checkroll = randint(0, posschange)
	#		if checkroll <= posschange: 	
	#			improvement = randint(1,variance)
	#			someskill +=improvement 
	#			print "Your skill in %s has improved by %d. It is now %d" %(skillname, improvement, someskill) 
	#			#return someskill 
	
			
	def loots(self, numitems):
		numitems = randint(1,(Hero.dungeondiff//2)+1)
		print "\nYou find %d items worthy of keeping\n" % (numitems)
		for item in range(0, numitems):
			item = Varlib.materials[randint(0, Hero.dungeondiff)] + ' ' + Varlib.armorweps[randint(0, len(Varlib.armorweps)-1)]
			if len(Hero.pack) < Hero.maxpack:
				Hero.pack.append(item)
				print "\nYou just looted a %r\n" % (Hero.pack[-1])
			else:
				print "You have no room in your pack. Lighten your load when you get back to town."
		Hero.itemsfound += numitems
		print "\n\t TOTAL ITEMS FOUND: %d " % (Hero.itemsfound)
		print "\nYou now carry the following:\n"
		print Hero.pack
		
	def dungeoncleared(self):
		Hero.dungeonscleared += 1
		print "\t*******DUNGEON CLEARED*******\n"
		print Varlib.goodquips[randint(0,len(Varlib.goodquips)-1)]
		Fn.anykey()
		Fn.clearscreen()
		t = MainTown()
		t.enter()
	
class Revenge(Scene):
	def enter(self):
		if Hero.fame < 2000:
			mt = MainTown.enter()
			mt
		else:
			print """
			You steady your nerves. The journey to the lair of the great %s 
			takes you five days. Weary from travel, you stop at the side of the trail, 
			desperate for a chacne to quench your thirst.  
		
			But there is no time to rest. 
			The great % , the evil wretch who stole your %s 
			senses your presence and pounces!""" % (XX, XX, XX)
			
			Hero.finalboss = True 	
			Dungeon.combatsim()
		
class ShopInv(object):
	
	# should this be an object?
	inventory = []
	prices = []
	
	for item in range(0, 10):
		inventory.append(Varlib.materials[randint(0,len(Varlib.materials)//2-1)] + ' ' + Varlib.armorweps[randint(0,len(Varlib.armorweps)-1)])
	# print inventory
	#for item in inventory:
	#	valcheck = item.split()
		#print valcheck
	#	itemval = Varlib.matmod[valcheck[0]] * 10 + randint(1,9)
		#for i in enumerate(numitems):
		#print inventory.index(item), item, itemval
	for i in range (0,len(inventory)):
		prices.append(randint(50,150)) 	
		
	shopstuff = dict(zip(inventory, prices))
	shopstuff = collections.OrderedDict(shopstuff)
	
	
class Shop(Scene):

	def enter(self):
		print """
		Welcome to Erik's Emporium
		
		Are you buying or selling?
		1 -- Buying
		2 -- Selling
		3 -- Just Passing Through"""
		
		shopchoice = raw_input('>')
		if shopchoice == "1":
			self.buystuff()
		elif shopchoice == "2":
			self.sellstuff()
		else:
			l=MainTown()
			l.enter()
	
	def sellstuff(self):
		print """
		1 -- Empty my pack! It's a bunch of junk!
		2 -- Sell individual items. Some stuff is worth keeping. 
		3 -- Return to town. Move along. Move along."""
		
		if len(Hero.pack) == 0:
			print "Your inventory is empty."
			print "SHOPKEEPER: Come again when you have something of value!"
			self.enter()
		else:
			try:
				sellchoice = raw_input(' >')
			except ValueError:
				self.sellstuff()
			else:
				if sellchoice == "1":
					while len(Hero.pack) > 0:
						itemcheck = Hero.pack[0].split()
						itemval = Varlib.matmod[itemcheck[0]]*10 + randint(1,9)					
						print "You sold %s for %d" % (Hero.pack[0], itemval)
						Hero.pack.pop(0)
						Hero.gold += itemval
						print "You now have %d gold" % (Hero.gold)
						if len(Hero.pack) == 0:
							sh = Shop()
							sh.enter()

				elif sellchoice == "2":
					print "\nType the number of the item you wish to sell."
					Fn.listitems(Hero.pack)
					try:
						goneitem = int(raw_input(' >'))
					except ValueError:
						self.sellstuff()
					else:
						if goneitem >= len(Hero.pack):
							self.sellstuff()
						else:
							#if Hero.pack[goneitem] in Hero.pack:
							itemcheck = Hero.pack[0].split()
							itemval = Varlib.matmod[itemcheck[0]]*10 + randint(1,9)
							print "Item value is: %d" % (itemval)
							print "You had %d gold." % (Hero.gold)
							Hero.gold += itemval
							print "You now have %d gold." % (Hero.gold)
							del Hero.pack[goneitem]
							print "Your pack: %r" % (Hero.pack)
							if len(Hero.pack) == 0:
								b = Shop()
								b.enter()
							else:
								self.sellstuff()		

				elif sellchoice == "3":
					tn=MainTown()
					tn.enter()
					
		#	shp=Shop()
		#	shp.enter()
		
	def buystuff(self):
		i = 0 
		for keys, values in ShopInv.shopstuff.iteritems():
			i += 1
			print i, keys, values	
		
		#for item in ShopInv.inventory:
		#	valcheck = item.split()
			#print valcheck
		#	itemval = Varlib.matmod[valcheck[0]] * 10 + randint(1,10)
			#for i in enumerate(numitems):
		#	print ShopInv.inventory.index(item), item, itemval
		print "Which item would you like to buy? ('E' to Exit)?"
		try:
			buychoice = int(raw_input(' >'))
		except ValueError:
			self.enter()
		else:
			if buychoice > len(ShopInv.shopstuff) or buychoice == 0:
				self.buystuff()
			elif buychoice == "e" or buychoice == "E":
				self.enter()
			else:
				if len(ShopInv.shopstuff) == 0:
					print "No more items for you! Come back one year!"
				else:
					#if ShopInv.shopstuff[buychoice] in ShopInv.shopstuff:
					nameitem = ShopInv.shopstuff.keys()[int(buychoice-1)] 
					print "You chose the %s " % (nameitem)
					itemval = ShopInv.shopstuff.values()[int(buychoice-1)]
					print "That item costs %d" % (itemval)
					if itemval > Hero.gold:
						print "You do not have enough for that item."
						self.enter()
					else:
						print "You had %d gold." % (Hero.gold)
						Hero.gold -= itemval
						print "You now have %d gold.." % (Hero.gold)
						Hero.pack.append(nameitem)
						del ShopInv.shopstuff[nameitem]
						print "Your pack: %s" % (Hero.pack)
						#print "The Shop's inventory:"
						#for keys, values in ShopInv.shopstuff.iteritems():
						#	i += 1
						#	print i, keys, values
						print "Buy another? y or n?"
						buyanother = raw_input(' >')
						if buyanother == "y" or buyanother == "Y":
							self.buystuff()
						else:
							self.enter()
					#else:
					#	self.buystuff()
	
class Death(Scene):

	def enter(self):
		print """
		You got knocked the hell out!
		You find yourself unconscious in a street in town.
		Your items have been taken by the denizens
		of the foul place you visited.
		Do you wish to carry on, adventurer? Y or N?"""
		carryon = raw_input(' >')
		if carryon == "y" or carryon == "Y":
			del Hero.pack[:]
			Hero.gold = 0
			print "Your pack is now empty: %s" % (Hero.pack)
			print "You now have %d gold." % Hero.gold
			print "You have regained your health and energy."
			Hero.life = Hero.maxlife
			Hero.energy = Hero.maxenergy
			i = Inn()
			i.enter()
		elif carryon == "n" or carryon == "N":
			print """
			You leave this life of adventuring. It stunk anyway..
			Mashing monsters into pulp wasn't all it was made out to be.
			You retire to your warm bed, still stinging from the pain
			But glad to be out of the adventuring business."""
			ts = TallyScore()
			ts.enter()
		else:
			inn1 = Inn()
			inn1.enter()
					
class TallyScore(Scene):
	
	def enter(self):
		print """
		In you time adventuring, you:
		Slew %d monsters,
		Amassed %d gold,
		Found a total of %d items,
		Cleared %d dungeons,
		Amassed %d fame.""" % (Hero.monsterskilled,
		Hero.gold + Hero.bankmoney,
		Hero.itemsfound,
		Hero.dungeonscleared,
		Hero.fame)
		finalscore = Hero.monsterskilled + Hero.gold/10 + Hero.bankmoney/10 + Hero.itemsfound + Hero.dungeonscleared*10 + Hero.fame*.1 
		print "\nYOUR SCORE IS: ***%d***\n" % (finalscore)
		Status.checktitle(self, Hero.fame) 
		exit(1)

class Inn(Scene):
	
	def enter(self):
		#Add GAMBLING and SAVE GAME
		print """
		Tired from battle, the warmth of the fire
		and the sound of a lute help you regain
		your strength.
		"""
		print "Your LIFE is now %d" % Hero.maxlife
		Hero.life = Hero.maxlife
		print Hero.life
		
		print """Would you like to:
		1) Save and Exit the game 
		2) Load a game 
		3) Receive Instructions 
		4) Retire (Quit) 
		5) Return to Town 
		"""
		
		try:
			innchoice = raw_input(' >')
		except ValueError:
			self.enter()
		else:
			if innchoice == "1":
				#print "Save (not currently) and Exit the game ..."
				#with open('savefile.dat', 'wb') as f:
				#	pickle.dump([], f)
				#f.close()
				#print "SAVING"
				#print "GOODBYE!"
				#exit() 
				TTTT = MainTown()
				TTTT.enter()
			elif innchoice == "2":
			#	print "Load a game..."
			#	with open('savefile.dat', 'rb') as f:
			#	f.close()
			#	print "Previous Game Loaded."
				TTT = MainTown()
				TTT.enter()	
			elif innchoice == "3":
				#print "you selected %s" % (innchoice)
				print "Here are the instructions:"
				f = open('Barbarian_instructions.txt') 
				print f.read() 
				f.close()
				Fn.anykey()
				self.enter()
			elif innchoice == "4":
				ts = TallyScore()
				ts.enter()
			elif innchoice == "5":
				TT = MainTown()
				TT.enter() 
			else:
				self.enter()

class SaveData(object):
	savedata = [Hero.maxcombat, 
	Hero.gold,
	Hero.pack]

class Engine(object):

	def __init__(self, scene_map):
		self.scene_map = scene_map
		
	def play(self):
		current_scene = self.scene_map.opening_scene()
		last_scene = self.scene_map.next_scene('finished')
		
		while current_scene != last_scene:
			next_scene_name = current_scene.enter()
			current_scene = self.scene_map.next_scene(next_scene_name)
			
		# be sure to print out the last scene
		current_scene.enter()
			
class Map(object):

	scenes = {'intro': Intro(),
	'status': Status(),
	'inn': Inn(),
	'maintown': MainTown(),
	'dungeon': Dungeon(),
	'shop': Shop(),
	'settings': Settings(),
	'finished': Death()}
	
	def __init__(self, start_scene):
		self.start_scene = start_scene
		
	def next_scene(self, scene_name):
		val = Map.scenes.get(scene_name)
		return val
	
	#do we need this function?????
	def opening_scene(self):
		return self.next_scene(self.start_scene)
		
startup = Intro()
startup.enter()
a_map = Map('maintown')
a_game = Engine(a_map)
a_game.play()
