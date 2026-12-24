"""Every video's words and actions. V[name] = spec. Rebuild: tts.py <name>, then render.py <name> full."""
V={}
def s(cap,*ops,pad=.45): return (cap,pad,list(ops))
# ---------- concept videos ----------
L1='LESSON 1 · AUTOMATING MECHANISMS'; L2='LESSON 2 · SENSORS AND SYSTEMS'
def title(t,m,*segs,**k): return dict(h=t,k='title',m=m,segs=list(segs),**k)
def steps(c,*segs): return dict(h='Your goal',k='steps',c=c,segs=list(segs))
def mech(h,m,t,*segs,**k): return dict(h=h,k='mech',m=m,t=t,segs=list(segs),**k)
def comp(h,c,*segs): return dict(h=h,k='comp',c=c,segs=list(segs))
def recap(*c): return dict(h='Recap',k='list',c=[x[0] for x in c],segs=[s('Let’s recap.',pad=.2)]+[s(x[1],pad=.3) for x in c])
def end(m,cap,id,cast=0,**k): return dict(h='What’s next',k='end',m=m,c=([['▶ Watch the screencast','below this video']] if cast else [])+[['Do it in myPLTW',('Problem ' if id=='3.1' else 'Project ' if id in('1.9','2.5') else 'Activity ')+id]],segs=[s(cap,pad=1.3)],**k)
def walk(slug,id,name,lesson,*sc): V[slug+'-walkthrough']=dict(tag=('PROBLEM' if id=='3.1' else 'PROJECT' if id in('1.9','2.5') else 'ACTIVITY')+f' {id} · WALKTHROUGH',title=name,lesson=lesson,scenes=list(sc))

def work(h,q,rows,*segs,**k): return dict(h=h,k='work',q=q,rows=rows,segs=list(segs),**k)
def code(h,prog,do,*segs,**k): return dict(h=h,k='code',prog=prog,do=do,segs=list(segs),**k)
def B_(k,*p,i=0,**o): return dict(k=k,p=list(p),i=i,**o)
_v=lambda x:dict(v=x); _ask=dict(h='Optical2 found an object?')
_open=['spin',_v('Motor1'),_v('forward'),'for',dict(n='90'),'degrees']; _shut=['spin',_v('Motor1'),_v('reverse'),'for',dict(n='90'),'degrees']
def matrix(h,cols,rows,win,*segs,**k): return dict(h=h,k='matrix',cols=cols,rows=rows,win=win,segs=list(segs),**k)
def prog(h,m,blocks,do,*segs,**k): return dict(h=h,k='prog',m=m,prog=blocks,do=do,segs=list(segs),**k)
MC=['We have the parts','Fits the time','Meets the need']
walk('a1-1','1.1','Welcome Interns!',L1,
 title('Welcome Interns!','crank',s('You turn one gear. Then the gear next to it turns, and the one after that.',pad=.4),s('In this activity, you build your first gear train, and learn to predict what it will do.',pad=.7),r=.2),
 mech('Three names to know','crank',['Driving gear: your hand turns it','Idler gear: sits in between','Driven gear: the last one'],s('The driving gear is the input. The hand crank turns it.',pad=1),s('The idler gear sits in the middle, and passes the motion along.',pad=1),s('The driven gear is the output. It does the job.',pad=1),r=.2),
 dict(h='Watch me: predict the directions',k='mech',m='trace',t=['CW = clockwise, like a clock','Gears that touch turn opposite ways','Flip at every gear','The fifth gear turns clockwise'],st=[dict(n=5,k=1),dict(n=5,k=2),dict(n=5,k=4),dict(n=5,k=5)],r=.12,segs=[s('Here are five gears. The first one turns clockwise. That is the way a clock turns.',pad=.7),s('Gears that touch turn opposite ways. So the second one turns counterclockwise.',pad=.9),s('I go down the line, and flip at every gear. Clockwise. Counterclockwise.',pad=.9),s('One more flip. The fifth gear turns clockwise.',pad=1.4)]),
 dict(h='Your turn',k='mech',m='trace',t=['The first gear turns CCW. What about the sixth?','Five flips: the sixth turns clockwise'],st=[dict(n=6,k=1,ccw=1),dict(n=6,k=6,ccw=1)],r=.0001,segs=[s('Your turn. Six gears, and the first one turns counterclockwise. Which way does the sixth one turn? Pause, and point to each gear.',pad=6.3),s('There are five flips. So the sixth gear turns clockwise.',pad=1.6)]),
 work('Watch me: build one step',None,[[1,'Find the parts','Match the picture and the size'],[2,'Build it','One person reads, one builds'],[3,'Spin it','Does it turn easily?'],[4,'Then go on','Never skip the check']],s('Now, how to follow a build guide. I do every step the same way.',pad=.4),s('First, I find the parts. I check the size, because some shafts look almost the same.',pad=.6),s('Then I build it, while my partner reads the step out loud.',pad=.6),s('Then I spin it. If it sticks now, it will stick later.',pad=.6),s('If it turns easily, we go to the next step.',pad=1),m='onetwo',r=.15),
 comp('If the crank is hard to turn',[['Too tight',['Collar pressed on the frame','It rubs and slows down'],0],['Just right',['A tiny gap by the collar','The shaft spins freely'],1]],s('If the crank is hard to turn, look at the collars. A collar that presses on the frame will rub.',pad=.7),s('Slide it back a little. Leave a tiny gap, about as thick as a card.',pad=1.2)),
 recap(['Input: driving. Output: driven.','The driving gear is the input. The driven gear is the output.'],['Touching gears turn opposite ways','Gears that touch turn opposite ways.'],['Flip at every gear','To predict the last gear, flip at every gear.'],['Check each step before the next','Check each step before you do the next one.']),
 end('onetwo','Now practice on this page. Then open myPLTW, and build your gear train.','1.1'))
V['a1-1-walkthrough']['speed']=.9

M0=[B_('ev','when started'),B_('mo','spin',_v('FirstMotor'),_v('forward')),B_('mo','stop',_v('FirstMotor'))]
M1=[B_('ev','when started'),B_('mo','spin',_v('FirstMotor'),_v('forward')),B_('lo','wait',dict(n='4'),'seconds'),B_('mo','stop',_v('FirstMotor'))]
walk('a1-2','1.2','On the Move',L1,
 title('On the Move','motor',s('Last time, your hand turned the gears. Now a program will do it.',pad=.7),r=.25),
 work('Input, process, output','How does a microwave work?',[[1,'Input: you press Start','Information goes in'],[2,'Process: its computer decides','It follows a program'],[3,'Output: the plate turns','Something happens']],s('Every automated system has three parts. Think about a microwave.',pad=.5),s('Input. You press start.',pad=.8),s('Process. The little computer inside decides what to do.',pad=.8),s('Output. The plate turns, and the food gets hot. As you build, look for all three in your system.',pad=1.2),m='system',r=.3),
 dict(h='Watch me: plug in the motor',k='mech',m='wire',t=['Start with the Brain','Motor: Smart Port 1'],wire=[0,1],segs=[s('Put the battery in the Brain, and turn it on.',pad=.8),s('Plug the motor into Smart Port 1. Push until you hear a click.',pad=1.4)]),
 comp('The ports have to match',[['Won’t work',['Cable in Port 1','VEXcode says Port 3'],0],['Works',['Cable in Port 1','VEXcode says Port 1'],1]],s('The Brain sends power to the port your code names. If the cable is somewhere else, nothing moves.',pad=.8),s('So pick the same port in VEXcode. Then give the motor a clear name.',pad=1.2)),
 prog('Watch me: be the Brain','motor',M0,[[0,dict(a=0),'No wait block'],[1,dict(a=.02),'Spin…'],[2,dict(a=.03),'…and stop, right away']],s('I will act like the Brain, and run one block at a time. This program has no wait.',pad=.8),s('Spin the motor. Done. Next block.',pad=.4),s('Stop the motor. That took less than a blink, so the gears hardly moved.',pad=1.3),z=22),
 prog('Now add a wait','motor',M1,[[1,dict(a=.1),'Spin'],[2,dict(a=2.1),'Wait 4 seconds. Keep spinning!',.2,5.4],[3,dict(a=2.1),'Stop']],s('Now I add a wait. Spin the motor.',pad=.5),s('Wait four seconds. I don’t go to the next block yet, so the motor keeps spinning.',pad=1.4),s('Then I stop it.',pad=1.2),z=22),
 work('Your turn','You change the wait from 6 to 2, but you don’t download it. How long does the motor spin?',[[1,'6 seconds','The Brain has the old program'],[1,'Download every time','Change, download, run',2.8]],s('Your turn. You change the wait from six seconds to two. But you forget to download. How long will the motor spin? Pause, and decide.',pad=6.3),s('Six seconds. The Brain still has the old program. Every time you change something, download it, and then run it.',pad=1.4),m='motor',ask=0,r=.2),
 recap(['Input, process, output','Every system has an input, a process, and an output.'],['Match the ports','Match the port in VEXcode to the port on the Brain.'],['A wait gives the motor time','A wait block gives the motor time to work.'],['Change, download, run','Change it, download it, and run it.']),
 end('motor','Next, watch the programming screencast. Then add your motor in myPLTW.','1.2',1))
V['a1-2-walkthrough']['speed']=.9

