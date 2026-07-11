player = None

inventory = ['air']
p = print

def startingroom():
	p('You wake up in a dark room, dimly lit with a windows behind you. You can hear water dripping in the walls on your left. Infront of you is a heavy wooden door, and on the floor lies a small brass key next to a rusted iron crowbar while behind you right below the window is a big wooden box.')
	p('\nWhat do you do?\n1.Look outside the window\n2.Try to open the door\n3.Try to break the wall')
startingroom.choices = {'1': 'startroomOP1_branch1', '2': 'startroomOP2_branch2', '3': 'startroomOP3_branch3'}

def startroomOP1_branch1():
	p('\nYou climb on top of a box to look outside the window. Outside, you see that you are in a tall building, with no way of getting down. You climb back down. You see 2 doors, one labelled -HW- while the other one has no label, but with only one key')
	p('\nWhat do you do?\n1. Pick up the key\n2. Try to open the door without label (without the key)\n3. Try to open the door with the label (without the key)')
startroomOP1_branch1.choices = {'1': 'branch1OP1', '2': 'branch1OP2', '3': 'branch1OP3'}

def startroomOP2_branch2():
	p('\nYou pick up the brass key of the ground and head to the door. You placed the key inside and turned the fragile brass key slowly. The key snaps. You attempt to pull the door as it slowly creaked opened. On the otherside, you see... no one? It was just a small storage room with a big box labelled -SUPPLIES-. You hear something approching behind you. You see turn to see another wooden door.')
	p('\nWhat do you do?\n1. Hide in the small storage room\n2. Climb inside a the big box under the window\n3. Try to climb outside the window')

def startroomOP3_branch3():
	p('\nYou pick up the rusted crowbar. With a gentle swing, you hit the wall as hard as you can. The crowbar breaks. There is now a hole in a wall. You hear someone approaching the the door, probably attracted by all the noise you made.')
	p('\nWhat do you do?\n1. Hide inside the box under the window\n2. Climb inside the whole you just made')
	
def branch1OP1():
	p("\nYou pick up the key off the ground, realising it was actualy 2 keys, both different sizes, one blue and one green. \n==[Blue and Green key is now added to backpack]== --Press 'E' to open backpack")
	p('\nWhat do you do know\n1. Try opening the box under the window\n2. Try opening the door labelled door\n3. Continue searching the room')
	if 'Blue key' and 'Green key' in inventory:
		pass
	else:
		inventory.extend(['Blue key', 'Green key'])
		
def branch1OP2():
	p('\nYou try to unlock the door but realised its lock. You may or may not have attracted unwanted attention, but you are not sure if you hear something or not.')
	p('\nWhat do you do?\n1. Hide inside the box under the window\n2. Try opening the door labelled -HW- hoping for the best using the blue key\n3. Brush it off and continue searching the room')

def branch1OP3():
	p('\nYou try opening the door labelled -HW-. Suprisingly, the door was unlocked. You pushed the door open revealing a rather long hallway.')
	p('\nWhat do you do?\n1. Explore the hallway\n2. Try opening the door that has no label with one of key')

scenes = {
	'startingroom': startingroom,
	'startroomOP1_branch1': startroomOP1_branch1, 
	'startroomOP2_branch2': startroomOP2_branch2, 
	'startroomOP3_branch3': startroomOP3_branch3,
	'branch1OP1': branch1OP1,
	'branch1OP2': branch1OP2,
	'branch1OP3': branch1OP3
}

currentScene = startingroom

while True:
	currentScene()
	
	userinput = input('\n>').strip()
	try:
		if userinput.upper() == 'E':
			p('\n===inventory===\n', inventory, '\n')
			continue
		elif userinput in currentScene.choices:
			nextscene = currentScene.choices[userinput]
			currentScene = scenes[nextscene]
		elif userinput.lower() == 'exit':
			p('\nSee you again')
			break
		elif userinput.lower() != 'exit' and userinput != currentScene.choices:
			p('Please choose one of the options')
	except:
		p('\nI have not done this part yet :P')
		break
