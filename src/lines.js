// Everything Sir Reginald (and the desserts) can say. tools/voice.py records each line, so change a text here and record again.
const LINES = {
  intro: ['Good evening. I am Sir Reginald. And I am very hard to please.', 'I bet you can’t cut one cake exactly in half.', 'You again? Good. I’m starving. Impress me.', 'Straight cuts, please. My eyes are watching. Both of them.'],
  lesson: ['I am Sir Reginald. You cut, I eat. Pull the wheel back, and let go. Pull further to throw harder.', 'Cut a dessert exactly in half, and your score multiplies. I adore symmetry. It’s all I adore.', 'You get three throws to fill that bar. And when the wheel comes near me, tap! I’ll hit it back. I am very sporty.'],
  hello: ['You again. Fine. Amaze me.', 'I have eaten in palaces. This is not one.', 'I skipped breakfast for this. And second breakfast.'],
  half: ['Fifty-fifty. I felt something.', 'Twins! Beautiful twins!', 'So straight I could cry.', 'Put that in a museum. After I eat it.', 'Purr-fect. I’ve waited years to say that.', 'Symmetry! Quick, hold my monocle.', 'Equal! My own mother never shared this fairly.'],
  streak: ['I’m dancing. Why am I dancing?!', 'My hips! They’re moving by themselves!', 'Nobody look. Everybody look!', 'This is my song. I have a song now.'],
  almost: ['So close! My whiskers are furious.', 'One crumb to the left. ONE.', 'Nearly half. Nearly. I hate that word.'],
  crooked: ['That’s not a half. That’s an accident.', 'One for a giant, one for a mouse.', 'I’ve seen straighter bananas.', 'Did you cut that with a spoon?', 'My eye is twitching. The good one.', 'Somewhere, a ruler just fainted.'],
  laugh: ['Ha ha ha! Do it again, I wasn’t ready.', 'Ha ha! Oh, you were serious?', 'Hee hee! The dessert won.'],
  rage: ['NO! Straight! It’s called a LINE!', 'I’m flipping the table! It’s heavy. I’m not flipping the table.', 'I am calling your mother!'],
  idle: ['I’m ageing, chef.', 'Any day now.', 'I’ll just rest my eyes.'], wake: ['I was awake!', 'I saw everything.'],
  good: ['Hm. Continue.', 'That one was nearly food.', 'I almost blinked.', 'Acceptable. Do not let it go to your head.'],
  great: ['Oh. OH.', 'My monocle is steaming.', 'Who taught you that?', 'I felt that in my whiskers.'],
  wow: ['WHAT is happening in my kitchen?!', 'I may need to sit down. I am sitting down.', 'Tell no one I’m enjoying this.'],
  poor: ['Was that a throw or a sneeze?', 'My grandmother cuts better. She is a cushion.', 'I’ve seen crumbs with more ambition.', 'Did the wheel even want to go?'],
  near: ['One bite. You missed ONE bite.', 'It’s looking at me.', 'So close. So embarrassing.'],
  win: ['Fine. Bring the next one.', 'I’ll allow it.', 'Adequate! Do not tell the others.', 'The kitchen may live.'],
  clean: ['A clean plate. I’m… no. I have something in my eye.', 'Not one crumb. Marry me.', 'I have never been this quiet.'],
  lose: ['We are closed. Because of you.', 'I’m still hungry, and now I’m also angry.', 'Out. Leave the cake.'],
  shop: ['Back here. I’ve told them all about you.', 'My favourite kitchen. Don’t ruin it.'], garden: ['Dinner outdoors. A beetle has already tried my soup.', 'The mushrooms asked for you by name.'], royal: ['The Queen lent me this table. Do not scratch it.', 'The Queen is watching. She is also a cat.'], ice: ['My whiskers have frozen. Cook faster.', 'Ice cold. Like my heart.'], moon: ['There’s no air up here. Or flavour, so far.', 'One small bite for a cat.'],
  swat: ['MINE!', 'Again!', 'No, YOU have it!', 'I’m not enjoying this!', 'STOP. Do it again.'],
  feast: ['What is this? WHAT IS THIS?!', 'Don’t stop. DON’T STOP.', 'I am having a feeling!'],
  last: ['Last wheel. No pressure. Actually, pressure.', 'Final throw. My review is already half written.'], boss: ['I have a small request.'], king: ['I… I am… impressed. Don’t make it weird.'], missed: ['THAT one. It was right there.']
};
const TASTES = {
  jelly: ['It wobbles. I wobble. We understand each other.', 'It’s trying to escape my mouth.', 'Lively. Too lively.'], melon: ['Ptoo. Seeds.', 'Refreshing. I hate being refreshed.', 'Ninety percent water. Ten percent me being right.'], cake: ['Cake. My one weakness. Tell no one.', 'Is that… buttercream? Leave us.', 'I would marry this cake.'], brownie: ['It’s stuck to my teeth. Perfect.', 'Dense. Like my last chef.', 'Fudgy. I may purr. I won’t.'], orange: ['SOUR. Do it again.', 'My face has gone inside my face.', 'Who squeezed the sun?'], macaron: ['So small. So expensive. So mine.', 'Crisp, then soft. Like me. Not like me.', 'Tiny. I shall need forty.'], chili: ['HOT. HOT. HOT.', 'I can see through time.']
};
const TOYS = { bump: 'That’s a bumper. Hit it, and it hits back harder.', fast: 'Those pads speed the wheel up. Show-offs.', goo: 'Syrup. It slows the wheel, but everything in it tastes better.', bar: 'Walls. The wheel bounces off them. I walk into them.', mill: 'It spins. Don’t ask why. I found it like that.', warp: 'In one hole and out of the other. Like my last chef.' };
const SQUEAKS = { twins: ['Twins!', 'We match!', 'High five!', 'Same!'], jealous: ['Hey! He got more!', 'I’m the small one?!', 'Not fair!'], bye: ['Byeee!'] };
// Sounds without words, in his own voice: a movement in act.js makes one of its sounds by itself when he isn't talking.
const NOISES = { laugh: ['Hah, hah, hah, hah, hah!', 'Heh, heh, heh, heh, heh.', 'Hee, hee, hee, hee, hee!', 'Mwah, hah, hah, hah!', 'Pff! Hah, hah, hah!'], cry: ['Wah, hah, hah, haaah.', 'Boo, hoo, hoo, hoo.', 'Oh, oh, oh, noooo.'], rage: ['Grrraaah!', 'Argh! Argh! Argh!', 'Nnnnyaaah!'], yawn: ['Aaaah, haaaah.', 'Oh, haaaaah.'], shock: ['Huh!', 'Oh!'], shiver: ['Brrr, brrr, brrr.'], sneeze: ['Ah, ah, choo!'], dance: ['La, la la, la la!', 'Doo doo, doo doo!', 'Hey! Ho! Hey! Ho!', 'Wooo!'], jump: ['Whee!', 'Yahoo!'], spin: ['Whoo-hoo!', 'Wheee!'], dizzy: ['Whoa, whoa, whoooa.'], kiss: ['Mwah!'], tada: ['Ta daah!'], bow: ['Thank you. Thank you.'], shrug: ['Meh.', 'Hmm.'], sulk: ['Hmph!', 'Humph.'], effort: ['Hnngh!', 'Hup!', 'Oof!'], admire: ['Mmm, hmm.', 'Ooh, la la.'], flex: ['Hah! Hah!', 'Grrr.'], belly: ['Mmmmm.'], scratch: ['Ahhh. Ohhh.'], strut: ['Hmm, hm hm hmm.'], facepalm: ['Oh, dear.', 'Ugh.'], peek: ['Boo!'], sniff: ['Hmm?'], wave: ['Hello, hello.'], clap: ['Bravo! Bravo!'], faint: ['Aaaah.'], groom: ['Mm, mm, mm.'] };
if (typeof module !== 'undefined') module.exports = { LINES, TASTES, TOYS, SQUEAKS, NOISES };