M3=[B_('ev','when started'),B_('lo','wait',dict(n='3'),'seconds'),B_('mo','spin',_v('FirstMotor'),_v('forward')),B_('lo','wait',dict(n='4'),'seconds'),B_('mo','stop',_v('FirstMotor'))]
walk('a1-3','1.3','Rescue Mission',L1,
 title('Rescue Mission','robot',s('Some places are too dangerous for people. So a rescue team sends a robot.',pad=.4),s('In this activity, you turn your gear train into a robot that drives.',pad=.7),r=.2),
 mech('From gears to wheels','robot',['The motor turns the gears','The gears turn the wheels'],s('It starts with the gear train you already built. The motor turns the gears.',pad=.8),s('Now the gears turn the wheels, and the robot drives.',pad=1.2),r=.25),
 mech('Give every shaft two supports','support',['One support: the shaft tilts','Two supports: the shaft stays straight'],s('Look at the wheel on the left. The shaft is held in one place, so it tilts and wobbles.',pad=1),s('On the right, it is held in two places, so it stays straight.',pad=1.4),r=.3),
 prog('Watch me: read the program','robot',M3,[[1,dict(x=120),'Wait 3: time to step back'],[2,dict(x=150),'Spin: the robot starts',.3,1],[3,dict(x=640),'Wait 4: keep driving',.2,4],[4,dict(x=640),'Stop']],s('This program has two waits. The first one gives me time to step back.',pad=1),s('Then the motor spins, and the robot starts to drive.',pad=.4),s('The second wait is how long it drives.',pad=2.2),s('Then it stops.',pad=1),z=21),
 work('Watch me: find the problem','The robot won’t move.',[[1,'Is the Brain on?','Yes. Keep looking.'],[2,'Do the ports match?','No! Cable: 2. VEXcode: 1.'],[3,'Fix one thing. Test again.','It drives!']],s('My robot won’t move. I don’t change everything. I check one thing at a time.',pad=.5),s('Is the Brain on? Yes. So that isn’t it.',pad=.7),s('Do the ports match? No! My cable is in Port 2, but the code says Port 1.',pad=.7),s('I fix that one thing, and test again. It drives. And I write down what fixed it.',pad=1.2),m='wire',o=dict(n=1,p=1,mp=2)),
 work('Your turn','Trial 1: 96 cm. Trial 2: 94 cm. Trial 3: 61 cm. What do you notice?',[[1,'Trial 3 is very different','Something changed'],[1,'Look before you go on','A loose wheel? A bad start?',2.6]],s('Your turn. A robot goes ninety-six centimeters, then ninety-four, then sixty-one. What do you notice? What would you check? Pause, and think.',pad=6.3),s('Trial three is very different. Something changed. Maybe a wheel got loose, or the robot started in the wrong place.',pad=1.4),m='robot',ask=0,r=.15),
 comp('Write comments that help',[['Not helpful',['“Spin motor”','It only repeats the block'],0],['Helpful',['“Drive to the survivor”','It says why'],1]],s('Last, add comments. “Spin motor” only repeats the block.',pad=.7),s('“Drive to the survivor” tells a teammate why it is there.',pad=1.2)),
 recap(['Two supports for every shaft','Give every shaft two supports.'],['Check one thing at a time','Check one thing at a time.'],['Same start, same program, 3 trials','Test it the same way three times.'],['Comments say why','Write comments that say why.']),
 end('robot','Next, watch the programming screencast. Then build your robot in myPLTW.','1.3',1,r=.2))
V['a1-3-walkthrough']['speed']=.9

M4=[B_('ev','when',_v('BumperA'),_v('pressed')),B_('mo','spin',_v('FirstMotor'),_v('forward')),B_('lo','wait',dict(n='2'),'seconds'),B_('mo','spin',_v('FirstMotor'),_v('reverse')),B_('lo','wait',dict(n='2'),'seconds'),B_('mo','stop',_v('FirstMotor'))]
_x=lambda x,p=False:dict(x=x,bump=1,press=p)
walk('a1-4','1.4','Robot Shuffle',L1,
 title('Robot Shuffle','shuffle',s('Your client wants a robot that says thank you with a dance.',pad=.4),s('But it should start only when someone presses a button.',pad=.7),r=.25),
 comp('What is an event?',[['When started',['Runs right away','Nobody has to press anything'],0],['When bumper pressed',['Waits for someone','Runs each time it’s pressed'],1]],s('Until now, your program ran right away.',pad=.5),s('An event block waits for something to happen. Here, it waits for someone to press the bumper.',pad=1.1)),
 work('Watch me: read what the client wants','A different client wants a birthday robot.',[[1,'“Starts with a press”','Test: press it. Does it start?'],[2,'“Goes out and comes back”','Test: does it end at the start?'],[3,'“Lasts 4 seconds”','Test: time it']],s('First, I read what the client wants. I turn each one into a test.',pad=.4),s('It starts with a press. So I press it, and see if it starts.',pad=.7),s('It goes out and comes back. So I mark the floor, and see if it ends in the same place.',pad=.7),s('It lasts four seconds. So I time it.',pad=1.2),m='shuffle',r=.25),
 work('Watch me: make a flowchart',None,[[1,'Oval: bumper pressed','Start'],[2,'Box: forward 2 seconds','One move'],[3,'Box: back 2 seconds','One move'],[4,'Oval: stop','End']],s('Next, I plan. I draw it before I touch the iPad.',pad=.4),s('An oval for the start. The bumper gets pressed.',pad=.6),s('A box for the first move. Forward, two seconds.',pad=.6),s('Another box. Back, two seconds. One move in each box.',pad=.6),s('And an oval for the end. That list of steps is called an algorithm.',pad=1.1),m='shuffle',r=.25),
 prog('Now turn boxes into blocks','robot',M4,[[0,_x(200,True),'The event: a press'],[2,_x(540),'Box 1: forward 2 seconds',.2,2.6],[4,_x(200),'Box 2: back 2 seconds',.2,2.6],[5,_x(200),'End: stop']],s('Now each box turns into blocks. The event comes first.',pad=.8),s('Box one. Spin forward, and wait two seconds.',pad=.7),s('Box two. Spin in reverse, and wait two seconds.',pad=.7),s('Then stop. It ended where it started.',pad=1.2),z=20),
 work('Your turn','Forward 3 seconds. Back 1 second. Does it end where it started?',[[1,'No. It stops too far forward','3 out, but only 1 back'],[1,'Fix: back 3 seconds','3 out and 3 back',2.6]],s('Your turn. A robot goes forward for three seconds, and back for one. Will it end where it started? Pause, and decide.',pad=6.3),s('No. It goes out for three seconds, but comes back for only one. It needs to go back for three seconds, too.',pad=1.4),m='robot',o=_x(430),ask=0),
 comp('Two people, one program',[['Driver',['Holds the iPad','Moves the blocks'],1],['Navigator',['Reads the flowchart','Catches mistakes'],1]],s('Work in pairs. The driver holds the iPad and moves the blocks.',pad=.5),s('The navigator reads the plan, and says, “Next is back, two seconds.” Then you swap.',pad=1.1)),
 recap(['An event starts the program','An event starts the program.'],['Turn each need into a test','Turn each thing the client wants into a test.'],['Flowchart first, blocks second','Make the flowchart first, and the blocks second.'],['Driver and navigator swap','The driver and navigator swap jobs.']),
 end('shuffle','Next, watch the programming screencast. Then plan your own dance in myPLTW.','1.4',1))
V['a1-4-walkthrough']['speed']=.9

M5=[B_('ev','when',_v('BumperA'),_v('pressed')),B_('lo','repeat',dict(n='3'),c=1),B_('mo','spin',_v('FirstMotor'),_v('forward'),i=1),B_('lo','wait',dict(n='1'),'seconds',i=1),B_('mo','spin',_v('FirstMotor'),_v('reverse'),i=1),B_('lo','wait',dict(n='1'),'seconds',i=1),B_('mo','stop',_v('FirstMotor'))]
walk('a1-5','1.5','Looping Shuffles',L1,
 title('Looping Shuffles','loop',s('The client loved the dance. Now they want it longer.',pad=.4),s('You could copy the blocks again and again. But there is a better way.',pad=.7),r=.45),
 work('Watch me: find the pattern','Clap, clap, stomp, clap, clap, stomp, clap, clap, stomp',[[1,'Clap, clap, stomp…','Say it out loud'],[2,'Clap, clap, stomp','The smallest group that repeats'],[3,'It happens 3 times','That is your loop number']],s('Here is a pattern. Say it with me.',pad=.4),s('Clap, clap, stomp. Clap, clap, stomp. Clap, clap, stomp.',pad=.6),s('What is the smallest group that repeats? It isn’t just clap, clap. It is clap, clap, stomp.',pad=.8),s('How many times? Three. So I would use a repeat three loop.',pad=1.2),m='loop',r=.45,o=dict(n=3)),
 prog('Watch me: be the Brain','robot',M5,[[1,_x(200),'Pass 1 of 3'],[2,_x(500),'Forward',.2,1.3],[4,_x(200),'Back',.2,1.3],[1,_x(200),'Pass 2 of 3. Then pass 3.'],[6,_x(200),'Loop done. Stop.']],s('Now I act like the Brain. Repeat three. This is pass number one.',pad=.6),s('Spin forward. Wait one second.',pad=.5),s('Spin in reverse. Wait one second.',pad=.5),s('Now I go back to the top of the loop, for pass two. Then I do it one more time.',pad=.9),s('Three passes. The loop is done, so I go to the next block, and stop.',pad=1.2),z=19),
 comp('Repeat or forever?',[['Repeat',['Stops after your number','The next blocks run'],1],['Forever',['Never stops on its own','Blocks after it never run'],0]],s('A repeat loop stops when it reaches your number.',pad=.5),s('A forever loop never ends by itself. Think about which one fits your client.',pad=1.2)),
 work('Your turn','Repeat 5. Inside: spin, wait 2, spin back, wait 1. How long does it run?',[[1,'One pass: 2 + 1 = 3 seconds','Add the waits'],[2,'5 × 3 = 15 seconds','Times the number of passes']],s('Your turn. A repeat five loop has a two-second wait and a one-second wait inside. How long does the whole loop run? Pause, and work it out.',pad=6.3),s('First, find one pass. Two plus one is three seconds.',pad=.7),s('Five passes, three seconds each. Fifteen seconds.',pad=1.4),m='loop',ask=0,r=.45,o=dict(n=5)),
 comp('Why loops are easier to change',[['Copied 5 times',['Want a longer wait?','Change it 5 times'],0],['In a loop',['Want a longer wait?','Change it once'],1]],s('What if the client wants every move to be slower? With copied blocks, you change every copy.',pad=.6),s('In a loop, you change it one time.',pad=1.2)),
 recap(['Find the smallest part that repeats','Find the smallest part that repeats.'],['Count how many times','Count how many times it happens.'],['Repeat ends. Forever doesn’t.','Repeat ends. Forever doesn’t.'],['Things that happen once stay outside','Anything that happens only once stays outside the loop.']),
 end('loop','Next, watch the programming screencast. Then loop your own dance in myPLTW.','1.5',1,r=.4))
