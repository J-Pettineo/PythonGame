import os
from random import randint

class Fn(object):
	#A class of handy functions
	
	d100 = randint(0,100)
	
	@staticmethod
	def clearscreen():
		os.system('cls')
	
	@staticmethod	
	def printline(doodad):
		print doodad*80
		
	@staticmethod
	def listitems(somelist):
		for i in range(0, len(somelist)):
			print i, somelist[i]
	
	@staticmethod
	def listitemvals(somelist, somevalue):
		for i in range(0, len(somelist)):
			print i+1, somelist[i], somevalue[i]
	
	@staticmethod
	def calcvalue(someitem):
		checkitem = someitem.split()
		itemval = materials[checkitem[0]] * 10
		return itemval
	
	@staticmethod
	def comparemax(num1, num2, default):
		#If num1 > num2 set back to num1
		if num1 > num2:
			num1 = default
	
	@staticmethod
	def comparemin(num1, num2, default):
		if num1 < num2:
			num1 = default

	@staticmethod
	def splitter(num_words):
		pass
	
	@staticmethod	
	def anykey():
		print "Hit any key to continue"
		choice2 = raw_input(' >')
	
	@staticmethod
	def skillincrease(skillname, someskill, maxskill, variance):
		if someskill < maxskill:
			posschange = maxskill - someskill
			checkroll = randint(0, posschange)
			if checkroll <= posschange: 	
				improvement = randint(1,variance)
				someskill += improvement 
				print "Your skill in %s has improved by %d. It is now %d" %(skillname, improvement, someskill)
			else:
				pass
	
	
	
	
	def checkimprovement (nameofskill, skilltocheck, maxlevel):
		if skilltocheck < 100:
			possibility = maxlevel - skilltocheck
			checkroll = randint(0, possibility)
			if checkroll <= possibility:
				skilltocheck +=1
				print "Your skill in %s has improved by 1. It is now %d." % (nameofskill, skilltocheck)
				
	