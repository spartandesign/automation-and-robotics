"""Words and actions for the VEXcode VR screencasts. Positions are pixels on the real screens in vr/."""
def s(cap,*ops,pad=.45): return (cap,pad,[o for o in ops])
def img(n,o=0): return dict(op='img',n=n,o=o)
def tap(x,y,o=.9): return dict(op='tap',x=x,y=y,o=o,len=.5)
def drag(a,b,crop,src,n,o=.8): return dict(op='drag',a=a,b=b,crop=crop,src=src,n=n,o=o,len=1.6)
def ring(*r,o=.2,len=3): return dict(op='ring',r=r,o=o,len=len)
def run(k,n,o=1.3,len=4): return dict(op='run',k=k,n=n,o=o,len=len)
def note(k,b,*x,o=0): return dict(op='note',k=k,b=b,s=x,o=o)
def card(*L,o=.1,gap=.5): return dict(op='card',L=L,o=o,gap=gap)
def zoom(k,o=0): return dict(op='zoom',k=k,o=o)
sc=lambda h,*g:dict(h=h,segs=g)
V={}
V['vr-start']=dict(tag='VEXCODE VR',first='plain',poster=62,scenes=[
 sc('Code a robot with no kit',
  s('VEXcode VR lets you code a robot that lives on your screen. You don’t need a kit.',note('','Practice with a virtual robot','No kit. No cables.','Same kind of blocks you already know.')),
  s('Open your web browser, and go to vr.vex.com. You don’t need an account.',note('Step 1','Go to vr.vex.com','Use your web browser. This isn’t the VEXcode EXP app.')),
  s('If a welcome box opens, choose Students. Then close the tour.',note('Step 1','Close the welcome box','Choose Students. Then tap the X.')),
  s('The drawers are on the left, and your program goes in the middle, just like VEXcode EXP.',ring(2,108,62,290),ring(385,248,120,70,o=2.2),note('','It should look familiar','Drawers on the left.','Your program in the middle.'),pad=.8)),
 sc('Pick a playground',
  s('A playground is the place where your robot drives. Tap Select Playground.',ring(745,2,92,48,len=2.6),tap(791,26,2.9),img('top',3.3),note('Step 2','Tap Select Playground'),pad=1.4),
  s('The first ones are locked, because they cost money. Scroll down to the free ones.',dict(op='swipe',o=2.2,len=1),img('mid',2.9),dict(op='swipe',o=3.8,len=1),img('low',4.5),note('Step 2','Scroll past the locked ones','You don’t have to pay for anything.')),
  s('Tap Grid Map.',ring(440,60,300,200,o=.1,len=1.2),tap(560,140,1.3),img('pg0',1.8),note('Step 2','Tap Grid Map','Each square is 200 mm wide.'),pad=1.2),
  s('It opens on top of your code. Drag the gold bar to move it out of the way.',drag([740,230],[810,312],[450,200,580,386],'pg0','moved',2.2),note('Step 3','Move the window','Drag the gold bar.'),pad=1)),
 sc('Add your blocks',
  s('Drag a drive block under when started. Pick the one that says for 200 millimeters.',zoom('code'),ring(75,238,264,44,o=.2,len=2.2),drag([98,258],[414,197],[75,238,264,45],'moved','drv',2.6),note('Step 4','Drag in “drive forward for”','It snaps under “when started.”'),pad=.8),
  s('Tap the 200, and type 600. How many squares is that?',tap(550,196,.9),img('sel',1.1),img('n600',2.6),note('Step 5','Change 200 to 600','600 ÷ 200 = ?',),pad=1.4),
  s('Now add a turn block. Use the one that says for 90 degrees.',ring(75,374,232,42,o=.2,len=2),drag([98,393],[414,233],[75,374,232,44],'n600','turn',2.2),note('Step 6','Drag in “turn right for”'),pad=.8)),
 sc('Predict',
  s('Pause the video here. Where will the robot stop, and which way will it face?',zoom('playA'),note('Pause','Where will it stop?','Point to the square.','Which way will it face?'),ring(645,340,330,328,o=.3,len=4.5),pad=1.8)),
 sc('Run it',
  s('Tap Start.',zoom('out'),zoom('playA',1.7),tap(969,25,1.1),run('once','runA',1.3),note('Step 7','Tap Start'),pad=2.6),
  s('It drives three squares, and then it turns right.',note('Step 7','3 squares, then a right turn','Was your prediction right?'),pad=.6),
  s('The clock keeps going, even though the robot is done. Tap Stop.',zoom('out',.6),ring(1030,4,40,44,o=1.5,len=2.6),tap(1049,25,3.6),img('stopA',3.8),note('Step 8','Tap Stop','The clock runs until you do.'),pad=1),
  s('Then tap the round arrow to put the robot back at the start.',ring(522,628,38,38,o=.6,len=2.2),tap(540,646,2.6),img('turn',2.9),note('Step 9','Tap the round arrow','Reset before each test.'),pad=1)),
 sc('Save it, and open it again',
  s('Tap File, and then tap Save To Your Device.',tap(138,25,.6),img('fileM',.9),ring(130,216,250,30,o=1.8,len=2.4),note('Step 10','File, then Save To Your Device'),pad=1.1),
  s('To open a project later, tap Load From Your Device. myPLTW calls this step Open.',ring(130,136,250,30,o=.6,len=4),note('','Load From Your Device','You’ll need this for the 2.1 and 2.2 extensions.'),pad=.6)),
 sc('If something goes wrong',
  s('If your robot doesn’t move, check three things.',card(('1','Is every block snapped under “when started”?'),('2','Did you tap Stop and reset the robot?'),('3','Is the playground window open?')),pad=3.6),
  s('Now try your own. Can you drive to a corner of the map?',card(('✓','Change one number.'),('✓','Predict where the robot will stop.'),('✓','Run it. Then reset, and try again.'),o=0),pad=2.2))])