V['a1-5-walkthrough']['speed']=.9

walk('a1-6','1.6','Time to Switch Gears',L1,
 title('Time to Switch Gears','ratio',s('Two gears. One is big, and one is small. Which one turns faster?',pad=1.2),s('I will solve some gear problems out loud, and you will try one, too.',pad=.8),r=.2),
 mech('Two names to know','ratio',['Driving gear: gets turned first','Driven gear: gets pushed'],s('The driving gear gets turned first, by a motor or your hand.',pad=.6),s('Its teeth push the driven gear. The driven gear is the output.',pad=1),o=dict(a=40,b=20),r=.12),
 mech('Watch me: count the turns','ratio',['Both marks start at the top','Turn the driving gear 1 time','1 turn in, 2 turns out'],s('First, I count turns. Both marks start at the top.',pad=.8),s('Now I turn the driving gear one time. Watch the small gear.',pad=6.2),s('The big gear turned once. The small gear turned twice. So one turn in gives me two turns out.',pad=1),o=dict(a=40,b=20),rot=[[1,3.4,6,1]]),
 work('Watch me: use the teeth',None,[[1,'Driving: 40   Driven: 20','Count the teeth'],[2,'20 : 40','Write driven first'],[3,'1 : 2','Divide both sides by 20'],[4,'Faster output','1 turn in, 2 turns out']],s('I can get the same answer without turning anything.',pad=.4),s('Step one. Count the teeth. Forty on the driving gear, and twenty on the driven gear.',pad=.7),s('Step two. Write the ratio. The driven gear goes first. Twenty to forty.',pad=.8),s('Step three. Reduce it, like a fraction. Divide both sides by twenty. That is one to two.',pad=1),s('Step four. Say what it means. One turn in, two turns out. The output is faster.',pad=1.2),o=dict(a=40,b=20),rot=[[4,3,4,1]]),
 work('Your turn','Driving gear: 16 teeth. Driven gear: 48 teeth. What is the ratio?',[[1,'48 : 16','Driven first'],[2,'3 : 1','Divide both sides by 16'],[3,'Slower output','3 turns in, 1 turn out']],s('Now you try. The driving gear has sixteen teeth. The driven gear has forty-eight. Pause here, and find the ratio.',pad=6.3),s('Here is how I did it. Driven goes first, so I wrote forty-eight to sixteen.',pad=.6),s('I divided both sides by sixteen, and got three to one.',pad=.7),s('The driving gear turns three times to turn the output once. The output is slower.',pad=1.5),o=dict(a=16,b=48),rot=[[3,.5,6,3]],ask=0),
 mech('Speed and torque trade places','winch',['Both sides use the same motor','Big drives small: fast, but weak','Small drives big: slow, but strong','You can’t have more of both'],s('Torque is turning force. Here are two lifts with the same motor.',pad=.8),s('On the left, a big gear drives a small gear. It lifts fast, but it can lift only one block.',pad=1),s('On the right, a small gear drives a big gear. It lifts slowly, but it can lift four blocks.',pad=1),s('That is the trade. When speed goes up, torque goes down.',pad=1.2),r=.42),
 work('Watch me: choose the gears','The motor turns at 120 rpm. A toy carousel needs 40 rpm.',[[1,'Slower','So a small gear drives a big one'],[2,'120 ÷ 40 = 3','It has to be 3 times slower'],[3,'12 drives 36','The driven gear has 3 times the teeth'],[4,'120 ÷ 3 = 40 rpm','Check it with math']],s('Last one. My motor turns at one hundred twenty rpm. That means turns in one minute. My toy carousel needs forty.',pad=.6),s('Do I need faster or slower? Slower. So a small gear drives a big gear.',pad=.8),s('How many times slower? One hundred twenty divided by forty is three.',pad=.8),s('So the driven gear needs three times as many teeth. I pick twelve and thirty-six.',pad=.8),s('Then I check. One hundred twenty divided by three is forty. It works.',pad=1.2),o=dict(a=12,b=36),rot=[[3,0,12,3]]),
 recap(['Teeth ratio = driven : driving','For the ratio from teeth, write driven first. Then reduce it.'],['Big drives small: faster','A big gear driving a small gear makes the output faster.'],['Small drives big: more torque','A small gear driving a big gear gives more torque.'],['Show your math, then check it','Show your math, and check it.']),
 end('ratio','Now try the practice problems on this page. Then open myPLTW, and count your gears.','1.6'))
V['a1-6-walkthrough']['speed']=.9

walk('a1-7','1.7','It Is Universal',L1,
 title('It Is Universal','ujoint',s('What if a shaft has to bend and still keep turning?'),r=.3),
 steps([['Build','a cat toy from someone’s sketch'],['Test','the joint on flat and bumpy ground'],['Improve','the sketch']],s('Your goal: build a cat toy from a sketch, test how it moves over bumps, and draw a better sketch.',pad=.8)),
 mech('The universal joint','ujoint',['Straight: the motion passes through'],s('A universal joint connects two shafts. When one side turns, the other side turns too.',pad=1.2),o=dict(g=0),r=.35),
 mech('Now bend it','ujoint',['Bent: it still turns'],s('Even at an angle, it keeps turning. That is how the toy can roll over a bump.',pad=1.5),o=dict(g=35),r=.35),
 comp('Be gentle',[['Too rough',['Fast cranking','Sharp bends','Pins can pop out'],0],['Just right',['Slow cranking','Gentle bends','Stop if it sticks'],1]],s('The pins are tiny. Fast cranking or a sharp bend can pop them out.'),s('Turn it slowly, and stop if it sticks.',pad=1)),
 comp('Draw a useful sketch',[['Hard to build from',['No labels','No sizes'],0],['Easy to build from',['Main parts labeled','At least one size','Arrows show what moves'],1]],s('A sketch with no labels is hard to build from.'),s('Add labels, a size, and an arrow that shows what moves.',pad=1)),
 recap(['It turns, even when it’s bent','A universal joint turns, even when it is bent.'],['Slow and gentle','Turn it slowly and gently.'],['Label, size, arrow','A good sketch has labels, a size, and arrows.']),
 end('ujoint','Now open myPLTW and build your cat toy.','1.7'))

walk('a1-8','1.8','Bevel Up',L1,
 title('Bevel Up','bevel',s('Sometimes motion has to turn a corner. Bevel gears can do that.'),r=.25),
 steps([['Design','a device at least 12 inches tall'],['Build','it with bevel gears'],['Check','every requirement']],s('Your goal: design and build a reach-and-look device that is at least twelve inches tall. Your crank turns the head.',pad=.8)),
 mech('Around the corner','bevel',['Crank turns this way. The head turns that way.'],s('Bevel gears are shaped like cones. The crank shaft lies flat, and the head shaft points up. The turn goes around a ninety degree corner.',pad=1.5),r=.3),
 comp('Bevel gear or universal joint?',[['Bevel gears',['The corner stays the same','Can change the speed'],1],['Universal joint',['The angle can change','Speed doesn’t get faster overall'],1]],s('Use bevel gears when the corner never moves.'),s('Use a universal joint when the angle keeps changing.',pad=1)),
 comp('If the gears skip',[['Why it happens',['The gears drift apart','The shaft wobbles'],0],['How to fix it',['Support both shafts','Keep supports close to the gears'],1]],s('Gears skip when they drift apart.'),s('Support both shafts, close to the gears.',pad=1)),
 recap(['Bevel gears turn a corner','Bevel gears turn a corner.'],['Keep them pressed together','Keep them pressed together.'],['Measure against the requirements','Measure your device against the requirements.']),
 end('bevel','Now open myPLTW and design your device.','1.8'))

