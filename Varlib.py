from random import randint

class Varlib(object):
	#This is the game repository
	
	printline = "-"*80
	
	#--------------------MONSTERS/FIGHTING------
	monsters = ['ANT', 'BANSHEE', 'CARNIVORE', 'DRUDGE', 'GHOUL', 'IMP', 'LICH', 'MINOTAUR', 'ORC', 'SKELETON', 'ZOMBIE']
	monstertype = ['UNDEAD', 'VAMPIRE', 'GIANT']
	actionverbs = ['CLEANING', 'COOKING', 'SEWING', 'BUILDING', 'MENDING', 'EATING', 'EARNING', 'SCRUBBING', 'HARVESTING', 'SCRAPING']
	destroyverbs = ['LIQUIDATE', 'ELIMINATE', 'VANQUISH', 'DESTROY']
	fightverbs = ['SKEWER', 'SLICE', 'MANGLE', 'HURT', 'MASH', 'RIP APART']
	
	# ------- MATERIALS -----------------
	materials = ['COPPER', 'LIMESTONE', 'COBALT', 'SILVER', 'GOLD', 'DIAMOND', 'EMERALD', 'SAPPHIRE', 'ONYX', 'PLATINUM']
	matmod = {'COPPER': 1, 'LIMESTONE': 2, 'COBALT': 3, 'SILVER': 4, 'GOLD': 5, 'DIAMOND': 6, 'EMERALD': 7, 'SAPPHIRE': 8, 'ONYX': 9, 'PLATINUM': 10}
	
	#--------------------WEAPONS----------------
	
	weps = ['AXE','SWORD','DAGGER','GREATSWORD','SCYTHE','GLAIVE','STAFF','MACE','HALBERD','KATANA']
	wepdmg = {'AXE': 5, 'SWORD': 6, 'DAGGER': 4, 'GREATSWORD': 10, 'SCYTHE': 12, 'GLAIVE': 6, 'STAFF': 8, 'MACE': 6, 'HALBERD': 14, 'KATANA': 7}
	wepvalue = {'AXE': 50, 'SWORD': 60, 'DAGGER': 40, 'GREATSWORD': 100, 'SCYTHE': 120, 'GLAIVE': 60, 'STAFF': 80, 'MACE': 60, 'HALBERD': 140, 'KATANA': 70}
	
	#  -------------------SPELLS---------------
	#Mindcraft
	#myspells = {Fire: 'nothing', Frost: 'nothing', Fear: 'nothing'}	
	
	#------------ARMOR------------------
	head = ['CAP', 'HELMET']
	body = ['VEST', 'HAUBERK']
	legs = ['LEGGINGS']
	hands = ['GAUNTLETS', 'GLOVES']
	feet = ['SANDALS', 'BOOTS', 'SHOES']
	armor = head + body + legs + hands + feet
	armorweps = armor + weps #all the items that can appear in a shop
	
	armorworth = [randint(50,100) for item in range(0, len(armor))]
	armorvalue = dict(zip(armor, armorworth))
	
	# -------- COMMON OBJECTS ------------
	commonobjects = ['GLASS', 'CLOTH', 'WOOL', 'CLOTHES', 'HAMMER', 'SHOES', 'LAMP', 'DOORKNOB', 'BELT', 'BOOT', 'VASE', 'CREAM']
	#------------LOOT & VALUES ---------------------
	loottable = weps + armor + commonobjects 
	
	commonworth = [randint(10,20) for item in range(0, len(commonobjects))]
	commonvalue = dict(zip(commonobjects, commonworth))

	commonvalue.update(armorvalue)
	commonvalue.update(wepvalue)	
	valuedict = commonvalue
	
	# ********valudict = add commondict with wepvalue -- Every lootdrop should have a value  *** MAke a loot table??
	
	#-------------LOCATIONS -------------------
	homeland = ['MINMAX', 'EARF', 'MAGIC MISSILE']
	towns = ['BAISHI', 'YANSHI', 'HOLTBURG']

	#-------------QUIPS -----------------------
	#npc = {'Princess': 'Kim', 'Shopkeeper': 'Zed', 'Priest': 'Urlacher', 'Innkeeper': 'Tomsula'}
	
	shopquips = ['I will take that', 'Niiiiice. Verrry nice', 'An antique! An antique!s', 'Never seen the like', 'You would sell that to me!?', 'Thankee']  
	innquips = ['Beds, no breakfast', 'Need a warm place to sleep?', 'Cold outside. Come in! Come in!', 'Eat! Eat! Good food.']
	tavernquips = ['How about a game of dice?', 'You much for gambling?', 'Games of chance. Try yer luck gainst the best']
	goodquips = ["Well done!", 
	"You are clearly getting a handle on this!", 
	"You have prevailed!", 
	"You have seen your enemies driven before you!", 
	"You have made your home town proud!"]
	monsterquips = ['kurghihdug', 'nnnnnn nnnnnn', 'AHHHHHHhhhhhhh ah', 'RAWR!', 'gr grrrr grrr', "wawawawawawawawa", "snork!"]
	
	#ROOMS-----------------------------------------
	
	roomnicknacks = ['candelabra', 'sconces', 'coffin', 'spikes', 'chains', 'booskehlf', 'desk']
	roomsize = ['small', 'medium', 'large', 'oval', 'square', 'hexagonal']
	roomdecor = ['bloodstains', 'moss', 'fungi', 'dust', "spiderwebs"]
	roomsmell = ['death', 'rot', 'cheese', 'dung', 'dirt', 'dust', 'basil', 'water']
	
	roomobjects = roomnicknacks + commonobjects
	
	#BLESSINGS ------------------------------------

	bless_descr = {'SHADE': '',
	'COBRA': 'Your attacks will land with increased precision',
	'LEPRECHAUN': 'Your chance to find more loot has increased',
	'TROLL': 'You feel a regenerative power surge through your being.',
	'MANTISS': 'You hit with the speed of a mantiss',
	'VAMPIRE': ''}
	
	#SPELLS----------------------------------------
	#Pacify
	#Amplify
	#Heal
	#Buff
	#Fire Blitz