V['vr-loops']=dict(tag='VEXCODE VR · 1.5',first='two',poster=50,scenes=[
 sc('Two kinds of loops',
  s('This video gets you ready for the VR extension in Activity 1.5. You’ll practice two loops on the Grid Map.',note('','Two kinds of loops','repeat: a set number of times.','repeat until: go until a sensor says yes.')),
  s('Start with the two blocks from the first video: drive, and then turn.',zoom('code'),ring(385,125,275,130,o=.4,len=3.5),note('Step 1','Start with these blocks','drive forward for 600 mm','turn right for 90 degrees'))),
 sc('Repeat a set number of times',
  s('Open the Logic drawer. Drag a repeat block under when started.',tap(32,372,.7),img('logic',1),drag([98,325],[414,197],[75,306,118,80],'logic','abv',2.6),note('Step 2','Drag in “repeat”','It’s in the Logic drawer.'),pad=.8),
  s('Look closely. The blocks are under the loop, not inside it. So they won’t repeat.',ring(389,252,266,74,o=1,len=4),note('Watch out','Nothing is inside yet','Only the blocks inside repeat.')),
  s('Drag the drive block inside. The turn block comes with it.',drag([399,272],[411,230],[390,252,264,78],'abv','in10',1.2),note('Step 3','Drag the blocks inside','Grab the top one. The rest come along.'),pad=1),
  s('Tap the 10, and type 4.',tap(458,195,.8),img('in4',1.7),note('Step 4','Change 10 to 4'),pad=1),
  s('Pause and predict. What shape will the robot drive?',zoom('playB'),note('Pause','What shape will it drive?','Trace it with your finger.'),pad=1.8),
  s('Tap Start.',zoom('out'),zoom('playB',1.7),tap(969,25,1.1),run('square','runB',1.3,len=6),note('Step 5','Tap Start','drive, turn','drive, turn','drive, turn','drive, turn'),pad=5.8),
  s('It drove a square. Four sides, four turns, and it ends right where it started.',note('Step 5','It’s a square!','2 blocks inside the loop did the work of 8.'),pad=.6)),
 sc('Repeat until a sensor says yes',
  s('Repeat counts for you. But what if you don’t know how many times you need? Then you can use a sensor.',zoom('code'),note('','No number? Use a sensor.','“repeat until” asks a question each time around.')),
  s('Tap Stop, and reset the robot. Then drag the old loop back to the drawer to delete it.',img('in4'),drag([397,200],[200,480],[390,177,276,138],'in4','ws',3.6),note('Step 6','Delete the old loop','Drag it back to the drawer.'),pad=.7),
  s('Drag in repeat until. It has a hole in it for a question.',drag([84,521],[400,195],[75,502,124,82],'ws','unt',.7),ring(470,180,40,30,o=2.7,len=2.6),note('Step 7','Drag in “repeat until”','The hole is for a yes-or-no question.'),pad=.8),
  s('Open Sensing. Drag FrontEye is near object into the hole.',tap(32,276,.6),img('untS',.9),drag([80,500],[482,195],[69,483,188,34],'untS','eye',2.2),note('Step 8','Drop the question in the hole','“FrontEye is near object?”'),pad=1),
  s('Open Drivetrain, and put drive forward inside the loop.',tap(32,132,.6),img('drwD',.9),drag([82,194],[411,231],[75,174,122,44],'drwD','fwd',2.2),note('Step 9','Put “drive forward” inside','Pick the one with no number.'),pad=1),
  s('Then add stop driving under the loop.',drag([82,580],[400,291],[75,560,86,42],'fwd','stopL',.9),note('Step 10','Add “stop driving” under it','It runs after the loop ends.'),pad=1),
  s('Pause and predict. When will the robot stop?',zoom('playB'),note('Pause','When will it stop?','Look for the question in the loop.'),pad=1.6),
  s('Tap Start.',zoom('out'),zoom('playB',1.7),tap(969,25,1.1),run('until','runC',1.3,len=4.4),note('Step 11','Tap Start','Near an object? No. Keep driving.'),pad=3.9),
  s('The robot kept checking. When the wall was close, the answer was yes. The loop ended, and the robot stopped.',note('Step 11','The sensor ended the loop','You didn’t have to measure the distance.'),pad=.5)),
 sc('Your turn: Coral Reef Cleanup',
  s('Now go to myPLTW, and open the Activity 1.5 Optional Extensions. You’ll use the Coral Reef Cleanup playground.',img('coral'),ring(520,318,590,398,o=1,len=4),note('Your turn','Coral Reef Cleanup','The steps are in myPLTW.')),
  s('Keep an eye on the trash you collect and on your battery.',ring(564,628,92,84,o=.6,len=3.6),note('Your turn','Watch these two numbers','Trash collected','Battery')),
  s('Before you code, draw a flowchart. Answer these three questions.',card(('1','What should repeat?'),('2','What should the sensor look for?'),('3','What happens when the robot gets to the edge?'),gap=.9),pad=3.8),
  s('Start small, test it, and add one block at a time.',card(('✓','Use at least one loop block.'),('✓','Use at least one sensing block.'),('✓','Run it. Reset it. Make it better.'),o=0),pad=2))])