walk('p1-9','1.9','Purposeful Design',L1,
 title('Purposeful Design','plant',s('In this project, you pick a client and build something that helps.',pad=.4),s('First, watch a sample team do it. Your client and your idea will be different.',pad=.8),r=.35),
 work('Step 1: write the brief',None,[[1,'Ms. Reyes, a teacher','Who needs help?'],[2,'Her wrists hurt','What is hard for her?'],[3,'One press, a quarter turn','What must it do?'],[4,'Fits on a windowsill','What are the limits?']],s('The team starts with the person, not the machine.',pad=.4),s('Who needs help? Ms. Reyes. She grows plants by a window.',pad=.6),s('What is hard for her? Plants lean toward the light, so she has to turn the pots. But her wrists hurt.',pad=.6),s('What must it do? One press turns the plant a quarter turn.',pad=.6),s('And it has to fit on her windowsill.',pad=1),m='plant',r=.4),
 work('Your turn','Which one can you test with yes or no?',[[1,'“It starts with one press”','Try it. Yes or no?'],[1,'“It’s easy to use”','That’s an opinion',2.6]],s('Your turn. Which requirement can you test? “It is easy to use,” or “It starts with one press.” Pause, and pick one.',pad=6.3),s('“It starts with one press.” You can try it and see. “Easy to use” is an opinion.',pad=1.4),m='plant',ask=0,r=0),
 matrix('Step 2: let the matrix choose',MC,[['Crane that lifts the pot',0,0,1],['Motor right under the pot',1,1,0],['Turntable with gears',1,1,1]],2,s('A crane would help her. But they don’t have the parts, and it would take too long.',pad=1.4),s('A motor under the pot is quick to build. But it has less torque, so a heavy pot can stop it.',pad=1.4),s('A turntable with gears gets all three checks.',pad=2.2),s('So they build the turntable, even though the crane sounded more fun.',pad=1)),
 work('Step 3: plan it with math','The plate has to turn 90 degrees.',[[1,'12 drives 36','Slower, with more torque'],[2,'36 ÷ 12 = 3','Motor turns 3 times as far'],[3,'90 × 3 = 270','Degrees for the motor']],s('Next, they plan. The plate has to turn ninety degrees.',pad=.4),s('A twelve-tooth gear drives a thirty-six-tooth gear. That is slower, with more torque.',pad=.7),s('So the motor has to turn three times as far as the plate.',pad=.7),s('Ninety times three is two hundred seventy degrees.',pad=1.2),m='plant',r=.35),
 prog('Step 4: code one behavior','plant',[B_('ev','when',_v('BumperB'),_v('pressed')),B_('mo','set',_v('Motor1'),'velocity to',dict(n='25'),'%'),B_('mo','spin',_v('Motor1'),_v('forward'),'for',dict(n='270'),'degrees')],[[0,dict(q=0,press=False),'One press starts it'],[1,dict(q=0,press=True),'Slow, so nothing spills'],[2,dict(q=1,press=False),'A quarter turn',.3,2.4]],s('The code is short. When she presses the bumper, it starts.',pad=.7),s('The motor goes slowly, so nothing spills.',pad=.7),s('Then it turns two hundred seventy degrees, and the plant turns ninety.',pad=1.2),z=22),
 work('Step 5: test, fix, test again',None,[[1,'Version 1: only 30 degrees','Fix: change 90 to 270'],[2,'Version 2: the pot slid','Fix: slow down, add a rim'],[3,'Version 3: missed button','Fix: a bigger label']],s('Now they test. The first version is almost never right, and that is normal.',pad=.4),s('Version one turned only thirty degrees. They forgot the gear math. They changed ninety to two hundred seventy.',pad=.7),s('In version two, the pot slid. They slowed the motor down, and added a rim.',pad=.7),s('In version three, Ms. Reyes couldn’t find the button. They added a bigger label.',pad=1.2),m='plant',r=.4),
 recap(['Clear brief','Write a brief you can test.'],['Matrix picks the idea','Let the matrix pick the idea.'],['Change one thing, test again','Change one thing, and test again.'],['Practice the pitch','And practice your pitch with a timer.']),
 end('cycle','See the whole sample project on this page. Then open myPLTW and meet with your team.','1.9'))
V['p1-9-walkthrough']['speed']=.9

D1=[B_('ev','when started'),B_('lo','if',_ask,'then',c=1),B_('wi','set',_v('LEDA'),_v('on'),i=1),B_('mo',*_open,i=1)]
D2=[B_('ev','when started'),B_('lo','forever',c=1),B_('lo','if',_ask,'then',i=1,c=1),B_('wi','set',_v('LEDA'),_v('on'),i=2),B_('mo',*_open,i=2),B_('lo','wait',dict(n='3'),'seconds',i=2),B_('mo',*_shut,i=2),B_('lo','else',i=1,e=1),B_('wi','set',_v('LEDA'),_v('off'),i=2)]
walk('a2-1','2.1','Makes Sense',L2,
 title('Makes Sense','door',s('An automatic door opens before you touch it. How does it know you are there?',pad=1),r=.35),
 mech('The motor is your door','dial',['There is no door to build','90 degrees to open, 90 degrees back'],s('You won’t build a real door in this activity. The motor stands in for it.',pad=.8),s('It turns ninety degrees to open. Then it turns ninety degrees back to close.',pad=2.2),r=.4),
 dict(h='Watch me: plug in three parts',k='mech',m='wire',t=['Start with the Brain','Motor: Smart Port 1','Optical sensor: Smart Port 2','LED: 3-Wire Port A','Names and ports match'],wire=[0,1,2,3,4],segs=[s('First, the wiring. Put the battery in the Brain, and turn it on.',pad=.8),s('The motor goes in Smart Port 1. Push the cable in until it clicks.',pad=.9),s('The optical sensor goes in Smart Port 2. It gets its own Smart Cable.',pad=.9),s('The LED goes in 3-Wire Port A. That port has a letter, not a number.',pad=.9),s('Now check. Every name and port in VEXcode has to match the Brain.',pad=1.2)]),
 code('Watch me: be the Brain',D1,[[-1,0,0,0,'No loop'],[1,0,0,0,'Is someone there? No.'],[-1,0,0,0,'Skip. The program is over.'],[-1,1,0,0,'Nothing is checking']],s('Now I will act like the Brain. This program has no loop.',pad=.8),s('First question. Did the sensor find an object? No one is there, so the answer is no.',pad=.9),s('I skip these blocks. Nothing is left to do, so the program ends.',pad=.9),s('Then someone walks up. The door stays closed, because the program is already over.',pad=1.3),z=22),
 code('Now add a forever loop',D2,[[1,0,0,0,'Ask again and again'],[8,0,0,0,'No. Run the else part.'],[4,1,1,1,'Yes! Light on, door open.',1.2],[6,1,0,1,'Wait, then close',2.6],[2,0,0,1,'Back to the question']],s('Here is the program with a forever loop. It asks the question again and again.',pad=.9),s('No one is there. So I run the else part. The light stays off.',pad=.9),s('Now a person walks up. The answer is yes. The light turns on, and the door opens.',pad=1.2),s('I wait three seconds, so they can walk through. Then the door closes.',pad=1.2),s('The person leaves. The loop goes back to the top, and I ask again.',pad=.9)),
 code('Your turn',D2,[[2,0,0,1,''],[8,0,0,0,'No. The else part turns the light off.']],s('Your turn. The person is gone, but the light is still on. Which block runs next? Pause here, and decide.',pad=6.3),s('No one is there, so the answer is no. The else part runs, and it turns the light off.',pad=1.4),ask=0),
 recap(['Sense, decide, act','Sense, decide, act.'],['If asks a yes-or-no question','If asks a yes or no question.'],['Forever keeps checking','Forever keeps checking.'],['Turn the LED off, too','And remember to turn the LED off, too.']),
 end('door','Next, watch the programming screencast. Then automate your door in myPLTW.','2.1',1))
V['a2-1-walkthrough']['speed']=.9

walk('a2-2','2.2','Color Coded',L2,
 title('Color Coded','color',s('Your sensor can do more than see that something is there. It can tell what color it is.'),r=.35),
 steps([['Read','the hue of each cube'],['Decide','which color it is'],['Show','the right message']],s('Your goal: read the color of a cube, and show the right message on the Brain.',pad=1.2)),
 mech('Hue is a number','color',['Hue goes from 0° to 359° around the wheel'],s('The sensor reports hue as a number on a wheel, from 0 to 359. Red is at both ends.',pad=2),r=.35),
 comp('Break it into parts',[['All at once',['Every color together','Hard to find the bug'],0],['One part at a time',['Get blue working','Test it','Then add green'],1]],s('If you code every color at once, bugs are hard to find.'),s('Get blue working first. Test it. Then add the next color.',pad=1)),
 comp('Keep the screen clear',[['Never cleared',['BLUE BLUE','BLUE GREEN','BLUE BLUE'],0],['Cleared each time',['BLUE'],1]],s('Without a clear block, old words pile up.'),s('Clear the screen, then print. Now it is easy to read.',pad=1)),
 recap(['Hue is a number, 0 to 359','Hue is a number from 0 to 359.'],['One color at a time','Code one color at a time.'],['Clear, then print','Clear, then print.'],['Test with real cubes','Test with real cubes, in your room’s light.']),
 end('color','Next, watch the programming screencast. Then write your own in myPLTW.','2.2',1))

walk('a2-3','2.3','Follow Me',L2,
 title('Follow Me','cam',s('A motor only spins. So how do you make something go up and down?'),r=.25),
 steps([['Build','a cam and a follower'],['Sense','when a person comes near'],['Decorate','it for your client']],s('Your goal: build a decoration that moves up and down when a person comes near.',pad=1.2)),
 mech('Cam and follower','cam',['The wide side lifts the follower'],s('The cam spins off-center. When its wide side comes around, it lifts the follower. Then the follower drops again.',pad=2),r=.25),
 comp('How far does it move?',[['Shaft near the center',['Small movement'],0],['Shaft far from the center',['Bigger movement'],1]],s('If the shaft is close to the center of the cam, the follower barely moves.'),s('Move the shaft farther out, and the follower moves more.',pad=1)),
 comp('Keep it standing',[['Tips over',['Narrow base','Heavy top'],0],['Stays up',['Wide base','Brain down low','Light decoration'],1]],s('A tall build with a narrow base tips over.'),s('Make the base wide, keep the Brain low, and keep the decoration light.',pad=1)),
 recap(['A cam turns spinning into up and down','A cam turns spinning into up and down.'],['Farther off-center, bigger move','Farther off-center means a bigger move.'],['Wide base, light top','Build a wide base and a light top.'],['The sensor starts it','The sensor starts it when someone is near.']),
 end('cam','Next, watch the programming screencast. Then build yours in myPLTW.','2.3',1))

walk('a2-4','2.4','End of the Line',L2,
 title('End of the Line','chain',s('How do you move parts across a factory? One answer is a chain.'),r=.2),
 steps([['Build','a chain drive with a crank'],['Set','the chain tension'],['Test','it with cubes']],s('Your goal: build a chain drive that carries cubes from one end to the other when you turn the crank.',pad=.8)),
 mech('How a chain drive works','chain',['One chain, two sprockets, same direction'],s('The crank turns one sprocket. The chain pulls the other one along. Both sprockets turn the same way.',pad=2),r=.22),
 comp('Set the tension',[['Trouble',['Too tight: hard to turn','Too loose: it can skip'],0],['Just right',['Press the middle','It moves a little'],1]],s('Too tight, and it is hard to turn. Too loose, and it can skip.'),s('Press the middle of the chain. It should move just a little.',pad=1)),
 comp('Line it up',[['Crooked',['The chain slides off'],0],['Straight',['Look from above','Sprockets in one line'],1]],s('If the sprockets aren’t lined up, the chain slides off.'),s('Look from above, and line them up.',pad=1)),
 recap(['A chain carries motion far','A chain carries motion across a distance.'],['Sprockets turn the same way','Both sprockets turn the same way.'],['A small dip is just right','A small dip in the chain is just right.'],['Test more than once','Test it more than once.']),
 end('chain','Now open myPLTW and build your assembly line.','2.4',r=.2))

DF=[B_('ev','when started'),B_('lo','forever',c=1),B_('lo','if',_ask,'then',i=1,c=1),B_('wi','set',_v('LEDA'),_v('on'),i=2),B_('mo',*_open,i=2),B_('lo','wait',dict(n='5'),'seconds',i=2),B_('mo',*_shut,i=2),B_('lo','else',i=1,e=1),B_('wi','set',_v('LEDA'),_v('off'),i=2)]
walk('p2-5','2.5','Helping Hand',L2,
 title('Helping Hand','flag',s('In this project, your system has to notice something, and then help someone.',pad=.4),s('Watch a sample team first. Your client and your idea will be different.',pad=.8),r=.4),
 work('Step 1: start with the user',None,[[1,'Mr. Dan serves lunch','Who will use it?'],[2,'He can’t hear people wait','What is hard for him?'],[3,'He can see across the room','What can he do well?'],[4,'A flag he can see','How will he know?']],s('The team talks to their user before they plan anything.',pad=.4),s('Mr. Dan serves lunch. He is hard of hearing, and the room is loud.',pad=.6),s('When he turns around, he can’t hear that someone is waiting.',pad=.6),s('But he sees very well. So a beep won’t help him.',pad=.6),s('He needs something he can see, like a flag and a light.',pad=1),m='flag',r=.4),
 matrix('Step 2: let the matrix choose',MC,[['Loud buzzer',0,1,0],['Button that lights an LED',1,1,0],['Sensor that raises a flag',1,1,1]],2,s('A buzzer is loud, but Mr. Dan can’t hear it. And they don’t have one.',pad=1.3),s('A button with a light could work. But people with full trays can’t press it.',pad=1.3),s('A sensor that raises a flag gets all three checks.',pad=2.2),s('It works with no hands, and he can see it from far away.',pad=1)),
 work('Step 3: sense, decide, act',None,[[1,'Sense: optical sensor','Is someone at the counter?'],[2,'Decide: if-then-else','Yes or no?'],[3,'Act: flag up, light on','For 5 seconds']],s('Next, they plan the system in three parts.',pad=.4),s('Sense. The optical sensor looks for a person at the counter.',pad=.7),s('Decide. An if-then-else block answers yes or no.',pad=.7),s('Act. The flag goes up, and the light turns on.',pad=1.2),m='flag',r=.4),
 prog('Step 4: code one behavior at a time','flag',DF,[[8,dict(p=0,up=0,lit=False),'No one: light off'],[3,dict(p=1,up=0,lit=True),'Someone is waiting: light on',.6],[4,dict(p=1,up=1,lit=True),'Then the flag goes up'],[6,dict(p=1,up=0,lit=True),'Wait, then lower it',2.4]],s('They get the light working first. When no one is there, it stays off.',pad=.8),s('When someone walks up, the light turns on.',pad=1),s('Once the light works, they add the flag. It turns ninety degrees, and goes up.',pad=1),s('It waits five seconds, and comes back down. If the person is still there, the loop raises it again.',pad=1.6)),
 work('Your turn','The flag goes up, but no one is there. What do you check first?',[[1,'Where the sensor points','It can see the counter'],[1,'Tilt it up. Test again.','One change at a time',3]],s('Your turn. The flag keeps going up, but no one is there. What would you check first? Pause, and decide.',pad=6.3),s('Check where the sensor is pointing. Theirs could see the edge of the counter. They tilted it up, and tested again.',pad=1.4),m='flag',o=dict(p=0,up=1,lit=1),ask=0),
 work('Step 5: test, fix, test again',None,[[1,'Version 1: 3 false alarms','Fix: tilt the sensor up'],[2,'Version 2: hard to notice','Fix: a bigger, orange flag'],[3,'Version 3: 5 out of 5','Mr. Dan saw every one']],s('They wrote down every test.',pad=.3),s('Version one had three false alarms. They tilted the sensor.',pad=.7),s('In version two, Mr. Dan didn’t notice the flag. They made it bigger, and orange.',pad=.7),s('In version three, he saw it five times out of five.',pad=1.2),m='flag',r=.4),
 recap(['Start with the user','Start with the user.'],['Sense, decide, act','Sense, decide, act.'],['One behavior at a time','Program one behavior at a time.'],['Numbers show it got better','Use numbers to show it got better.']),
 end('flag','See the whole sample project on this page. Then open myPLTW and start your brief.','2.5'))
V['p2-5-walkthrough']['speed']=.9

DS=[B_('ev','when',_v('BumperB'),_v('pressed')),B_('mo','spin',_v('Motor1'),_v('forward')),B_('lo','wait',dict(n='3'),'seconds'),B_('mo','stop',_v('Motor1')),B_('mo','spin',_v('Motor3'),_v('forward')),B_('lo','wait',dict(n='4'),'seconds'),B_('mo','stop',_v('Motor3')),B_('mo','spin',_v('Motor1'),_v('reverse')),B_('lo','wait',dict(n='3'),'seconds'),B_('mo','stop',_v('Motor1'))]
walk('p3-1','3.1','Show Your Skills','LESSON 3 · CREATE AND AUTOMATE',
 title('Show Your Skills','stage',s('This is your capstone. Your team picks the problem, and builds the solution.',pad=.4),s('Watch a sample team first. Your project will be your own.',pad=.8),r=.45),
 comp('What your system needs',[['Must have',['At least two mechanisms','At least one input','At least one output'],1],['And',['Lights, signs, or decorations','that invite people to use it'],1]],s('Your system needs at least two mechanisms, one input, and one output.',pad=.5),s('It also needs visual cues, so people know what to do.',pad=1)),
 work('Section A: the brief',None,[[1,'Mrs. Kim reads to little kids','Who is it for?'],[2,'They stop listening','What is the problem?'],[3,'A stage kids can start','What must it do?'],[4,'Works 3 times in a row','How will we test it?']],s('Here is the sample team’s brief.',pad=.3),s('Mrs. Kim reads stories to little kids at the library.',pad=.6),s('After a few minutes, they stop listening.',pad=.6),s('She needs a small moving stage that a five-year-old can start.',pad=.6),s('And it has to work three times in a row, with no one fixing it.',pad=1),m='stage',r=.45),
 matrix('Section B: let the matrix choose',MC,[['Robot that turns pages',0,0,1],['One spinning star',1,1,0],['Boat and whale stage',1,1,1]],2,s('A page-turning robot is a great idea. But it needs parts and time they don’t have.',pad=1.4),s('A spinning star is easy. But it has only one mechanism, and it doesn’t tell a story.',pad=1.4),s('The boat and whale stage gets all three checks.',pad=2.2),s('That is the one they build.',pad=.8)),
 mech('Section C: two mechanisms','stage',['Two mechanisms, one press','Chain drive: moves the boat across','Cam: pushes the whale up and down'],s('Look under the stage. Two mechanisms do two different jobs.',pad=1),s('The chain drive carries the boat across. You built one in 2.4.',pad=1.4),s('The cam pushes the whale up and down. You built one in 2.3.',pad=2.4),rot=[[0,0,1.5,.3],[1,.6,3.4,1.05],[2,.6,4.6,1.25]]),
 prog('Section D: one part at a time','stage',DS,[[0,dict(x=0,w=0,press=True),'A press starts the show'],[1,dict(x=1,w=0,press=False),'The boat sails across',.3,2.6],[4,dict(x=1,w=3,press=False),'The whale pops up',.3,4],[7,dict(x=0,w=3,press=False),'The boat goes home',.3,2.6]],s('A press starts the show.',pad=.9),s('First, they got the boat working by itself. It sails for three seconds, and stops.',pad=.8),s('Then they added the whale. It runs for four seconds.',pad=2),s('Last, the boat goes back to the start, so it is ready for the next kid.',pad=1.2),z=19),
 work('Your turn','Three of five kids just stood there and waited. What do you change?',[[1,'Add a clue they can see','A sign, an arrow, a light'],[1,'Don’t explain it out loud','The design should show them',3.4]],s('Your turn. In the first test, three of five kids just stood there. They didn’t know what to do. What would you change? Pause, and decide.',pad=6.3),s('Add a clue they can see, like a big sign and an arrow. If you have to explain it, the design isn’t finished.',pad=1.4),m='stage',ask=0,o=dict(plain=1)),
 work('Section E: two rounds of testing',None,[[1,'Build log: boat hit the end','Fix: wait 3, not 4'],[2,'Round 1: 2 of 5 kids started it','Fix: sign, arrow, and light'],[3,'Round 2: 5 of 5 kids','Ran 3 times in a row']],s('Look at how the numbers changed.',pad=.3),s('In the build log, the boat hit the end. They made the wait shorter.',pad=.7),s('In round one, two of five kids started it on their own. They added a sign, an arrow, and a light.',pad=.7),s('In round two, all five did. That is real evidence.',pad=1.2),m='stage',r=.45),
 comp('Your class days',[['Plan it',['Day 1: brief','Day 3: matrix','Day 4: design plan'],1],['Make it',['Day 6: version 1','Days 7 and 9: tests','Day 10: showcase'],1]],s('Your plan is finished by the end of day four.',pad=.4),s('Version one runs by day six, and the showcase is day ten. The due date is on Canvas.',pad=1.2)),
 recap(['Two mechanisms, an input, an output','Two mechanisms, an input, and an output.'],['Main job first, decorations last','Get the main job working first. Decorate last.'],['Show people what to do','Show people what to do.'],['Test twice, and count','Test it twice, and count what happens.']),
 end('stage','See the whole sample project on this page. Then open myPLTW, meet with your team, and choose your client.','3.1'))
V['p3-1-walkthrough']['speed']=.9

# ---------- iPad screencasts ----------
b=lambda k,*p,**x:dict(k=k,p=list(p),**x)
v=lambda t:{'v':t}; n=lambda t:{'n':str(t)}; h=lambda t:{'h':t}
ST=b('ev','when started')
def spin(m='FirstMotor',d='forward',**x): return b('mo','spin',v(m),v(d),**x)
def spinf(m,d,**x): return b('mo','spin',v(m),v(d),'for',n(90),v('degrees'),**x)
def stopb(m='FirstMotor',**x): return b('mo','stop',v(m),**x)
def wait(t,**x): return b('lo','wait',n(t),'seconds',**x)
def cm(t,**x): return b('cm',t,**x)
FOR=b('lo','forever',c=1); rep=lambda t:b('lo','repeat',n(t),c=1)
iff=lambda t,**x:b('lo','if',({'h':t} if t else {'h':'      ','e':1}),'then',c=1,**x)
els=lambda **x:b('lo','else',e=1,**x)
led=lambda t,**x:b('wi','set',v('LEDA'),'to',v(t),**x)
# actions
def drag(p,at,fr,slot=0,o=0,drag=None):
    d=dict(op='prog',p=p,at=at,slot=slot,o=o,len=2.7); d['from']=fr
    if drag: d['drag']=drag
    return d
edit=lambda p,at,o=.6:dict(op='prog',p=p,at=at,o=o,len=1.5)
trash=lambda p:dict(op='prog',p=p,at=-1,trash=1,o=.3,len=1.8)
dl=lambda o=.3:dict(op='dl',o=o,len=3.2); run=lambda o=.3:dict(op='run',o=o,len=.8)
view=lambda o=0,**x:dict(op='view',o=o,v=x); vel=lambda x,o=0:dict(op='vel',v=x,o=o); hi=lambda i,o=0:dict(op='hi',i=i,o=o)
msg=lambda *m,o=0:dict(op='msg',m=list(m) or None,o=o)
proj=lambda t,o=.3:dict(op='proj',n=t,o=o,len=3)
def add(t,name,port,wire=0,o=.2): return dict(op='add',type=t,name=name,port=port,wire=wire,o=o,len=6.5 if wire else 5.9)
def fix(first,*c): return dict(h='If it doesn’t work',segs=[s(first,dict(op='check',c=[x[0] for x in c]),pad=.2)]+[s(x[1],pad=.35) for x in c])
def fin(cap,m='Now do it in myPLTW'): return dict(h='Your turn',segs=[s(cap,dict(op='end',m=m),pad=1.6)])
sc=lambda h_,*g:dict(h=h_,segs=list(g))
def cast(slug,id,start,*scenes,name=None,**k): V[name or slug+'-screencast']=dict(tag=(f'ACTIVITY {id} · VEXCODE SCREENCAST' if id else 'iPAD SETUP · SCREENCAST'),start=start,scenes=list(scenes),**k)
PW='Is the Brain on, and is its battery charged?'

cast('', '',[ST],
 sc('Get ready',s('This video shows how to connect your iPad to your EXP Brain.'),s('Put the battery in the Brain. Press the Check button to turn it on.',view(o=1.6,checkp=1),view(o=2.6,checkp=0,screen=['Ready'])),
  s('Open the VEXcode EXP app. If your iPad asks to use Bluetooth, choose OK.',msg('“VEXcode EXP” would like','to use Bluetooth → choose OK',o=1.2),pad=1)),
 sc('Connect',s('Tap the Brain icon at the top. Then tap Connect.',msg(),dict(op='conn',o=.3,len=1.9)),
  s('Find your Brain’s name in the list. Tap it, and then tap Connect.',dict(op='list',o=0),dict(op='pick',o=1.4,len=2.2),pad=.8)),
 sc('Enter the code',s('Now look at the Brain. It shows a four-digit code.',dict(op='away',o=.2),pad=1),
  s('Type that code on your iPad, and tap Submit.',dict(op='code',o=.3,len=3.2)),
  s('The Brain icon turns green. You’re connected, and you don’t need a cable.',msg('Green Brain = connected'),pad=1)),
 sc('Save your project',s('Tap the project name at the top. Type a name, and save it.',msg(),proj('A12_RunMotor_TT')),s('After that, the app saves your changes for you.',pad=.8)),
 sc('Download and run',s('Tap Download to send your program to the Brain.',dl()),s('Tap Run to start it. Tap Stop to end it.',run(.2),dict(op='stop',o=2.4,len=.8)),
  s('Or press the Check button on the Brain to run it there.',view(o=.8,checkp=1),view(o=1.8,checkp=0),pad=1)),
 fix('If your iPad can’t find the Brain, try these.',['Is Bluetooth on in iPad Settings?','Is Bluetooth on, in your iPad’s Settings?'],['Did you pick your own Brain’s name?','Did you pick your own Brain’s name?'],['Turn the Brain and the app off and on','Turn the Brain off and on. Close the app, and open it again.']),
 fin('You’re ready to code.','Ready to code'),name='ipad-setup',conn=False,view=dict(kind='none',ports=[],screen=[''],title='Your EXP Brain'))

A12=[ST,spin(),wait(10),stopb()]
cast('a1-2','1.2',[ST],
 sc('Meet the screen',s('This screencast shows the programming for Activity 1.2, On the Move, on your iPad.'),s('Blocks live in the drawers on the left. Your program goes in the middle.'),s('Plug the motor into Smart Port 1. Then connect your iPad to the Brain with Bluetooth.',view(ports=[1]),pad=.8)),
 sc('Save it first',s('Tap the project name. Call it A12_RunMotor, plus your initials.',proj('A12_RunMotor_TT'))),
 sc('Tell VEXcode about the motor',s('Tap the Devices icon. It looks like a port. Tap Add a device, and pick Motor, and then Port 1. Name it FirstMotor, and tap Done.',add('MOTOR','FirstMotor',1),pad=.6)),
 sc('Spin, then stop',s('Open the Motion drawer. Drag a spin block under when started.',drag([ST,spin()],1,'Motion',0)),s('Then drag in a stop block.',drag([ST,spin(),stopb()],2,'Motion',2))),
 sc('Predict',s('Pause the video here. What do you think will happen when you run it?',msg('Pause and predict','What will the motor do?'),pad=1.6)),
 sc('Run it: what happened?',s('Tap Download, and then tap Run.',msg(),dl(),run(3.4),hi(2,4),hi(-1,4.8),pad=1.2),s('It looks like nothing happened! The Brain ran both blocks so fast that the motor never got going.',view(note='Motor: no real movement',bad=1),msg('spin → stop','just a tiny moment apart',o=2.5),pad=.8)),
 sc('Add the missing wait',s('Open the Logic drawer, and drag a wait block in between.',msg(),view(note=None),drag([ST,spin(),wait(1),stopb()],2,'Logic',0)),s('Tap the 1, and change it to ten.',edit(A12,2)),s('Download it again. The Brain keeps the old program until you do.',dl())),
 sc('Run it again',s('Now run it. The motor spins for ten seconds, and then it stops.',run(.2),hi(2,.7),vel(.3,.7),view(o=.7,note='Motor spinning'),vel(0,10.7),hi(3,10.7),view(o=10.7,note='Stopped at 10 seconds'),hi(-1,11.6),pad=7.5)),
 fix('If yours doesn’t move, check three things.',['Same port in VEXcode and on the Brain?','Does the port in VEXcode match the port on the Brain?'],['Brain on, battery charged?',PW],['Newest version downloaded?','Did you download your newest version?']),
 fin('Now it’s your turn. Open myPLTW and finish Activity 1.2.'),view=dict(kind='train',ports=[]),poster=62)

R0=A12; R1=[ST,wait(1),spin(),wait(10),stopb()]; R2=[ST,wait(3),spin(),wait(10),stopb()]; R3=[ST,wait(3),spin(),wait(4),stopb()]
R4=[ST,cm('Drive to the survivor, then stop'),wait(3),spin(),wait(4),stopb()]; R5=[ST,cm('Drive to the survivor, then stop'),cm('Time to step back'),wait(3),spin(),wait(4),stopb()]
cast('a1-3','1.3',R0,
 sc('Open your old program',s('In Activity 1.3, you use the program from 1.2 to drive your Res-Q-Bot.'),s('Tap File, then Open, and choose your RunMotor project. Connect to your Brain.',dict(op='tap',x=153,y=91,o=.3),pad=.8)),
 sc('Stop the surprise start',s('Right now, the robot takes off the moment you run it. Let’s give you time to step back.',hi(1,.5)),s('Drag a wait block right under when started.',hi(-1),drag(R1,1,'Logic',0)),s('Change it to three seconds.',edit(R2,1))),
 sc('Set the distance',s('The second wait is how long the robot drives. Ten seconds is a long way! Change it to four.',hi(3,.3),edit(R3,3,3.6),pad=.6)),
 sc('Download and test',s('Tap Download. You’re using Bluetooth, so there is no cable to unplug.',dl()),s('Put the robot on the floor, with a clear path in front.'),s('Run it from the Brain. Press the Check button.',view(o=1.6,checkp=1),view(o=2.4,checkp=0),hi(1,2.4),pad=.8),
  s('It waits three seconds, drives for four, and stops.',view(note='Waiting…',screen=['A12_RunMotor']),hi(1),hi(2,2.6),vel(1.1,2.6),view(o=2.6,note='Driving'),hi(3,2.8),vel(0,6.6),hi(4,6.6),view(o=6.6,note='Stopped'),hi(-1,7.4),pad=4.5)),
 sc('Add comments',s('When it works, add comments. Open the Logic drawer, and scroll to the bottom. Drag a comment to the top.',view(note=None),drag([ST,cm('comment')]+R3[1:],1,'Comments',0,1)),s('Tap it, and write what the program is for.',edit(R4,1)),s('Add another one where a teammate might get confused.',drag(R5,2,'Comments',0),pad=.8)),
 fix('If the robot doesn’t drive well, check one thing at a time.',['Loose collar or gear on the shaft?','Is a collar or gear loose on the shaft?'],['Wheels rubbing on the frame?','Are the wheels rubbing on the frame?'],['Newest version downloaded?','Did you download your newest version?']),
 fin('Now it’s your turn. Test your own robot three times, and write down how far it goes.'),proj='A12_RunMotor_TT',devs='F',view=dict(kind='robot'),poster=50)

BU=b('ev','when',v('BumperA'),v('pressed'))
S1=[BU,spin(),wait(1)]; SF=[BU,spin(),wait(2),spin(d='reverse'),wait(2),stopb()]
cast('a1-4','1.4',[ST],
 sc('Start a new project',s('In Activity 1.4, a bumper switch starts the robot’s dance. Have your flowchart next to you.'),s('Make a new blocks project, and name it A14_Shuffle.',proj('A14_Shuffle'))),
 sc('Add both devices',s('Add the motor first. Pick Motor, then Port 1, and name it FirstMotor.',add('MOTOR','FirstMotor',1)),s('Now add the bumper. Pick 3-Wire, then Bumper, then Port A. This port has a letter, not a number.',add('BUMPER','BumperA',1,1),view(o=4.5,wire='A'),pad=.8)),
 sc('Start with the event',s('You don’t need when started this time. Drag it back to the drawer to delete it.',trash([])),s('Open the 3-Wire drawer. Drag out when bumper pressed.',drag([BU],0,'3-Wire',0))),
 sc('Build from your flowchart',s('Now add one block for each box in your flowchart. First, spin forward.',drag([BU,spin()],1,'Motion',0,.8)),s('Then a wait, so the robot has time to move. Make it two seconds.',drag(S1,2,'Logic',0),edit([BU,spin(),wait(2)],2,3.2)),
  s('Now go the other way. Drag another spin, and change it to reverse.',drag([BU,spin(),wait(2),spin()],3,'Motion',0),edit(SF[:4],3,3.3)),s('Add one more wait, and then a stop.',drag([*SF[:4],wait(2)],4,'Logic',0),drag(SF,5,'Motion',2,2.9))),
 sc('Test it',s('Tap Download, and then Run. Nothing moves yet. It’s waiting for you.',dl(),run(3.4),view(o=4,note='Waiting for a press'),pad=1.4),
  s('Press the bumper. There’s the dance!',view(o=.6,hand=1),view(o=1,press=1),hi(0,1),view(o=1.5,press=0,hand=0,note='Dancing'),hi(1,1.3),vel(1.1,1.3),hi(2,1.5),vel(-1.1,3.3),hi(3,3.3),hi(4,3.5),vel(0,5.3),hi(5,5.3),view(o=5.3,note='Finished. Press to go again.'),hi(-1,6.2),pad=4.2)),
 fix('If the press does nothing, check these.',['Bumper in Port A on the Brain?','Is the bumper plugged into Port A on the Brain?'],['Port A picked in Devices?','Did you pick Port A in Devices?'],['Did you tap Run first?','Did you tap Run first? The program has to be running to notice the press.']),
 fin('Now it’s your turn. Build the dance from your own flowchart, and swap driver and navigator.'),view=dict(kind='robot',bump=1),poster=60)

IN=[spin(i=1),wait(2,i=1),spin(d='reverse',i=1),wait(2,i=1)]
G0=SF; G1=[BU,rep(10),*IN,stopb()]; G2=[BU,rep(3),*IN,stopb()]; GF=[BU,FOR,*IN,stopb()]; G3=[BU,cm('Dance: forward and back, 3 times'),rep(3),*IN,stopb()]
def passes(k,t0):
    o=[]
    for j in range(k):
        t=t0+j*2; o+=[view(o=t,note=f'Pass {j+1} of {k}'),hi(2,t),vel(1.4,t),hi(4,t+1),vel(-1.4,t+1)]
    return o+[vel(0,t0+2*k),hi(6,t0+2*k),view(o=t0+2*k,note='Loop finished. Then stop.'),hi(-1,t0+2*k+1)]
cast('a1-5','1.5',G0,
 sc('Save a copy',s('In Activity 1.5, you make the dance longer with a loop. Open your Shuffle project.'),s('Tap File, then Save As, and call it LoopingShuffle. Now your old one is safe.',dict(op='tap',x=153,y=91,o=.2),proj('LoopingShuffle',1.8))),
 sc('Find the part that repeats',s('Look at the moves. Forward, wait, reverse, wait. That is the part to repeat.',hi(1,1.4),hi(2,2.1),hi(3,2.8),hi(4,3.5),pad=.9),s('The stop block happens only once, at the end. It stays outside the loop.',hi(5,.3),pad=.8)),
 sc('Add the repeat loop',s('Open the Logic drawer. Drag a repeat block around the moves.',hi(-1),drag(G1,1,'Logic',1)),s('Check that all four blocks are inside, and stop is below it.'),s('Change the ten to three.',edit(G2,1))),
 sc('Test it',s('Download, run, and press the bumper.',dl(),run(3.4),view(o=4.6,press=1,hand=1),view(o=5.1,press=0,hand=0),pad=.6),s('It does the moves three times. Then it leaves the loop and stops. This video is sped up.',*passes(3,.5),pad=3)),
 sc('What if you used forever?',s('With a forever loop, the robot never gets to the stop block.',view(note=None),edit(GF,1,.3),hi(6,2),msg('This block never runs',o=2.2),pad=1.2),s('This client wants an ending, so go back to repeat.',msg(),edit(G2,1,.8))),
 sc('Add a comment',s('Add a comment that explains the loop. Comments are at the bottom of the Logic drawer. Then compare it with your old program.',drag(G3,1,'Comments',0),pad=.9)),
 fix('If the dance looks wrong, check these.',['All four moves inside the loop?','Are all four moves inside the loop?'],['A wait after every spin?','Is there a wait after every spin?'],['Stop block below the loop?','Is the stop block below the loop?']),
 fin('Now it’s your turn. Loop your own dance, and count the blocks you saved.'),proj='A14_Shuffle',devs='FB',view=dict(kind='robot',bump=1,wire='A'),poster=55)

FO='Optical2 found an object?'; o1=lambda i:spinf('Motor1','forward',i=i); o2=lambda i:spinf('Motor1','reverse',i=i)
D1=[ST,iff('')]; D2=[ST,iff(FO)]; D3=[ST,iff(FO),o1(1)]; D4=[ST,FOR,iff(FO,i=1),o1(2)]
D5=[ST,FOR,iff(FO,i=1),led('on',i=2),o1(2)]; D6=D5+[els(i=1),led('off',i=2)]
D7=[*D5,wait(3,i=2),els(i=1),led('off',i=2)]; D8=[*D5,wait(3,i=2),o2(2),els(i=1),led('off',i=2)]
cast('a2-1','2.1',[ST],
 sc('Add three devices',s('In Activity 2.1, you program a door that opens by itself. Name the project A2_1DetectObject.',proj('A2_1DetectObject',2.6)),s('Add the motor in Port 1.',add('MOTOR','Motor1',1)),s('Add the LED. Pick 3-Wire, then LED, then Port A.',add('LED','LEDA',1,1),view(o=4.5,wire='A')),s('Then add the optical sensor in Port 2.',add('OPTICAL','Optical2',2),view(o=4,ports=[1,2]))),
 sc('Ask a question',s('Open the Logic drawer. Drag an if-then block under when started.',drag(D1,1,'Logic',3)),s('Open Sensing. Drag “found an object” into the empty space.',drag(D2,1,'Sensing',0,drag=dict(k='se',p=[h(FO)]))),s('Inside it, spin the motor to open the door.',drag(D3,2,'Motion',1))),
 sc('Run it: what happened?',s('Download and run it. Then put your hand in front of the sensor.',dl(),run(3.4),hi(1,3.9),hi(-1,4.4),view(o=5.2,p=1),pad=1.6),s('Nothing! The program checked one time, before your hand was there.',view(note='Checked once. Program over.',bad=1),pad=1)),
 sc('Keep checking',s('Drag a forever loop around the if-then block.',view(note=None,p=0),drag(D4,1,'Logic',2)),s('Now it checks again and again. Download, run, and try your hand.',dl(),run(3.4),view(o=4.6,p=1,note='Sees a hand → door opens'),vel(1.6,4.7),hi(3,4.7),vel(0,5.4),hi(-1,6),pad=1.8)),
 sc('Light the LED',s('Open the 3-Wire drawer. Drag “set LEDA on” above the spin block.',view(p=0,note=None),dict(op='pos',v=0,o=0),drag(D5,3,'3-Wire',1)),s('The LED won’t turn off by itself. Switch to an if-then-else, and set the LED off in the else part.',drag(D6,5,'Logic',4,.6),pad=.8)),
 sc('Close the door',s('Add a wait for three seconds, so people can walk through.',drag(D7,5,'Logic',0)),s('Add another spin block, and change it to reverse. That closes the door.',drag(D8,6,'Motion',1))),
 sc('Test the whole thing',s('Download it and run it. A person walks up. The light turns on, and the door opens.',dl(),run(3.3),view(o=4.4,p=1),view(o=4.7,lit=1,note='LED on, door opens'),hi(3,4.7),vel(1.6,4.9),hi(4,4.9),vel(0,5.6),hi(5,5.6),pad=.8),s('It waits. Then the door closes, and the light goes off.',view(o=.8,p=0,note='Waiting 3 seconds'),vel(-1.6,1.8),hi(6,1.8),view(o=1.8,note='Door closes'),vel(0,2.5),view(o=2.9,lit=0,note='LED off'),hi(8,2.9),hi(-1,3.8),pad=1.4)),
 fix('If it doesn’t work, check these.',['LED wire turned the right way?','Is the LED plugged in the right way around?'],['Sensor in Port 2, LED in Port A?','Is the sensor in Port 2, and the LED in Port A?'],['If-then inside the forever loop?','Is the if-then block inside the forever loop?']),
 fin('Now it’s your turn. Add comments, and test your door in myPLTW.'),motor='Motor1',view=dict(kind='door',ports=[1]),poster=74)

pr=lambda t,**x:b('sc','print',n(t),**x); CL=lambda **x:b('sc','clear screen',**x); CU=lambda **x:b('sc','set cursor to row',n(1),'column',n(1),**x)
qb='Optical2 detects blue?'; qg='Optical2 detects green?'
C1=[ST,b('lo','forever',c=1)]; C2=[*C1,iff('',i=1)]; C3=[*C1,iff('Optical2 detects red?',i=1)]; C4=[*C1,iff(qb,i=1)]; C5=[*C4,pr('Blue Detected!',i=2)]; C6=[*C5,wait(1,i=1)]
C7=[ST,FOR,CL(i=1),iff(qb,i=1),pr('Blue Detected!',i=2),wait(1,i=1)]; C8=[ST,FOR,CL(i=1),CU(i=1),*C7[3:]]
C9=[*C8[:6],iff(qb,i=1),pr('Blue Detected!',i=2),wait(1,i=1)]; C10=[*C8[:6],iff(qg,i=1),pr('Blue Detected!',i=2),wait(1,i=1)]; C11=[*C8[:6],iff(qg,i=1),pr('Green Detected!',i=2),wait(1,i=1)]
cast('a2-2','2.2',[ST],
 sc('Set up the sensor',s('In Activity 2.2, the Brain names the color it sees. Call the project A2_2ColorCoded.',proj('A2_2ColorCoded',2.4)),s('Add the optical sensor in Port 2.',add('OPTICAL','Optical2',2),view(o=4,ports=[2]))),
 sc('Start with one color',s('We’ll get blue working first. Drag in a forever loop, so it keeps checking.',drag(C1,1,'Logic',2)),s('Put an if-then block inside.',drag(C2,2,'Logic',3)),s('From Sensing, add the block that detects a color. Change red to blue.',drag(C3,2,'Sensing',1,drag=dict(k='se',p=[h('Optical2 detects red?')])),edit(C4,2,3.2)),s('From Screen, add a print block. Type “Blue Detected!”',drag(C5,3,'Screen',0)),s('Add a short wait at the bottom of the loop.',drag(C6,4,'Logic',0))),
 sc('Test blue',s('Download it, run it, and hold up a blue cube.',dl(),run(3.3),view(o=4.6,cube=2),pad=1.2),s('It works, but the words pile up.',view(screen=['Blue Detected!']),view(o=.8,screen=['Blue Detected!','Blue Detected!']),view(o=1.6,screen=['Blue Detected!']*3,note='Screen is filling up',bad=1),pad=1.4)),
 sc('Clear the screen',s('Put clear screen at the top of the loop.',view(note=None,cube=-1,screen=['EXP Brain']),drag(C7,2,'Screen',2)),s('Then set the cursor to row one, column one, so each message starts in the same place.',drag(C8,3,'Screen',1),pad=.6)),
 sc('Copy it for green',s('Touch and hold the if block, and choose Duplicate.',hi(4,.4),msg('Touch and hold → Duplicate',o=.8),edit(C9,6,2),pad=.8),s('Change blue to green in both places.',msg(),edit(C10,6,.5),edit(C11,7,2))),
 sc('Test both',s('Download and run. Try green, and then blue.',dl(),run(3.3),view(o=4.4,cube=1,note='Green cube'),hi(6,4.4),view(o=4.8,screen=['Green Detected!']),view(o=6.8,cube=2,note='Blue cube'),hi(4,6.8),view(o=7.2,screen=['Blue Detected!']),hi(-1,8.6),dict(op='view',v={},o=9),pad=1),s('Do the same thing for red. Then check it against what your client needs.',pad=.8)),
 fix('If nothing prints, check these.',['Cube close to the sensor?','Is the cube close to the sensor?'],['Right color picked in the block?','Did you pick the right color in the block?'],['Room too dark or too bright?','Is the room too dark, or is there a bright glare?']),
 fin('Now it’s your turn. Add red and your comments, and test every cube.'),view=dict(kind='color',ports=[],cube=-1),poster=56)

F1=[ST,FOR]; F2=[ST,FOR,b('lo','if',{'h':'      ','e':1},'then',c=1,i=1),els(i=1)]; F3=[ST,FOR,iff(FO,i=1),els(i=1)]; F4=[ST,FOR,iff(FO,i=1),spin('Motor1',i=2),els(i=1)]; F5=[*F4,stopb('Motor1',i=2)]
F6=[ST,FOR,iff(FO,i=1),spin('Motor1',i=2),wait(1,i=2),els(i=1),stopb('Motor1',i=2)]; F7=[ST,FOR,iff(FO,i=1),spin('Motor1',i=2),wait(5,i=2),els(i=1),stopb('Motor1',i=2)]
cast('a2-3','2.3',[ST],
 sc('Test the build first',s('In Activity 2.3, a sensor starts your cam. Turn the cam by hand first, to make sure it moves freely.'),s('Name the project A2_3FollowMe.',proj('A2_3FollowMe'))),
 sc('Add the devices',s('Add the motor in Port 1.',add('MOTOR','Motor1',1)),s('Add the optical sensor in Port 2.',add('OPTICAL','Optical2',2),view(o=4,ports=[1,2]))),
 sc('Build the program',s('You’ve used this pattern before. Start with a forever loop.',drag(F1,1,'Logic',2)),s('Add an if-then-else inside it.',drag(F2,2,'Logic',4)),s('The question is, “Did the sensor find an object?”',drag(F3,2,'Sensing',0,drag=dict(k='se',p=[h(FO)]))),s('If yes, spin the motor.',drag(F4,3,'Motion',0)),s('Else, stop the motor.',drag(F5,5,'Motion',2))),
 sc('Test it',s('Download and run it. Walk up to it, and the follower moves.',dl(),run(3.3),hi(5,3.8),view(o=4.6,p=1,note='Someone is near'),hi(3,4.7),vel(.45,4.7),pad=2),s('Walk away, and it stops.',view(o=.8,p=0,note='No one near'),hi(5,.9),vel(0,.9),pad=1.3)),
 sc('Make it last longer',s('Want it to keep moving for a bit? Add a wait after spin, and set it to five seconds.',view(note=None),hi(-1),drag(F6,4,'Logic',0,.8),edit(F7,4,3.8),pad=.6)),
 fix('If it doesn’t move right, check these.',['Follower sliding freely?','Does the follower slide freely in its guide?'],['Collar tight on the cam’s shaft?','Is the collar tight on the cam’s shaft?'],['Sensor facing the person?','Is the sensor facing the person?']),
 fin('Now it’s your turn. Get it moving first. Decorate it last.'),motor='Motor1',view=dict(kind='cam',ports=[1]),poster=43)
if __name__=='__main__': print(len(V),sum(len(x['scenes']) for x in V.values()))
