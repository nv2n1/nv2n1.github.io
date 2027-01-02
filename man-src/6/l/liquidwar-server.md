---
title: "liquidwar-server(6)"
name: "liquidwar-server"
section: "6"
letter: "l"
url: "/docs/linux/man/6-liquidwar-server/"
description: "liquidwar – a unique multiplayer wargame"
---

<p>liquidwar – a unique multiplayer wargame</p> <h2>SYNOPSIS</h2>
<pre><code>liquidwar [-vh]</code></pre><h2>DESCRIPTION</h2>
<p>Liquid War is a multiplayer wargame. Its rules are very simple but yet original.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Displays the version number.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays copyright and various information.</dd> 
<dt><b>...</b></dt> 
<dd>There are many other command lines options, which are described further in this document.</dd>
</dl> <h2>WARNING</h2>
<p>As Liquid War is a cross-platform program (it also runs on DOS and Windows), I could reasonably not provide groff UNIX-style documentation to Windows user. Therefore, Liquid War's documentation is available in many formats, including HTML, PostScript and PDF. <br/> I believe these formats are easier to read than this man page. So check out the <b>/usr/share/doc/liquidwar</b> or <b>/usr/local/share/doc/liquidwar</b> directories, for this is where HTML and other documentation files should be. Otherwise, if you are a die-hard man page user, you may continue with this document 8-)</p>
 <h2>Rules</h2> <h3>The Liquid War concept</h3>
<p>Liquid War is a wargame. But it is different from common wargames.</p>
<p>When playing Liquid War, one has to eat one's opponent. There can be from 2 to 6 players. There are no weapons, the only thing you have to do is to move a cursor in a 2-D battlefield. This cursor is followed by your army, which is composed by a great many little fighters. Fighters are represented by small colored squares. All the fighters who have the same color belong to the same team. One very often controls several thousands fighters at the same time. And when fighters from different teams meet, they eat each other, it is as simple as that.</p>
 <h3>How do teams react?</h3>
<p>Teams are composed of little fighters. These fighters all act independently, so it can happen that one single fighters does something different from what all the other do.</p>
<p>The main goal of these fighters is to reach the cursor you control. And to do that, they are in a way quite clever, for they choose the shortest way to reach it. Check it if you want, but it is true, they *really* choose *the* shortest way to reach the cursor. That is the whole point with Liquid War.</p>
<p>But these fighters are not perfect, so when they choose this shortest way, they do as if they were alone on the battlefield. That's to say that if there is a fighter blocking their way, they won't have the idea to choose another way, which is free from fighters but would have been longer otherwise. So fighters can be blocked.</p>
 <h3>Who eats whom?</h3>
<p>When two fighters from different team meet each other, they first try to avoid fighting, and they dodge. But if there is no way for them to move, they get angry and attack the guy which is blocking them. Sometimes, they attack each other and both loose health. But it can happen that a fighter is attacked by another one, which is himself not attacked at all.</p>
<p>Here is an example of this behaviour: A blue fighter and a red fighter both want to move to their right, for that would be the shortest way to reach their cursor if there was nobody on the battlefield. But they are blocked by other fighters. If, for instance, the red fighter is on the right and the blue fighter on the left, it is the red fighter which will be eaten.</p>
<p>When a fighter is attacked, he first looses health, that is to say that he gets darker. When his health reaches 0, his color changes and he becomes a member of the team by which he has been attacked. Therefore the number of fighters on the battlefield always remains the same.</p>
<p>When fighters of a same team get stuck together and block each other, then they regenerate, that is to say that they get brighter.</p>
<p>However, I think the best way for you to understand the way it works is to try the game...</p>
 <h3>Basic strategy</h3>
<p>When I play Liquid War, I always try to surround my opponents, and it usually works.</p>
<p>By the way, the computer has no strategy at all, he is a poor player, and if you get beaten by him, it means you have to improve yourself a lot!</p>
<p>But still, the computer doesn't do one thing which I've seen many beginners doing: he never keeps his cursor motionless right in the middle of his own fighters, for this is the best way to loose.</p>
 <h3>More strategy</h3>
<p>Here are some more tips, kindly submitted by Jan Samohyl.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Try to cut your opponent off walls and surround him completely with your troops; when trying to penetrate his forces inside a tunnel, keep your troops at the wall (and force them ocassionaly to attack off the wall). I think this is a biggest weakness of the computer AI, that it doesn't know this.</dd> 
<dt><b>*</b></dt> 
<dd>When luring your troops to outflank an enemy, always move your cursor through the enemy, not the other way around.</dd> 
<dt><b>*</b></dt> 
<dd>To penetrate very narrow tunnels, stand back for a while and let some enemy troops come from the tunnel to you. Then surround them, destroy, repeat.</dd> 
<dt><b>*</b></dt> 
<dd>I have observed that with more than 2 players (6), the game difficulty depends on the map in the following way: If the playing field is completely empty, without any holes (topologically equivalent to full circle), the game is the easiest, because you can just go through the middle to outflank your opponent. If there is a single large obstacle (ie. playfield is topologically equivalent to ring (the area between two nested circles)), the game is the most difficult, because you have to choose one direction for the attack, and cannot simply defend the other direction. For other maps, it seems to really depend on their similarity to one of these two extreme situations (and army size, of course, because it changes the relative size of obstacles). Also, if you would later add another cursor, this property would probably disappear (maybe then games with n+1 obstacles would be the hardest ones with n cursors).</dd> 
<dt><b>*</b></dt> 
<dd>If you want a particularly challenging computer game (at least for some maps), use several players, max out attack, min out defense, max out base health (opposite would be harder, but game then changes to the large cloud of black troops, so you don't see anything) and give winner an advantage.   </dd>
</dl> <h3>The winner is...</h3>
<p>The clever guy who has got the greatest number of fighters in his team at the end of the game. Or the one who exterminates all the other teams!</p>
 <h2>Authors</h2> <h3>Thom-Thom</h3>
<p>Liquid War rules have been invented by Thomas Colcombet.</p>
<p>He was trying to find algorithms to find the shortest path from one point to another, and found the Liquid War algorithm. Then it came to his mind that a game could be build upon this algorithm, and Liquid War was born. He programmed the first two versions of Liquid War using Borland Pascal for DOS, and gave me some information about the algorithm so that I could re-program it.</p>
 <h3>U-Foot</h3>
<p>I'm the guy who programmed the latest versions of Liquid War. I enhanced the algorithms, and did quite a bunch of work to have the game playable by (almost) anyone, that's to say create a correct GUI.</p>
<p>If you want to join me, here's all the information you'll ever need:</p>
<p>Christian Mauduit</p>
<p>E-mail: ufoot@ufoot.org <br/> Web site: &quot;https://ufoot.org&quot;</p>
<p>GnuPG public key: CA272B47 - &quot;https://ufoot.org/gnupg.pub&quot; <br/> GnuPG fingerprint: 71AD 4CBB 345A 5F15 6D03 AA6D 1050 9F67 CA27 2B47</p>
<p>Snail mail: 32 rue Jean Moulin 95100 Argenteuil FRANCE</p>
 <h3>Other contributors</h3>
<p>As Liquid War is now free software, protected by the GPL, anyone is allowed to view, edit, modify, re-compile the source code, and distribute it, as long as Liquid War is still distributed under the GPL.</p>
<p>Here's a list of the contributors:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Alstar: drew a map, which is now included in the main distribution.</dd> 
<dt><b>*</b></dt> 
<dd>Peter Wang: ported Liquid War to GNU/Linux.</dd> 
<dt><b>*</b></dt> 
<dd>Cort Danger Stratton : helped me setting up network support.</dd> 
<dt><b>*</b></dt> 
<dd>Tim Chadburn : wrote midi files for the game. His contribution has been truely appreciated since it's rather hard to find GNU GPL compliant artwork. He also wrote documentation and helped with midi support in general.</dd> 
<dt><b>*</b></dt> 
<dd>Jan Gretschuskin : contributed 11 maps, and made the German translation. So if you run Liquid War with German menus, you know who you have to thank -&gt; Jan! 8-) Also do not forget to visit http://www.game-factor.de</dd> 
<dt><b>*</b></dt> 
<dd>Mouse : contributed a map.</dd> 
<dt><b>*</b></dt> 
<dd>Rene Stach : drew 3 maps.</dd> 
<dt><b>*</b></dt> 
<dd>Roderick Schertler : implemented HTTP 1.1 support.</dd> 
<dt><b>*</b></dt> 
<dd>Ryan D. Brown : ported Liquid War to Mac OS X.</dd> 
<dt><b>*</b></dt> 
<dd>Eduard Bloch : maintained the Debian package, and helped with German support.</dd> 
<dt><b>*</b></dt> 
<dd>Michael Terry : provided a .desktop file for better integration with Gnome, KDE and other UNIX desktop environments.</dd> 
<dt><b>*</b></dt> 
<dd>Kasper Hviid : contributed many maps, with their own textures, and made the Danish translation. Great work, also available on http://levels.2v1.cz/index.html</dd> 
<dt><b>*</b></dt> 
<dd>David Redick : wrote an external random map generator, available on http://xdavidx.sqrville.org/lwmapgen/index.html</dd> 
<dt><b>*</b></dt> 
<dd>Alexandre Pineau : maintains the Debian package.</dd> 
<dt><b>*</b></dt> 
<dd>Michael Wagner : translated the web site in German.</dd> 
<dt><b>*</b></dt> 
<dd>Peter Williams : fixed the &quot;too many opened socket&quot; server bug.</dd> 
<dt><b>*</b></dt> 
<dd>Jan Samohyl : submitted strategy tips.</dd> 
<dt><b>*</b></dt> 
<dd>Gavin : wrote the Liquid War fanfic.</dd> 
<dt><b>*</b></dt> 
<dd>Dave Vasilevsky : fixed the Mac OS X port.</dd> 
<dt><b>*</b></dt> 
<dd>2 of omega : contributed a map.</dd> 
<dt><b>*</b></dt> 
<dd>666-REFIZUL-666 : created many maps (distributed separately).</dd> 
<dt><b>*</b></dt> 
<dd>Thomas Klausner : fixed Makefile for FreeBSD</dd> 
<dt><b>*</b></dt> 
<dd>Joan Dolc : helped with Mac OS/X port</dd> 
<dt><b>*</b></dt> 
<dd>Jan Szenborn : Polish translation.  </dd>
</dl>
<p>Many other people helped me by submitting bug reports and patches, and I want to thank them for their precious help. Thanks to all the Debian people too, who nicely maintain the Liquid War .deb package.</p>
 <h2>Mailing lists</h2> <h3>liquidwar-user</h3>
<dl> 
<dt><b>Description</b></dt> 

</dl>
<p>This list is for general discussions about Liquid War. Here you can make suggestions, submit bug reports, ask for help, find players, etc... Basically, any question or remark which concerns the game is welcomed on this list.</p>

<dl> 
<dt><b>Practical informations</b></dt> 

</dl>
<p>You can't send messages to the list without subscribing. The only reason for this is that it's one of the only way to block spam efficiently. I first thought it could be OK to allow anyone to post, but liquidwar-user seems to have be harvested by robots, so now I need to restrict posters. However, I insist on the fact that anyone can subscribe, and the subscription to the list is not moderated. So if you are a human being and not a stupid spam robot, you're welcome on the list 8-)</p>
<p>Here's a list of usefull URLs:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>To (un)subscribe: http://mail.nongnu.org/mailman/listinfo/liquidwar-user</dd> 
<dt><b>*</b></dt> 
<dd>To consult archives: http://mail.nongnu.org/pipermail/liquidwar-user/</dd> 
<dt><b>*</b></dt> 
<dd>To post on the list: liquidwar-user@nongnu.org    </dd>
</dl> <h3>Chat and IRC</h3>
<dl> 
<dt><b>Web-based chat-box</b></dt> 

</dl>
<p>I have have set up a web-based chat-box which is accessible here: &quot;https://ufoot.org/liquidwar/v5/metaserver.php&quot;</p>
<p>It's not as good as a good old IRC channel but not everybody can use IRC (because of firewalls and the likes), and I like the idea that people can chat and have the list of available servers in one single web page.</p>

<dl> 
<dt><b>IRC channels</b></dt> 

</dl>
<p>I personnally spend some time on irc.freenode.net so you might use it to find other players - though I'm not really an IRC addict... ...not yet at least!</p>
<p>Here are the channels I recommend:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>#liquidwar : Liquid War dedicated channel, to find players and chat while playing.</dd> 
<dt><b>*</b></dt> 
<dd>#netgame_players : general channel for players who want to play Internet games - Free Software and/or Open Source games of course, we're on freenode.net 8-)    </dd>
</dl> <h2>Fanfic</h2> <h3>What's this?</h3>
<p>Quoting Gavin: &quot;I wrote a liquid war fanfic some time ago [...] I wrote it after a friend claimed that there wasn't any liquid war fanfic because it wasn't possible.&quot;</p>
<p>So here it is, a Liquid War fanfic, enjoy! (and special thanks to Gavin)</p>
 <h3>The Battle of Emberlificoted</h3>
<dl> 
<dt><b>...</b></dt> 

</dl>
<p>The General presided over his massing army in his seat, or rather hovering ring, of power. It dipped slightly as he flew low over his troops marching through the viscous marsh-like terrain. They were like children: obedient, loyal, and they ate a lot.</p>
<p>Glancing at the status panel mounted in front of him he grimaced; the other five armies: Yellow, Green, Orange, Turquoise, and, of course, Red, were also readying armies of a similar size to his own. His violet clones would have to fight hard and eat well to win this day.</p>
<p>Today would not be a battle of luck, the General mused, it would be a battle of tactics, of alliances, and of betrayal. Every clone was identical - that was the general idea behind clones - and the terrain seemed strangely symmetrical; it would not give advantage to any of the six armies amassed today. Glancing at the hologram of the battlefield projected in front of him the General noted that he would have to move quickly, Orange and Yellow were too close for comfort, though fortunately Baron Red's army of eponymous coloured clones was the furthest.</p>
<p>General Violet's fingertips were sweaty even before they touched the four main control keys in front of him. They were labeled 'W', 'A', 'D', and, of course, the full retreat button - very useful for misleading foes and ambushing them as they pursued - 'S'. The keys were arrange in a roughly equilateral triangular pattern; with 'S' forming the base and being adjacent to both 'A' and 'D', 'W' formed the tip of the triangle.</p>
<p>A long breath left his parched lips as at last he made his move.</p>

<dl> 
<dt><b>...</b></dt> 

</dl>
<p>&quot;Dammit!&quot; he screamed moments later. He had misjudged Captain Yellow and Commander Orange; he had expected one at least to attack immediately, one he could have handled. They were working together - foiling his attempt to shoot between them to near the center of the battlefield to gain a better vantage point. Yellow had shot down towards him, cutting off his advance, and now Orange had sealed his escape route. &quot;It's not over yet&quot; muttered the General. He opened a voice channel with Commander Orange:</p>
<p>&quot;Very clever. Flawed, but still clever.&quot;</p>
<p>&quot;Flawed?&quot; came the reply.</p>
<p>&quot;Yes flawed, when the good Captain is finished devouring my army who do you think he will turn to next?&quot;, bluffed the General - his hands worked quickly as he manoeuvred his hovering control ring, all that his troops ever saw of him, carefully towards the weakest section of his attackers. If he could just break out a few units he could soon turn the tide against both Yellow and Orange.</p>
<p>&quot;We have an alliance...&quot; Orange's voice was unsure now.</p>
<p>Time for some sarcasm to through her even more off balance, thought the General,</p>
<p>&quot;I gathered&quot;, he spoke softly, slowly, and with too much meaning. Then closing the channel he turned his attention back to his escape.</p>

<dl> 
<dt><b>...</b></dt> 

</dl>
<p>&quot;Yes!&quot; wooped the ecstatic figure of the General. Fifty or so of his troops had broken free undetected and were even now working their way cautiously towards the camps of the Yellow army, only the front lines were still actively fighting; this opening gambit of Yellow and Orange had turned into a stale siege and Yellow's army had pitched tent.</p>
<p>General Violet steered his hovering guidance ring to the center of the Yellow camp. His troops struck, both those who had got behind the lines and those who were still besieged. Yellow reacted too slowly and suddenly found that her army, was shrinking back from the onslaught. There was nowhere to run to, and bye now her only ally - Commander Orange - had abandoned her to her fate; he was too busy engaging Sir. Turquoise, who had managed to escape from the slaughter that the Baron had caused to the Turquoise ranks and was even now valiantly attacking the flanks of the Orange troops.</p>
<p>A glance at the status panel showed that Yellow's life force was fading quickly: 8%, 3%, 1%, Gone.</p>
<p>The General smiled, he always enjoyed getting the first kill, and by now his armies life force had grown and his clones had replicated. With his, now, formidable fighting force it was no problem to engulf both Sir. Turquoise and Commander Orange's brawling armies and annihilate them. Once again his army grew in size and power. Now if only the Baron didn't notice that..., thought the General.</p>

<dl> 
<dt><b>...</b></dt> 

</dl>
<p>&quot;Too late!&quot; yelped the General, now thrown into panic, as he saw the approaching Baron. His army had also grown in size and power - having fatally injured the Turquoise army within the opening moments of the battle, and having finally managed to catch the elusive fleeing form of, or what remained of, Emperor Green.</p>
<p>Gripping the controls harder the General thought quickly, his army doesn't so completely outnumber me that this is already over, however unless I can cause him to make a mistake that allows me to take the upper hand then I will inevitably lose. Maybe I can...</p>
<p>This thought was terminated and replaced by another as the Baron's angry red troops broke through the undergrowth that had covered their movements and started to surround the General's army. The thought that now throbbed through the panic-stricken mind of General Violet was simply 'Run!'.</p>
<p>Even as he signaled the retreat and made for what seemed to be the only possible means of escape the Baron's blood red control ring appeared at the opening. The General knew it was over, even before the host of red beings appeared at the opening.</p>
<p>There was no escape. His life force was almost depleted and he was surrounded. Then it was that the Baron decided to communicate:</p>
<p>&quot;Too bad. It was a good game&quot;</p>
<p>The General blinked, gaped, and was generally gobsmacked. Just before his life force completely failed and his own weary eyes closed in defeat he snarled,</p>
<p>&quot;What!? This is not a game!&quot; were the General's dying words.</p>

 <h2>Menus and hot keys</h2> <h3>Introduction</h3>
<p>This section describes how the GUI works. Since programming advanced GUIs with Allegro is not so easy - standard C programming definitely lacks flexibility -, and also since it's somewhat hard for me to figure out what is user-friendly and what's not, Liquid War's menus are not always self-explanatory. I'll just try and do something better next time!</p>
 <h3>Menus</h3>
<dl> 
<dt><b>Map menu</b></dt> 

</dl>
<p>The map menu allows you to choose the map you are going to play on. A map is defined by 3 things:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>A frame. The frame can be chosen with the slider which is below the preview. The frames are automatically sorted by alphabetical order.</dd> 
<dt><b>*</b></dt> 
<dd>A texture for walls.</dd> 
<dt><b>*</b></dt> 
<dd>A texture for the zone where fighters are allowed to move.  </dd>
</dl>
<p>In the middle of the screen, there is a preview of the level. In this menu, the values of the parameters can be independently changed by:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Moving a slider.</dd> 
<dt><b>*</b></dt> 
<dd>Clicking on a &quot;+&quot; or a &quot;-&quot; button.</dd> 
<dt><b>*</b></dt> 
<dd>Typing a number.  </dd>
</dl>
<p>On each side of the preview, sliders allow you to choose the two textures. There is also a preview of each texture. Below this preview there are 128 little buttons which allow you to choose single colored textures.</p>
<p>The name of the map and its resolution are displayed in the lower part of the screen.</p>
<p>You'll notice that on some maps the texture selection zones simply disappear. This is because these maps are associated with a texture, so choosing a different texture is often not recommended for it won't look as nice as with the right one. If you still want to override this behaviour you can click on the &quot;on/off&quot; button just right to the &quot;Use default texture&quot; label. This is a toggle button which will allow you to use your own textures even on maps that normally come with their own skin.</p>
<p>You'll also notice that a &quot;Random map&quot; button is available. This button generates a new random map using an external program, &quot;lwmapgen&quot;, developped by David Redick, available on http://www.cs.clemson.edu/~dredick/lwmapgen/</p>
<p>This program supports many command line options, and if you want a very precise control on the generated maps, you'll need to run it separately. Looking at LW's log file you should be able to see the commands LW issues when calling this program, this can give you ideas on how to launch it manually. Alternatively using the &quot;--help&quot; option (for instance &quot;liquidwar-mapgen --help&quot; under UNIX) should describe how to use it.</p>

<dl> 
<dt><b>Teams menu</b></dt> 

</dl>
<p>This menu allows you to choose the teams which are going to play. There are 6 square zones in this menu. Each of them is associated to a team.</p>
<p>Each team can be either:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Disabled (&quot;Off&quot;)</dd> 
<dt><b>*</b></dt> 
<dd>Controlled by a player (&quot;Human&quot;)</dd> 
<dt><b>*</b></dt> 
<dd>Controlled by the computer (&quot;Cpu&quot;)  </dd>
</dl>
<p>The computer plays poorly, so remember that Liquid War is basically a multiplayer game, and that the cpu control is dedicated to beginners only.</p>
<p>You can also choose the color associated to each team by clicking on one of the 12 colored buttons.</p>
<p>Below the 12 colored buttons, there are four buttons which allow you to choose your keys. Click on one of these buttons and then press the key you want to define. Joystick movements and buttons are considered as keys. You can disable the joystick with the button which is at the bottom left of the menu. Mouse input is also possible, and mouse movements are considered as keys too. To define mouse control, click on the button associated to the direction you want to control, and then move the mouse. Then the button should display something like &quot;M-&gt;&quot;. Mouse sensibility can be set with the little slider at the bottom right of the menu.</p>

<dl> 
<dt><b>Graphics menu</b></dt> 

</dl>
<p>Here you can choose the graphic options of the game.</p>
<p>The &quot;Video mode&quot; button allows you to switch between fullscreen and windowed mode. This button is not available under DOS.</p>
<p>The &quot;Brightness&quot; slider allows you to set the brightness of the game.</p>
<p>The &quot;Menu res&quot; slider allows you to set the resolution used by the menus. There are currently 5 possible values, which depend on which platform you're running the game on.</p>
<p>I personnaly think the menus look best with the 640x480 resolution, but some may prefer higher resolutions. Lower resolutions should only be used if you have problems using SVGA video modes.</p>
<p>The &quot;Game res&quot; slider allows you to set the resolution used during the game. The allowed values are the same than those for the menus. I recommend that you don't use resolution higher than 640x480, unless you have a Pentium VIII running a 10GHz.</p>
<p>Page flipping can be toggled. It is up to you to decide wether you keep this option or not. The main disavantage of turning page flipping off is that the info bar and the battlefield can look rahter ugly if they overlap. But if you turn page flipping on you will not easily reach the 166 frames per second I sometimes get on small levels with my K6-225. I personnaly always turn page flipping off.</p>
<p>The viewport size defines how much of your screen will be used by the battlefield.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>If you set the slider on its left position, the batllefield will not be stectched at all. Or if is strechted, it will be by a x2 or a x4 factor. So this is the mode wich allows the fastest display.</dd> 
<dt><b>*</b></dt> 
<dd>If you set the slider ont its right position, the game will run in fullscreen mode.</dd> 
<dt><b>*</b></dt> 
<dd>With all the other positions of the slider, the battlefield will keep its general proportions but it will be stretched.  </dd>
</dl>
<p>The &quot;Waves&quot; button allows you to toggle the wave effect. You can also do this while playing, by simply pressing F4.</p>

<dl> 
<dt><b>Sound menu</b></dt> 

</dl>
<p>This section allows you to set the sound volumes. There are 4 sliders, which are:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;Sfx&quot;: sets the volume of all the sfx sounds, thats to say'the sounds you hear when the game starts, when you loose etc...</dd> 
<dt><b>*</b></dt> 
<dd>&quot;Click&quot;: sets the volume of the click, this nasty noise you hear each time your press on a button.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;Game water&quot;: sets the volume of the blop blop blop sounds which are played continuously while you are playing.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;Menu water&quot;: the same thing than &quot;Game water&quot; except that it concerns the sounds played while your are choosing options.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;Music&quot;: general music volume.   </dd> 
<dt><b>Rules menu</b></dt> 

</dl>
<p>This menu is the one where you can change the rules of the game.</p>
<p>The &quot;Time&quot; slider controls the time limit. The game will stop after this time is elapsed. You can pause the game by pressing the &quot;F3&quot; key.</p>
<p>By the way, an info bar can display the time left while you are playing. This info bar can be toggled during the game by pressing the &quot;F1&quot; key, and you can change its location by pressing the &quot;F2&quot; key. It also displays how many fighters there are in each team.</p>
<p>The &quot;Army size&quot; slider controls the amount of fighters there will be on the battlefield. The position of the slider reflects the amount of fighters of all the teams together. If there are 4 teams, then each player will have half as many fighters than if there had only been 2 teams.</p>
<p>The &quot;Cursor x&quot; slider controls the speed of your cursor.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>If it is set on the left, the cursor goes at the same speed than the fighters.</dd> 
<dt><b>*</b></dt> 
<dd>If it is centered, the cursor goes twice faster than the fighters.</dd> 
<dt><b>*</b></dt> 
<dd>If it is set on the right, the speed of the cursor is multiplicated by 3.  </dd>
</dl>
<p>Below is a &quot;Min 160x100&quot; box with a slider on its right. This means that maps will automatically be magnified so that they have a size of at least 160x100. Indeed, some of the maps that come with Liquid War were designed in 1995 when 486 Intel computers were common. Therefore the maps were smalls. Today, these maps are not really fun to play on fast computers, so Thomas Harte suggested this automatic magnifying feature, and that was IMHO a smart idea. You can move the slider to the right to make maps use a higher resolution - ie magnify them.</p>
<p>The &quot;Defaults&quot; button of the &quot;Rules&quot; menu will reset rules to their defaults. This way you can tweak rules and then come back to the default rules whenever you want. Note that there's also a &quot;Defaults&quot; button in the main &quot;Options&quot; menu, but it will reset *all* options, including player names... The advantage of the &quot;Defaults&quot; button in the &quot;Rules&quot; menu is that it will only reset rules parameters, and keep the rest of your configuration options untouched.</p>

<dl> 
<dt><b>Speeds menu</b></dt> 

</dl>
<p>The &quot;frames/s&quot; slider allows you to limit the number of frames per second. If this slider is set on the left, there won't be any limit, so Liquid War will repaint your screen each time the fighters move. But this can be a weird behaviour if your machine is really fast, for no one cares about 100 fps per second, one can not even see them... So this paramters limits the refreshment rate, so that there can be several logical moves of the fichters for only one screen refreshing. If it is set on its right, the display is limite to 10 fps, so you'll have to find your setting. I personnally set it right in the middle, and get 40 fps. If you press &quot;F5&quot;, you'll get the number of frames per second, and if you press &quot;F6&quot;, you'll get the number of logical moves per second. You can also press &quot;F7&quot; or &quot;F8&quot;, and you will get the percentage of time your computer spends on calculating or displaying the level.</p>
<p>The &quot;rounds/s&quot; slider allows you to limit the number of rounds per second. If this slider is set on the left, there won't be any limit, so Liquid War will run as fast as possible. This setting will be of no use if you use Liquid War on a slow computer or if you play with hudge maps, but sometimes, with a high-end Pentium class computer, it's simply impossible to play on small maps because things simply go too fast. So this parameter is here to help you and avoid the &quot;10000 moves per sec&quot; problem.</p>

<dl> 
<dt><b>Waves menu</b></dt> 

</dl>
<p>This is where the wave parameters are set. The waves are just a graphic effect, which is not really usefull. I don't often use waves, but I still think they can sometimes look nice. Change these parameters if you really mean to do it, but if you don't understand what they mean, it is really OK...</p>
<p>There are 4 different types of waves, each of them being defined by:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>An &quot;Ampli&quot; parameter, to define how big the waves have to be.</dd> 
<dt><b>*</b></dt> 
<dd>A &quot;Number&quot; parameter, to define how many waves should be displayed at the same time.</dd> 
<dt><b>*</b></dt> 
<dd>A &quot;Speed&quot; parameter, to define how fast the waves should move.  </dd>
</dl>
<p>If you want to undestand what the &quot;WX&quot;, &quot;HY&quot;, &quot;WY&quot;, and &quot;HX&quot; codes mean, try to pay with only one type of wave, the &quot;Ampli&quot; parameter of the 3 other types of wave being set to 0 (that is to say the slider is on its left position), and sea how it looks like.</p>
<p>The wave effects can be toggled during the game by pressing the &quot;F4&quot; key.</p>

<dl> 
<dt><b>Advanced menu</b></dt> 

</dl>
<p>This menu allows the user to change the behaviour of the fighters.</p>
<p>The &quot;Attack&quot; slider sets the agressivity of the fighters. If it is set on the right, fighters eat each other very fast. If it is set on the left, it takes ages to fighters to change teams.</p>
<p>The &quot;Defense&quot; slider sets the capacity that the fighters have to regenerate themselves. The more it is on the right, the faster fighters regenerate.</p>
<p>The &quot;New health&quot; slider sets the health of the fighters which have just changed teams. The more it is on the left, the weaker these fighters will be.</p>
<p>The &quot;Winner help&quot; slider controls a parameter which causes fighters to attack with various strength depending on how many fighters belong to their team. Not very clear... Let's just say that:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>If this slider is set on the right, the more fighters you have in your team, the more aggressive they will become.</dd> 
<dt><b>*</b></dt> 
<dd>If it is centered, all the fighters of every team will always attack with the same strength.</dd> 
<dt><b>*</b></dt> 
<dd>If it is set on the left, the less fighters you have, the stronger they will be. In this mode, games usually never end.  </dd>
</dl>
<p>The &quot;Cpu strength&quot; parameter never makes the computer more intelligent than a monkey. But if you set it on the right, it advantages the machine outrageously and fighters controlled by the cpu will be really strong. So to get rid of them you'll definitely need to be clever. Again and again, don't forget that Liquid War was conceived as a multiplayer game and that playing against the computer is not really an interesting thing to do.</p>
<p>The &quot;CPU vs human&quot; parameter allows you to control how aggressive CPUs are towards humans.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>If set to &quot;Always&quot;, CPUs will always attack humans and will never try to attack another CPU, unless there are no humans left. This used to be the default behavior in previous Liquid War versions, but some players remarked that it was rather unfair, so now this is an option.</dd> 
<dt><b>*</b></dt> 
<dd>If set to &quot;Random&quot;, CPUs won't care wether their opponents are CPUs or humans, they'll attack anybody. This is the default behavior.</dd> 
<dt><b>*</b></dt> 
<dd>It set to &quot;Never&quot;, CPUs will attack each other before bothering human players.  </dd>
</dl>
<p>The &quot;Allow net bots&quot; button can be used to allow bots to connect on network games. Indeed, bots are by default disabled in network games, since in this case LW assumes that bots are useless (there are already several human players). However, turning this option on will allow you to connect bots within the game. It's important to note that this is a per client option, this means that you can't use it to forbid access to bots to a given network game. This option was simply created to avoid confusion when connecting on network games, while still allowing bots to connects if you really want them to.</p>
<p>The &quot;Algorithm&quot; parameter allows you to force the algorithm to standard C mode. There's no real good reason you would like to do this, since the C algorithm is slower than the ASM one. Moreover, the ASM algorithm is automatically disabled if you play against a computer which does not have ASM enabled. Think of this as a testing/debugging option.</p>

 <h3>Hot keys</h3>
<p>Here's a list of keys you might use while playing:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>F1: toggles the &quot;info&quot; zone where the game time and the state of each team is displayed.</dd> 
<dt><b>*</b></dt> 
<dd>F2: moves the &quot;info&quot; the zone arround, possible positions being top, right, bottom and left.</dd> 
<dt><b>*</b></dt> 
<dd>F3: pauses the game. This function is disabled during network games.</dd> 
<dt><b>*</b></dt> 
<dd>F4: toggles the &quot;wave effect&quot;. Without this &quot;wave effect&quot;, which is turned on ny default,the game will run faster.</dd> 
<dt><b>*</b></dt> 
<dd>F5: displays the number of frames per second (*).</dd> 
<dt><b>*</b></dt> 
<dd>F6: displays the number of rounds per second (*).</dd> 
<dt><b>*</b></dt> 
<dd>F7: displays the precentage of CPU spent on the game logic, calculating where fighters must go for instance (*).</dd> 
<dt><b>*</b></dt> 
<dd>F8: displays the precentage of CPU spent on graphics (*).</dd> 
<dt><b>*</b></dt> 
<dd>F9: turns on/off the &quot;capture&quot; mode. In this mode, screenshots of each frame are taken, and written to the hard drive as bitmaps.</dd> 
<dt><b>*</b></dt> 
<dd>F10: quits the game right away without any confirmation prompt, also known as the &quot;my boss is coming here!&quot; function.  </dd>
</dl>
<p>(*) all these figures tend to be clearly false as computer go faster and faster. Basically, the time required for &quot;logic&quot; and &quot;display&quot; operations is getting shorter and shorter, and the tools I use to measure it are not precise enough. Therefore I get approximations which might by plainly wrong.</p>
 <h2>Network game</h2> <h3>Basics</h3>
<p>Since release 5.4.0, Liquid War includes network support, that's to say that people can play over a LAN (Local Area Network). However, due to limitations in Liquid War's legacy code, and also because of the lack of time I have, it might be a little tricky to set up a network game at first. So please read this section carefully.</p>
<p>You should keep in mind that:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>DOS only releases of Liquid War do not include network support, only Windows and GNU/Linux versions will allow you to set up a network game.</dd> 
<dt><b>*</b></dt> 
<dd>The game should run fine on any LAN, but there's no garantee the game will be playable on the Internet. Indeed if your &quot;ping delay&quot; is not good enough, the game will be awfully slow. Bandwidth is not an issue, since Liquid War rarely needs more than 2 Kb/sec.</dd> 
<dt><b>*</b></dt> 
<dd>You'll need to know what an IP address is.</dd> 
<dt><b>*</b></dt> 
<dd>You don't need to set up a network game to run a multiplayer game. Liquid War was originally a multiplayer game without network support. Network support is here only for people who don't feel comfortable when playing at 6 on the same keyboard 8-)   </dd>
</dl> <h3>Getting started</h3>
<dl> 
<dt><b>What do you need?</b></dt> 

</dl>
<p>You'll basically need 2 computers connected on the same LAN. We'll call them computer A and B. You might be able to play over the Internet too, but the game can be harder to set up and - which is worse - very slow.</p>
<p>You'll also need to know the IP address of computer A. Type &quot;ipconfig&quot; under Windows or &quot;ifconfig&quot; as root under GNU/Linux to get this information if you don't have it.</p>

<dl> 
<dt><b>Starting the server</b></dt> 

</dl>
<p>Liquid War uses a very traditionnal client/server approach. Basically, the server gets informations from all the clients and then dispatches the collected information to everybody.</p>
<p>So you'll need to start a server on computer A by running &quot;liquidwar-server&quot; on GNU/Linux or &quot;lwwinsrv.exe&quot; on windows. This is a console application, ie it does not set up any graphic mode.</p>
<p>Here's a small example of a server start on GNU/Linux:</p>
<p>$ liquidwar-server <br/> How many teams will connect to this server?</p>
<p>At this point you must enter a number between 2 and 6, and then press &quot;ENTER&quot;. In this example we will answer 2. The server really needs to know how many teams will be in the game: when enough teams are connected, the game starts. It can also be a good idea to answer 6 systematically and then force game start by clicking the &quot;Start now&quot; button within the client. It's possible to skip this question by typing &quot;liquidwar-server -2&quot; instead of a plain &quot;liquidwar-server&quot;.</p>
<p>Use &quot;-2&quot; to get rid of this question. <br/> Register on &quot;www.ufoot.org/metaserver/&quot; (y/n)?</p>
<p>Now if we answer &quot;y&quot;, then the server will automatically contact the &quot;meta-server&quot; and it will be listed on &quot;https://ufoot.org/liquidwar/v5/metaserver.php&quot;</p>
<p>This can be convenient for people who want to find other gamers to play with on the Net. For now, let's answer &quot;n&quot;, we'll test this meta-server stuff later 8-)</p>
<p>Use &quot;-private&quot; to get rid of this question. <br/> 2002-06-03 16:43:00: Listening on port 8035... <br/> 2002-06-03 16:43:00: Waiting for 2 teams...</p>
<p>Now the server is ready to accept clients. By default it listens to clients on port 8035. You could change this behavior setting by calling &quot;liquidwar-server -port 8061&quot; for instance, but let's use the default port to make things easier.</p>

<dl> 
<dt><b>Starting the clients</b></dt> 

</dl>
<p>Start the client on computer A normally by typing &quot;liquidwar&quot; on GNU/Linux or double-click &quot;lwwin.exe&quot; on Windows.</p>
<p>Go to the &quot;Teams&quot; menu and select 2 teams, a red human and a blue CPU for instance. If you don't know how to do this, then try and play Liquid War on a single computer first. It's important to notice that by default the &quot;blue CPU&quot; won't connect on the network game. It's possible to allow bots to connect on network games, but they are disabled by default.</p>
<p>Now come back to the main menu, and a &quot;Net Game&quot; button should be available. Click it. Now you should be able to:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Start the game.</dd> 
<dt><b>*</b></dt> 
<dd>Change the IP address of the server.</dd> 
<dt><b>*</b></dt> 
<dd>Change the communication port.</dd> 
<dt><b>*</b></dt> 
<dd>Set a password.</dd> 
<dt><b>*</b></dt> 
<dd>Search for internet games automatically.  </dd>
</dl>
<p>Since the server is also running on the same machine (A), you can leave the default IP address as is (127.0.0.1).</p>
<p>Now you are ready to start the second client on computer B. Like with computer A, you'll have to:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Select 2 teams, green an yellow this time.</dd> 
<dt><b>*</b></dt> 
<dd>Select &quot;Net Game&quot; in the main menu.  </dd>
</dl>
<p>But this time you'll also need to change the server address, since the client is not running on the same computer than the server.</p>
<p>Now click on &quot;Start game&quot; on computer A. The server should play a &quot;system beep&quot;, which is usefull if you run a server and want to be notified of client connections without watching the console all the time, and it should display messages like this:</p>
<p>2002-06-03 16:44:48: Connection from &quot;127.0.0.1:34677&quot; <br/> 2002-06-03 16:44:48: Team &quot;Napoleon&quot; on client &quot;127.0.0.1:34677&quot; accepted <br/> 2002-06-03 16:44:49: Client &quot;127.0.0.1:34677&quot; accepted <br/> 2002-06-03 16:44:49: Waiting for 1 team...</p>
<p>And on the client you should see a screen which says &quot;Waiting for 1 team(s)&quot; with the list of connected players below (Napoleon). You do not need to click on the &quot;Start now&quot; button.</p>
<p>Now click on &quot;Start game&quot; on computer B. The server should display messages like this:</p>
<p>2002-06-03 16:49:14: Connection from &quot;192.168.1.1:1098&quot; <br/> 2002-06-03 16:49:14: Team &quot;Henri IV&quot; on client &quot;192.168.1.1:1098&quot; accepted <br/> 2002-06-03 16:49:15: Client &quot;192.168.1.1:1098&quot; accepted <br/> 2002-06-03 16:49:15: Client &quot;192.168.1.1:1098&quot; ready <br/> 2002-06-03 16:49:15: Client &quot;127.0.0.1:34677&quot; ready <br/> 2002-06-03 16:49:15: Sending info to &quot;127.0.0.1:34677&quot; <br/> 2002-06-03 16:49:15: Sending info to &quot;192.168.1.1:1098&quot; <br/> 2002-06-03 16:49:16: Game start</p>
<p>And at that point, the game should start 8-)</p>

<dl> 
<dt><b>Restart a new game</b></dt> 

</dl>
<p>Once the game is over, you can start another network game on the clients without touching the server, because the server automatically restarts and waits for players to connect.</p>
<p>To stop the server - if you want to change its settings for instance - just go to the console where it's running and press CTRL-C.</p>

<dl> 
<dt><b>Using Docker</b></dt> 

</dl>
<p>Docker (see http://docs.docker.com/ for details) is a convenient way to launch a server without re-inventing (rather, re-compiling) the wheel.</p>
<p>You might want to run the server this way if, for instance, you need to have it run on a remote box where you do not wish to install a complex Liquid War stack, Allegro and the rest.</p>
<p>Please visit &quot;https://hub.docker.com/r/ufoot/liquidwar-server/&quot; for a list of available images, once it's installed, running the server should amount to something like:</p>
<p>docker pull ufoot/liquidwar-server <br/> docker run -p 8035:8035 ufoot/liquidwar-server</p>
<p>Additionnally, images are provided to run the metaserver, which is responsible for registering and listing all running games. While there's no real reason to run your own since one should permanently be available on ufoot.org, it's quite straightforward to run your own:</p>
<p>docker pull ufoot/liquidwar-metaserver <br/> docker run -p 8053:8053 ufoot/liquidwar-metaserver</p>

 <h3>Using the meta-server</h3>
<dl> 
<dt><b>Basics</b></dt> 

</dl>
<p>The meta-server is a piece of software which is running on my web site, and allows servers to register themselves so that client can get a list of available servers.</p>
<p>It's written in PHP and is _very_ basic but I believe it's enough for what has to be done: maintain a list of running servers.</p>
<p>The source code for the meta-server is included in the source package of Liquid War, so you might run such a server yourself if you want to. However, by default, servers will register themselves on my web site, and will be listed on &quot;https://ufoot.org/liquidwar/v5/metaserver.php&quot;</p>

<dl> 
<dt><b>How to register a server</b></dt> 

</dl>
<p>Launch the server, and when you get the question:</p>
<p>Register on &quot;www.ufoot.org/metaserver/&quot; (y/n)?</p>
<p>answer &quot;y&quot;.</p>
<p>Note that if you're behind a proxy or a firewall, the server might be unable to register itself. Clients might also have problems to connect themselves on your server if there's a machine which does NAT (Network Address Translation) between you and the meta-server.</p>

<dl> 
<dt><b>How to find a server</b></dt> 

</dl>
<p>In the main menu, click on &quot;Net Game&quot; and then &quot;Search for internet games&quot;.</p>
<p>Now you should see a list of available servers. You can click on the items in the list to get more informations about a given server. Once you have chosen a server, click on &quot;Join now&quot;.</p>
<p>Now you get on a &quot;Waiting for teams&quot; screen. You might be interested in using the &quot;Start now&quot; button. Indeed, if you are 4 players connected on a server that accepts up to 6 players, maybe you'll want to start the game right away without waiting for 2 more players. In this case, every player must click &quot;Start now&quot;. A &quot;*&quot; character will replace the &quot;-&quot; in the players list when a player clicks on &quot;Start now&quot;. When all the players are displayed with a &quot;*a, the game starts.</p>
<p>You can also chat with other players by entering text in the area above the &quot;Send message&quot; button, and then click on this button. Keep in mind that this is a very primitive chat and that the best way to chat efficiently is IMHO to play in windowed mode and have an IRC client at hand.</p>
<p>Note that you can also get the list of available servers from &quot;https://ufoot.org/liquidwar/v5/metaserver.php&quot; There you'll also find a little chat-box which will allow you to send exchange messages with other players.</p>

 <h3>Options</h3>
<dl> 
<dt><b>Server options</b></dt> 

</dl>
<p>You can pass options to the server using the command line. The following parameters are accepted:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-n&quot; where &quot;n&quot; is a number between 2 and 6 : with this option you can tell the server how many teams will connect to the game. Beware, there can be several teams on the same computer, so if you want to have a computer with 2 players on it and 2 other computers with a single player, then you need to use the &quot;-4&quot; option.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-lag n&quot; where &quot;n&quot; is an integer : with this option, you can control the lag used at startup. Normally, Liquid War handles this parameter automatically, but you might want to force it to a given value.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-port n&quot; where &quot;n&quot; is an integer : allows you to change the IP port used by the server to listen to the clients. if you omit this parameter, the default port is (8035) is used.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-log file.log&quot; : dumps all informations in &quot;file.log&quot; instead of using the standard output.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-public&quot; : skips the &quot;Register on ...&quot; question, and registers the server automatically on the meta-server, so that clients can find it easily.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-private&quot; : skips the &quot;Register on ...&quot; question, and does not register the server at all.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-comment This_is_a_comment&quot; : associates a comment to the server, which will be displayed by the meta-server. Note that the character &quot;_&quot; will be replaced by spaces. This makes command line parsing easier. I'm lazy 8-)</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-password xxx&quot; : associates a password to the server. With this option, clients will need to give the right password to be able to connect on the server.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-callback cmd&quot; : with this option, the command &quot;cmd&quot; will be launched whenever someone connects on an empty server. For instance, if you want to run a permanent server and want to know when someone connects but do not wish to permanently keep an eye on the server's log, you might use this option and put in &quot;cmd&quot; a command that automatically sends you a mail. You might also use a command that fires a popup window. It's up to you. 2 sample scripts are available in the &quot;misc&quot; directory of the Liquid War source distribution. One is &quot;misc/liquidwar_notify.sh&quot; and works on UNIX platforms, and the other one is &quot;misc/lwpopup.js&quot;, which is automatically used by &quot;misc/lwserver.bat&quot;, and works on Windows.   </dd> 
<dt><b>Common options</b></dt> 

</dl>
<p>These options work on both client and server, even if they are rather &quot;server-oriented&quot;.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-metaserver url&quot; : redefines the URL of the meta-server. Usefull if you want to use your own meta-server.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-netlog&quot; : if you use this option, the server will dump all the network traffic on the standard output. This is usefull for debugging.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nobeep&quot; : Disables the system beeps that the application might fire. These beeps are mostly used on the server to notify clients connections.    </dd>
</dl> <h3>About Liquid War's network implementation</h3>
<dl> 
<dt><b>Basics</b></dt> 

</dl>
<p>Liquid War uses TCP sockets, and a single-threaded server. This implies that:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>The game can sometimes get blocked if you play on Internet.</dd> 
<dt><b>*</b></dt> 
<dd>The server can't talk simultaneously with several clients.  </dd>
</dl>
<p>I needed to use TCP sockets, since LW's algorithm can not cope with any data loss and it's not a reasonnable to try and anticipate what the map would be like if the player did not move etc...</p>
<p>I did not implement any complex multithreaded stuff since I'm lazy and however, clients need to have informations about all the other before something can be done. However, implementing a mutltithreaded server could have advantages over the current solution.</p>

<dl> 
<dt><b>What is this lag stuff anyway?</b></dt> 

</dl>
<p>In Liquid War, all the clients send their key presses to the server, and then the server dispatches this information to everyone. This has to be done for every round.</p>
<p>You can easily imagine that if a player has a poor connection, with a very long &quot;ping delay&quot;, it can take quite a long time to send the information to the server, and then get it back.</p>
<p>So what Liquid War does is that at the beginning of the game, the server sends a couple of &quot;blank&quot; key strokes to the clients. This way, clients receive data from the server before thay have sent any. The number of key strokes sent at the beginning of the game is called the &quot;lag&quot;.</p>
<p>So if it takes 200 msec to send and then receive data from the server (approx the time returned by the &quot;ping&quot; command) then with a lag of 6, you can theorically play at a rate of (1/0.2)*6=30 rounds/sec.</p>
<p>On one hand, setting the lag parameter to a high value will avoid many network errors and allow you to play at a very fast pace, but the big drawback is that there will be quite a long time between the instant you send a key stroke to the server and the moment it comes back to you. On the other hand, setting the lag to a low value will limit drastically he number of rounds per second, but make the game more &quot;responsive&quot;.</p>
<p>However, since release 5.4.1, the &quot;lag&quot; is modified automatically and should adapt itself to the situation. I've not been able to test it in real conditions yet, but it should work 8-)</p>
<p>Still, setting the lag to a sensible default value can save you some trouble. Indeed, by default, Liquid War will choose a value (6), but it can not guess if you are playing on Internet or on a 100 Mbit LAN, and it can take quite a long time before Liquid War automatically finds the right value. To know the right value which should be used with the &quot;-lag&quot; option, simply play a few games and watch the average lag (which is displayed on the server console every minute) at the end of the game.</p>

<dl> 
<dt><b>Performance issues</b></dt> 

</dl>
<p>Liquid War uses a &quot;light&quot; server, and one of the advantages of this solution is that it allows you to run the server on low-end computers. I personnally run a permanent server on a 486 DX2, and it runs like a charm.</p>
<p>The only thing you have to take care of when running a server is bandwidth. Don't worry, you won't need a 10Mbit connection, basically, each clients sends and receives 12 bytes of data at each round. If you add TCP/IP headers and the facts that stuff will probably be bundled in bigger packets, a client must deliver about 15 Kbit/sec (up and down) for a game that runs at 100 frames/sec. A 56K V90 modem is enough for this.</p>
<p>So if you run a server with 2 clients connected, the server will need to deliver 30 Kbit/sec in both ways. A 56K V90 modem _can_ do that, but your provider needs to be a good one 8-)</p>
<p>And if you run a server with 6 clients, you simply won't be able to reach the 100 frames/sec with a 56K V90 modem. It will necessarly drop to something less than 30 frames/sec, and is likely to drop to about 15 frames/sec. OK this is not a big deal, since few Internet games run at more than 30 frames/sec, but well, if the server has troubles receiving/sending data, everyone will wait, and the fun will go away.</p>
<p>As a conclusion: if you have the choice, choose the friend who has the best bandwidth to run the server, without even considering the power of his computer.</p>

 <h3>Troubleshooting</h3>
<dl> 
<dt><b>General information</b></dt> 

</dl>
<p>Network support in 5.4 and 5.5 is still experimental in many ways, so you might get weird behaviors. Basically, if you have a problem, just do the following:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Stop and restart the server when something goes wrong. To stop it, use CTRL-C.</dd> 
<dt><b>*</b></dt> 
<dd>Check out that you have entered the correct IP addresses.</dd> 
<dt><b>*</b></dt> 
<dd>Try and start the client and the server using the &quot;-netlog&quot; option to have an idea about what's happening.   </dd> 
<dt><b>Bugs in 5.4.x corrected in 5.4.2</b></dt> 

</dl>
<p>Liquid War 5.4.0 and 5.4.1 were very hard to play over the Internet. The reason is that the network routines did not do enough error checking, and therefore there were very often errors when sending and/or receiving the map to the server. Hopefully, this bug should not appear anymore in 5.4.2 or any other recent release.</p>

 <h3>About security</h3>
<dl> 
<dt><b>Network games passwords</b></dt> 

</dl>
<p>As you might have noticed, under the box where you can enter the password, a little notice explains that you must choose a &quot;weak&quot; password. Now you'll tell me -&gt; people keep on explaining me that passwords must be something complex like &quot;aS\r!Y9p&quot; and now I'm told to use &quot;hello&quot;, what's up?</p>
<p>OK, keep in mind Liquid War is a game. This password stuff is just a way to be able to play with your friends only and keep on using the meta-server's services. Liquid War does not encrypt data and I can see no good reason to do it for, so the password is stored and sent to the server in clear, as plain text.</p>
<p>The consequence is that if you use a valuable password - for instance the one you use to log in on your computer - the guy who runs the server will see your password in the log file if he wishes to. Therefore, use something weak, something that if someones finds out what it is, you won't really care. So &quot;hello&quot; is a wise choice.</p>

<dl> 
<dt><b>Is Liquid War likely to have security holes?</b></dt> 

</dl>
<p>Yes.</p>
<p>Any program is likely to have security holes, especially when it's networked. However, I have good reasons to think that Liquid War is safe enough for a game. At least I find it safe enough to run a permanent public server on my personnal computer 8-)</p>
<p>FYI, here are some things which I think make Liquid War rather safe to run:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Liquid War does not store anything on your hard drive that would have been received from the network. The maps are kept in RAM. So you won't download any virus playing Liquid War on Internet.</dd> 
<dt><b>*</b></dt> 
<dd>Liquid War does not transmit any sort of code on the network. All the transmitted bytes represent plain data. So you're not likely to execute any arbitrary code - virus, worm - when playing on the Net.</dd> 
<dt><b>*</b></dt> 
<dd>Liquid War receives network packets in static buffers, and if the received data is too big, it is truncated. One consequence is that Liquid War has a bunch of &quot;limits&quot;. You can't send hudge maps over the network, you can't have long nicknames, and so on. But another consequence is that if you try to send garbage in the buffer, it will be truncated. Liquid War will protest with a &quot;network error&quot; message and the connection will be closed, but there will be no easy exploit possible here.</dd> 
<dt><b>*</b></dt> 
<dd>Liquid War does not use the sprintf, strcpy and strcat functions, which are known as being rather unsecure since they can lead to buffer overflows. Instead, it uses the equivalent functions snprintf, strncpy and strncat. On platforms where these functions are supported natively, the game will use the default system functions, otherwise it will use a free implementation by Mark Martinec. FYI, Windows does not support snprintf-like functions natively, that is, it's a piece of crap.</dd> 
<dt><b>*</b></dt> 
<dd>Liquid War is Free Software, so I'm not likely to have put backdoors in it myself, since anyone can look at the source code 8-)  </dd>
</dl>
<p>However, I have not - and I know nobody who has - audited Liquid War for security holes. So there might be some. Therefore you should respect a few things while running Liquid War:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Never run Liquid War as root or administrator. This is obvious but I still mention it. If you want to run a Liquid War daemon on UNIX, run it as user &quot;nobody&quot; or something approaching. If &quot;root&quot; or &quot;administrator&quot; does not make sense on your system (DOS, Win98...) then I assume you're not _really_ concerned about security anyway 8-P</dd> 
<dt><b>*</b></dt> 
<dd>If you run a server 7/7 24/24, use the &quot;-log&quot; option to log everything in a file. This way you'll keep a trace of network activity, and if something goes wrong, you might get a chance to see it.</dd> 
<dt><b>*</b></dt> 
<dd>If you use passwords in network games, *never* choose a valuable password. Use something simple like &quot;hello&quot; or &quot;goodbye&quot;.</dd> 
<dt><b>*</b></dt> 
<dd>Keep in mind that Liquid War is a game, and not a bullet proof professionnal server.  </dd>
</dl>
<p>Last point: you should be aware that version 5.4.5 of Liquid War has been proved to be vulnerable to a local buffer overflow, and one should run at least 5.5.9 to get rid of this problem. FYI by the time the exploit was found on 5.4.5, 5.5.9 was already out 8-) See http://www.securityfocus.com/bid/8629 and http://www.securityfocus.com/bid/9453 for more informations.</p>

<dl> 
<dt><b>Can people cheat when playing on the Net?</b></dt> 

</dl>
<p>No.</p>
<p>Or at least, not really. In fact, you can still find the following types of lamers:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>A guy who lets the CPU play at his place. He'll loose anyway because the CPU is definitely not a great Liquid War Master 8-)</dd> 
<dt><b>*</b></dt> 
<dd>A guy who tweaks the game and gets all his bots fight anyone he wishes. That's mean.</dd> 
<dt><b>*</b></dt> 
<dd>A guy who manages to let you have a 500msec lag while he does not have any lag at all.  </dd>
</dl>
<p>Apart from this, I can hardly see any way to cheat. Why? Because the Liquid War server does not store any information about the game. It's not aware of who wins, who looses, it knows nothing. The only thing it does is to transmit key presses between client computers.</p>
<p>This way, if someone plays with a tweaked release of Liquid War, thinking he will fool you, then he will fool you on his computer only... On your computer, everything will be fine. After some time, your screen and his screen will have nothing in common, and both players are likely to think they have won. Except the lamer will stay a lamer.</p>
<p>This also explains why it's required to play with the very same versions of the game during network games. If you plug a 5.5.2 with a 5.5.1, after a minute the screens will be completely different on each client, since there are subtle differences between the 5.5.1 and the 5.5.2 engine. However, you shouldn't be able to do this, since a network error will stop you before you can start to play.</p>
<p>Additionnally, versions 5.5.5 and higher have a checksum system. Every 100 rounds, each client calculates a checksum with its local map, and sends it to the server. If the checksum is incorrect, the server will log a message like:</p>
<p>Checksum error on client &quot;192.168.1.1:1098&quot;</p>
<p>If you see this, then you're in one of the following situations:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>There's a bug in the game</dd> 
<dt><b>*</b></dt> 
<dd>A lamer tries to cheat  </dd>
</dl>
<p>FYI, all releases from 5.4.0 to 5.5.4 have a bug which causes clients to desynchronize after a while...</p>

 <h2>Command line parameters</h2> <h3>Introduction</h3>
<p>When you launch Liquid War 5, you can use command line options. If you have no problems launching Liquid War, this section should not interest you very much.</p>
<p>You can use several options at the same time. The basic syntax for options looks like this:</p>
<p>lw -option1 -option2 parameter2 -option3 parameter3 -option4 -option5</p>
<p>Note that most of the options are legacy options which where usefull with the initial releases of Liquid War, when you had to run in a Windows DOS box, and when there were still plenty of 486 computers with only 8Mb ram...</p>
 <h3>Version checking</h3>
<p>These are basic options which can be usefull to figure out which release of Liquid War is installed.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-v&quot; : returns the version number of the program.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-h&quot; : displays a short description and copyright information.   </dd>
</dl> <h3>Changing default paths</h3>
<p>Very usefull options, especially if you can not install Liquid War in default directories or want to put the game in a special place.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-cfg myconfigfile.cfg&quot; : causes Liquid War to use the specified config file.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-dat mydatafilefile.dat&quot; : causes Liquid War to use the specified datafile. This might be a very interesting option if you run Liquid War on a GNU/Linux box where you do not have root access and therefore can not put the datafile in /usr.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-map mycustommapdir&quot; : causes Liquid War to use the specified directory as the user map directory. The user map directory is where you can put plain bitmaps to be used as maps.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-tex mycustomtexturedir&quot; : causes Liquid War to use the specified directory as the user texture directory. The user texture directory is where you can put plain bitmaps to be used as textures.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-mid mycustommusicdir&quot; : causes Liquid War to use the specified directory as the user music directory. Any midi file placed in this directory will be added to the list of available musics.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-server myliquidwarserverfile&quot; : causes Liquid War to use the specified file as the server executable. This option has no effect for now since the server is not launched by the client.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-mapgen mylwmapgenfile&quot; : causes Liquid War to use the specified file as the &quot;lwmapgen&quot; executable. &quot;lwmapgen&quot; is an utility by David Redick which generates random maps automatically for Liquid War. You might wish to change this option if random map generation does not work for some reason, or if you want to use your own map generator.   </dd>
</dl> <h3>Troubleshooting switches</h3>
<p>These options give you control on how Liquid War treats initialisation errors, how much memory it should reserve, what kind of video mode sit should not choose etc...</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-vga&quot; : This option forces Liquid War to use your video card as if it was only a basic VGA card. This option is required if you play Liquid War from Windows NT.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-no400300&quot; : This option disables the VGA 400x300 video mode. I created this options for I know that some video cards/monitors don't support the 400x300 mode.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-silent&quot; : With this option, Liquid War will not play any sound. It will not search for any sound card. This can be interesting if you don't have any sound card or if Liquid War doesn't handle your card correctly.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nowater&quot; : Causes Liquid War not to load any water sound. Use this if Liquid War runs short of memory, and you should gain about 850kb.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nosfx&quot; : Causes Liquid War not to load any sound fx. Use this if Liquid War runs short of memory, and you should gain about 150kb.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nomusic&quot; : Causes Liquid War not to load any midi music.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-mem n&quot; : The parameter &quot;n&quot; sets the amount of memory (in Mb) Liquid War will allocate to do all its calculus. If this number is too small, you won't be able to play on all the levels. If it is too high, Liquid War may not start at all or crash while you are playing. The default value is 8. If you play Liquid War from Windows and Liquid War refuses to run because this parameter is too high, then try and give more dpmi memory to Liquid War.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nojoy&quot; : This option disables joystick support.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-noback&quot; : Causes Liquid War not to load the background image. Use this if Liquid War runs short of memory, and you should gain about 300kb.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-notex&quot; : Causes Liquid War not to load any texture. Use this if Liquid War runs short of memory, and you should gain about 750kb.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-auto&quot; : If you set this option, Liquid War won't generate any error while allocating memory or loading data.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-safe&quot; : With this option, you will play with a very reduced version of Liquid War. It looks rather ugly but should work in a DOS box with only 4Mb of DPMI memory. Use this if you experience serious memory or device problems. If Liquid War doesn't start with this option turned on, I really don't think I can do anything for you...</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nice&quot; : With this option, Liquid War will use a mode which is between the default mode and the &quot;safe&quot; mode.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-check&quot; : With this option, Liquid War will stop as soon as it detects something strange while initializing.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-stop&quot; : If you set this option, Liquid War will prompt you for a key when the init process is completed.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-c&quot; : This is a weird option, if you turn it on, the game will only use fonctions which are programmed in C langage. The default behaviour is to use some functions I rewrote in assembly langage, so that the game is a little faster.   </dd>
</dl> <h3>Debug options</h3>
<p>These options are usefull if you want to debug the game and trace what's happening.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-netlog&quot; : Dumps all the network traffic on the standard output. This can help finding problems when trying to connect to the server in a network game.   </dd>
</dl> <h3>Server options</h3>
<p>The server command line options are described in the section which deals which network games in general. IMHO you need to understand how network works in LW before trying to tweak the server 8-)</p>
 <h3>Other options</h3>
<p>Everything else 8-)</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;-capture&quot; : Activates the capture mode. In this mode, the game will dump a .bmp file on the disk several times per second, which is usefull if you want to create an mpeg movie of your game session afterwards. You can also activate this mode interactively by pressing F9 within the game.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-metaserver url&quot; : redefines the URL of the meta-server. Usefull if you want to use your own meta-server.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-nobeep&quot; : Disables the system beeps that the application might fire. These beeps are mostly used on the server to notify clients connections.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;-tombola&quot; : Activates a special mode where scores are not displayed normally. Instead, the game displays 3 random numbers between 1 - 500.   </dd>
</dl> <h3>lwmapgen options</h3>
<p>The external lwmapgen program by David Redick accepts a number of command line options. You can type:</p>
<p>liquidwar-mapgen --help</p>
<p>to get a list of all available options under UNIX. Under Windows the command would be:</p>
<p>lwwinmap --help</p>
<p>Note that lwmapgen is called automatically by Liquid War when you click on the &quot;Random map&quot; button.</p>
<p>The idea behind lwmapgen is that you choose a function which sets the type of map generated, and then pass various arguments to this function. If you do not explicitly choose a function, one will be picked up for you randomly, and all other parameters will use default values.</p>
<p>The most usefull and common options are:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>&quot;--help&quot; : displays help.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;--out filename&quot; : save bitmap to filename.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;--size n&quot; : bitmap size (an integer between 0 and 5).</dd> 
<dt><b>*</b></dt> 
<dd>&quot;--list&quot; : list all available functions.</dd> 
<dt><b>*</b></dt> 
<dd>&quot;--function function_name&quot; : which function to use.  </dd>
</dl>
<p>Here's a typical use of lwmapgen:</p>
<p>liquidwar-mapgen --size 3 --function hole --out test.bmp</p>
 <h2>Platform specific issues</h2> <h3>General remarks</h3>
<p>Liquid War is now a cross-platform game, thanks to Allegro. So now you can play under different OS.</p>
<p>The same source tree will compile on all supported platforms, but with slight differences when running. C preprocessor #defines are used to code some platform specific stuff, and in some cases there are different files for the DOS, Windows and UNIX versions.</p>
<p>As I said, I try to use the same code for all platforms. This is in the long term the best choice. Otherwise there would different branches of the source tree, and I don't think this is a very good solution.</p>
<p>Therefore some optimizations that were performed in the old DOS-only version have been totally removed, for they were 100% platform dependent (ie mode-X asm coding). So the new versions are all a little slower than the old 5.1 stuff, but the performance loss is only about 20%, which is not significant with today's PCs. And anyways the performance loss is most of the time limited to the goog old VGA 320x200x8 mode-X, which starts being kind of obsolete.</p>
 <h3>DOS</h3>
<p>This is the original version. It's the fastest one as far as I know, the safest one and it will always be I think, since Allegro was first designed for DOS, and DOS allows a full unconditionnal access to all the hardware ressources LW requires. LW doesn't use any hardware acceleration and it's not been designed to do so. Unfortunately there's no network support for the DOS version of Liquid War.</p>
 <h3>Windows</h3>
<p>When running under a Windows box, the DOS release used to be safer than the native Windows port. Now that DOS support is getting really poor with recent versions of Windows, the native Windows release of Liquid War starts begin the good choice for Windows users. And Allegro for Windows is getting quite stable in the 4.x series.</p>
<p>The other reason to choose this release rather than the DOS release is that it has network support.</p>
<p>If you have problems running Liquid War under Windows, please check out the &quot;data\lwwin.log&quot; file which should be written each time you run the game. It contains the information which is displayed on the console under other platforms, and might give you a clue about what's going wrong.</p>
 <h3>GNU/Linux</h3>
<p>This port is the most recent one, and also the one I prefer. Paths have been changed to an UNIXish style, ie the data is stored in:</p>
<p>/usr/local/share/games/liquidwar</p>
<p>the executable in:</p>
<p>/usr/local/games</p>
<p>and the configuration file is</p>
<p>~/.liquidwarrc</p>
<p>Since not all GNU/Linux distributions have /usr/local/games in their path, I also put a symbolic link to the binaries in /usr/local/bin. I believe Liquid War is quite FHS compliant, so if its default directories do not match your configuration, blame your distro for not following the standards 8-) AFAIK the only touchy directory is /usr/local/share/pixmaps which I've seen on many distribution but does not seem to be referenced in the FHS.</p>
<p>With the latest releases of Allegro, Liquid War is becoming pretty stable under GNU/Linux. You should also know that the GNU/Linux port is usually the most up to date, since I very very seldom boot Windows at home and do most of the coding under GNU/Linux.</p>
 <h3>FreeBSD</h3>
<p>This is the latest port, so I expect it to be a little touchy to install and/or run for some time.</p>
<p>Note that to compile the game you'll need to install GNU tools like gmake and gcc. Liquid War won't compile with the genuine make and cc commands.</p>
<p>One thing you might ask is: &quot;why do you provide the binary as a plain .tgz file, it would be much nicer if a standard FreeBSD port was provided instead!&quot;. The answer is that the statically linked binary should work flawlessly and does not raise any dependency problem. Also I don't know how to make a BSD port and I'm not really interested in doing it. If it's easy to do, then someone can simply do it and send it back to me. If it's hard to do, then I do not really have the time nor motivation to do it. What I did is make the code and install scripts FreeBSD friendly so that it would be possible to compile the game under FreeBSD. Packaging is another story.</p>
 <h3>Mac OS X</h3>
<p>There's currently a beta version of a Mac OS X port for Liquid War. Ryan D. Brown nicely managed to compile and run the game under Mac OS X, and the latest news was that it does basically work. Still, this port did not go through intensive testing, so there might still be some bugs, expecially concerning networking.</p>
<p>There were some byte endianess problems in previous ( &lt;=5.5.8 ) releases of LW, but I tried to fix them and they should be gone now.</p>
<p>As of today, we're trying to find out a convenient way to package and release the Mac OS X version of LW. You can contact us on the mailing list if you're interested in this port.</p>
 <h3>GP2X</h3>
<p>Liquid War has been ported to the GP2X handheld gaming platform, thanks to the fact George Foot ported Allegro to this platform. More informations on http://www.glost.eclipse.co.uk/gfoot/gp2x/allegro.html</p>
<p>Assuming the environment variables GP2X_USER_PREFIX (where you want Allegro to be installed) and OPEN2X_SYSTEM_PREFIX (where your open2x cross-compiler is) are defined, the following might be used to compile Allegro:</p>
<p>LDFLAGS=-static ./configure --prefix=$GP2X_USER_PREFIX --build=x86_64-pc-linux-gnu --host=arm-open2x-linux --enable-lgp2x=$OPEN2X_SYSTEM_PREFIX --without-x --enable-static --disable-shared --disable-modules --enable-dbglib</p>
<p>Then Liquid War itself can be compiled using:</p>

 <h2>User levels</h2> <h3>A piece of advice</h3>
<p>You can use your own levels whith Liquid War 5. The only thing you have to do is to put your own 256-colors vbitmap files in a special directory, and the program will use them. Currently, BMP, LBM, PCX, and TGA files are supported. It is a good thing to use 256 colors bitmaps, for they waste less disk space than truecolor bitmaps, and Liquid War 5 converts all bitmaps to 32 colors bitmaps. Additionnally, truecolor bitmaps might cause the DOS version to crash randomly... 2-color bitmaps will also cause the program to crash. I warned you!</p>
<p>The best thing you can do to create your user levels is to have a look at the few user files I put in the .zip file and try at first to do something that looks about the same!</p>
 <h3>Maps</h3>
<p>Liquid War 5 does many checks on user levels and is much safer than Liquid War 3. Still, try and help the program not to crash, if possible.</p>
<p>Liquid War considers that dark colors are walls and bright colors are associated to the playable area. So you can draw your walls in black, dark blue, etc... And the rest of the map can be of any bright color such as white or yellow.</p>
<p>You can draw a small map on a big bitmap, as long as you use a bright background color. Liquid War will autodetect the range of your map and add the border line if necessary.</p>
<p>Liquid War re-orders all the maps, so that the smallest ones are on the left and the most complicated ones on the right when you choose them with the slider in the &quot;map&quot; menu. So if you can't find the map you just draw, don't worry, it is probably just mixed with the levels from the .dat file.</p>
<p>The default path for maps is &quot;custom\map\&quot; on windows, and &quot;/usr/local/share/games/liquidwar/map&quot; on GNU/Linux.</p>
 <h3>Textures</h3>
<p>All you have to do is put a bitmap in the default directory which is &quot;custom\texture\&quot; on windows, and &quot;/usr/local/share/games/liquidwar/texture&quot; on GNU/Linux.</p>
 <h3>Textures</h3>
<p>As of Liquid War 5.6.x, it's possible to associate a map with a texture. All you need is to call the maps with the same name (case is important, lowercase recommendend...). Look at the &quot;meditate&quot; custom map which is shipped with Liquid War for instance.</p>
<p>This also works with internal builtin maps (those stored in the datafile) so for instance if you name a custom texture &quot;world1.bmp&quot; it will automatically be associated to the builtin map world1 (to figure out internal names you have to unpack the source distribution and look in the ./data directory). This also works the other way, if you name a map &quot;wood2.bmp&quot; it will be automatically associated with the builtin texture wood2.</p>
<p>Associating a texture with a map requires more work than designing a simple map, but the results is usually much nicer. See the &quot;Kasper - ...&quot; series of maps for instance.</p>
 <h3>Send your levels</h3>
<p>Maybe you will find that the original levels are ugly and unplayable. Well, if you have made user levels and think they are great, just send them to the Liquid War user mailing list. Please use only 256 colors bitmap and zip them before sending them, or else they might be blocked by my provider...</p>
<p>As of today, dozens of user maps have already been included in Liquid War, this is very nice for it happens that every map designer has his own personnal tastes, so the maps all look different.</p>
<p>Still, to be included in Liquid War's mainstream distribution, your maps will need to be placed under the terms of the GNU General Public License, or at least a compatible license. You should have received a copy of this license with Liquid War anyway. Read it 8-)</p>
<p>Of course, you can use *any* map when playing. You can even play with a bitmap you got from a proprietary source - such a proprietary game you bought for instance - but the point is that I can't - and you can't either - distribute such a map along with Liquid War.</p>
<p>However, this is enough legal boring stuff! What you should keep in mind is that I'm always happy when I receive maps from players, and it's a pleasure for me to include them in the mainstream distribution.</p>
 <h2>Core algorithm</h2> <h3>Introduction</h3>
<dl> 
<dt><b>General remarks</b></dt> 

</dl>
<p>If you have played Liquid War, you must have noticed that your army always takes the shortest way to reach the cursor. So the fundamental stuff in Liquid War is path-finding. Once you've done that the game is quite easy to code. Not harder than any other 2D game. Still the path finding algorithm is an interesting one, for it's not a common method that we used.</p>
<p>Basically, at each round (by round I mean a game logical update, this occurs 10 or 100 times/sec depending on the level and/or your machine), the distance from all the points of the level to your cursor is calculated. Now the point is to calculate this fast, real fast. In fact, a &quot;gradient&quot; is calculated for all the points of the level, and the value of this gradient is the distance required for a little pixel/fighter to reach your cursor, assuming that he takes the shortest way. Liquid War does this with a 10% error tolerance, and it's enough for keeping the game interesting.</p>
<p>Once you have this gradient calculated, it's not hard to move your fighters. Basically, you just have to move them toward the adjacent point that has the lowest gradient value, ie is the closest to your cursor.</p>

<dl> 
<dt><b>History</b></dt> 

</dl>
<p>The Liquid War algorithm has been invented by my friend Thomas Colcombet In fact the Liquid War algorithm has been invented before the game itself. The game came as a consequence of the algorithm, he just thought &quot;mmm, cool, we could make a game with that!&quot;.</p>
<p>Later, I enhanced the algorithm, as I coded it. The consequences were a performance increase, especially on simple but big levels. I mean levels with wide areas for teams to move. Still the basis of the algorithm remained the same.</p>

<dl> 
<dt><b>Pros</b></dt> 

</dl>
<p>The Liquid War algorithm for path-finding is very efficient:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>When you have to move lots of different points toward one single point. Good thing that's the rule of Liquid War!</dd> 
<dt><b>*</b></dt> 
<dd>When you have no clue about how your map will look like, ie if the walls are randomly placed. The complexity of the level doesn't influence much the speed of the algorithm. The size does, but the complexity, ie the number of walls, is not so important.   </dd> 
<dt><b>Cons</b></dt> 

</dl>
<p>The Liquid War algorithm is very poor compared to other algorithms when:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>You have several target destinations, that's to say Liquid War would be really slow if there were 100 teams with 10 players only.</dd> 
<dt><b>*</b></dt> 
<dd>You want to move one single point only.</dd> 
<dt><b>*</b></dt> 
<dd>&gt; You want the exact (100% sure) path. In fact, this algorithm finds solutions which approach the best one but you can never figure out if the solution you found is the best, and the algorithm never ends. In the long term, the algo will always find the best solution or something really close but I don't know any easy way to figure out when you have reached this state.    </dd>
</dl> <h3>Mesh</h3>
<dl> 
<dt><b>Introduction</b></dt> 

</dl>
<p>The first Liquid War algorithm used to calculate the gradient (the distance from a point to your cursor) for every single point of the map.</p>
<p>With Liquid War 5, I used a mesh system. This mesh system is a structure of squares connected together. Squares may be 1,2,4,8 or 16 units large or any nice value like that, and the gradient is only calculated once for each square. Squares have connections between them, and each connection is associated to a direction.</p>
<p>There are 12 directions:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>North-North-West (NNW)</dd> 
<dt><b>*</b></dt> 
<dd>North-West (NW)</dd> 
<dt><b>*</b></dt> 
<dd>West-North-West (WNW)</dd> 
<dt><b>*</b></dt> 
<dd>West-South-West (WSW)</dd> 
<dt><b>*</b></dt> 
<dd>South-West (SW)</dd> 
<dt><b>*</b></dt> 
<dd>South-South-West (SSW)</dd> 
<dt><b>*</b></dt> 
<dd>South-South-East (SSE)</dd> 
<dt><b>*</b></dt> 
<dd>South-East (SE)</dd> 
<dt><b>*</b></dt> 
<dd>East-South-East (ESE)</dd> 
<dt><b>*</b></dt> 
<dd>East-North-East (ENE)</dd> 
<dt><b>*</b></dt> 
<dd>North-East (NE)</dd> 
<dt><b>*</b></dt> 
<dd>North-North-East (NNE)   </dd> 
<dt><b>Example</b></dt> 

</dl>
<p>Well, let me give you an example, supposing that you level structure is:</p>
<p>********** <br/> * * <br/> * * <br/> * ** <br/> * * <br/> **********</p>
<p>The * represent walls, that's to say squares where fighters can not go.</p>
<p>Then the mesh structure would be:</p>
<p>********** <br/> *11112233* <br/> *11112233* <br/> *1111445** <br/> *i1114467* <br/> **********</p>
<p>In this mesh, there are 7 zones:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>zone 1 has a size of 4. It's linked with zones 2 (ENE) and 4 (ESE).</dd> 
<dt><b>*</b></dt> 
<dd>zone 2 has a size of 2. It's linked with zones 3 (ENE,ESE), 5 (SE), 4 (SSE,SSW) and 1 (SW,WSW,WNW).</dd> 
<dt><b>*</b></dt> 
<dd>zone 3 has a size of 2. It's linked with zones 5 (SSW), 4 (SW) and 2 (WSW,WNW).</dd> 
<dt><b>*</b></dt> 
<dd>zone 4 has a size of 2. It's linked with zones 2 (NNW,NNE), 4 (NE), 5 (ENE), 6 (ESE) and 1 (WSW,WNW,NW).</dd> 
<dt><b>*</b></dt> 
<dd>zone 5 has a size of 1. It's linked with zones 3 (NNW,NNE,NE), 7 (SE), 6 (SSE,SSW), 4 (SW,WSW,WNW) and 2 (NW).</dd> 
<dt><b>*</b></dt> 
<dd>zone 6 has a size of 1. It's linked with zones 5 (NNW,NNE), 7 (ENE,ESE) and 4 (WSW,WNW,NW).</dd> 
<dt><b>*</b></dt> 
<dd>zone 7 has a size of 1. It's linked with zones 5 (NW) and 6 (WSW,WNW).   </dd> 
<dt><b>Why such a complicated structure?</b></dt> 

</dl>
<p>Because it allows the module which calculates the gradient to work much faster. With this system, the number of zones is reduced a lot, and calculus on the mesh can go very fast. At the same time, this mesh structure is complicated to understand by us humans but it's very easy for the computer.</p>

 <h3>Gradient</h3>
<dl> 
<dt><b>Introduction</b></dt> 

</dl>
<p>For each zone defined in the mesh, LW calculates an estimation of the distance between the cursor and this zone.</p>
<p>The algorihm is based on the fact that to cross a zone which size is n, n movements are required. Easy, eh?</p>

<dl> 
<dt><b>Description</b></dt> 

</dl>
<p>Here's the way the algorithm works:</p>
<p>for each turn of the game, do:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>pick up a direction between the 12 defined directions. They have to be chosen is a peculiar order to avoid weird behaviors from fighters, but let's suppose we just pick up the &quot;next&quot; direction, ie if WSW was chosen the last time, we pick up WNW.  </dd>
</dl>
<p>and then for each zone in the mesh, do:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Compare the potential of the current zone with that of its neighbor zone. The neighbor zone to be chosen is the one which corresponds to the direction which has been previously picked up, and by potential I mean &quot;the distance to the cursor, estimated by the algorithm's last pass&quot;.</dd> 
<dt><b>*</b></dt> 
<dd>If potential_of_the_neighbor_zone &gt; (potential_of_the_current_zone + size_of_the_current_zone) then potentiel_of_the_neighbor_zone = potential_of_the_current_zone + size_of_the_current_zone   </dd> 
<dt><b>How can this work?</b></dt> 

</dl>
<p>Well, just ask my friend thom-Thom, he's the one who had the idea of this algorithm!</p>
<p>The basic idea is that by applying this simple rule to all the zones, after a certain amount of time, it's impossible to find any place in the mesh where the rule is not respected. And at this time, one can consider the potiential is right in any point.</p>
<p>Of course when the cursor moves the potential has to be recalculated, but you see, cursors move really slowly in Liquid War, so the algorithm has plenty of time to find a new stable solution...</p>

<dl> 
<dt><b>Demo</b></dt> 

</dl>
<p>It's possible to see this algorithm working by typing:</p>
<p>ufootgrad[n]</p>
<p>while playing, where [n] is the number of the team the gradient of which you want to view. The game is still running but you view a team's gradient being calculated in real time instead of seeing the fighters.</p>
<p>If you type ufootgrad0 the display comes back to normal mode.</p>

 <h3>Move</h3>
<dl> 
<dt><b>Introduction</b></dt> 

</dl>
<p>Once the gradient is calculated for any zone on the battlefield, it's quite easy to move the fighters, hey?</p>
<p>The following method is used to move the players:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>A &quot;main direction&quot; is chosen for the fighter, this direction is chosen using the gradient calculated on the mesh.</dd> 
<dt><b>*</b></dt> 
<dd>Knowing which direction is the main one, a &quot;level of interest&quot; is applied to the 12 defined directions.  </dd>
</dl>
<p>There are 4 &quot;level of interest&quot; for directions:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Main directions: the direction calculated.</dd> 
<dt><b>*</b></dt> 
<dd>Good directions: these directions should lead the fighter to the cursor.</dd> 
<dt><b>*</b></dt> 
<dd>Acceptable directions: ok, one can use this direction, since the fighter shouldn't loose any time using it.</dd> 
<dt><b>*</b></dt> 
<dd>Unpossible directions: wether there's a wall or using this direction means the fighter will be farer from his cursor than before, it always means that this direction will not be used, never.   </dd> 
<dt><b>Rules</b></dt> 

</dl>
<p>The fighters will try to find any matching situation in this list, and chose the first one.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>The main direction is available, no one on it, OK, let's follow it.</dd> 
<dt><b>*</b></dt> 
<dd>There's a good direction with no one on it, OK, let's follow it.</dd> 
<dt><b>*</b></dt> 
<dd>There's an acceptable direction with no one on it, OK, let's follow it.</dd> 
<dt><b>*</b></dt> 
<dd>The main direction is available, but there's an opponent on it, I attack! By attacking, one means that energy is drawned from the attacked fighter and transmitted to the attacker. When the attacked fighter dies, he belongs to the team which killed him.</dd> 
<dt><b>*</b></dt> 
<dd>A good direction is available, but there's an opponent on it, I attack!</dd> 
<dt><b>*</b></dt> 
<dd>The main direction is available, but there's a mate on it, I cure him. That's to say that energy is given to the mate. This way, when there's a big pool of fighters from the same team, they re-generate each other.</dd> 
<dt><b>*</b></dt> 
<dd>None of the previous situations found, do nothing.   </dd> 
<dt><b>Tips and tricks</b></dt> 

</dl>
<p>The behavior of the armies is quite tricky to set up. I had myself to try many algorithms before I came to something nice. In fact, I had to introduce some &quot;random&quot; behaviors. They are not really random for I wanted the game to behave the same when given the same keyboard input, but for instance, fighters will prefer NNW to NNE sometimes, and NNE to NNW some other times. By the way, I think Liquid War could stand as a nice example of the thoery of chaos.</p>

 <h2>Source code</h2> <h3>General remarks</h3>
<dl> 
<dt><b>Modularity</b></dt> 

</dl>
<p>Liquid War 5 is basically a big C program. I've splitted the source code in many small files for I do not like to have to handle big monolithic sources, but this does not mean Liquid War is very modular. In fact Liquid War 5 is quite bloated with global variables and other ugly stuff 8-(</p>

<dl> 
<dt><b>Coding style</b></dt> 

</dl>
<p>To be honest, it's a big mess. You won't find 2 files coded in the same maner... OK, I'm exagerating a bit. From now I try to make an effort and stick to basic rules such as:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>use the GNUish-style indentation - the default Emacs mode in fact</dd> 
<dt><b>*</b></dt> 
<dd>prefix global functions / variables / constants / types with lw_&lt;NAME_OF_THE_file&gt;_. For instance, a &quot;do_it&quot; function in myfile.c will be called lw_myfile_do_it</dd> 
<dt><b>*</b></dt> 
<dd>use capitals for constants, globals and types only. All functions are in lowercase with &quot;_&quot; to separate words</dd> 
<dt><b>*</b></dt> 
<dd>keep on using 8.3 filenames for .c source files. This is for better DOS integration. DOS version of Liquid War is still maintained, you know 8-)</dd> 
<dt><b>*</b></dt> 
<dd>use English only for code and comments  </dd>
</dl>
<p>I might decide to rename and cleanup everything some day, for it would help other coders to understand what I wrote, but well, this is certainly not a thrilling task 8-/</p>

 <h3>Source files organization</h3>
<dl> 
<dt><b>Main game code</b></dt> 

</dl>
<p>Here you'll find the main() function, the main game loop, application-wide constants and other global stuff.</p>
<p>It might be a good start if you want to hack the code.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>base.h: contains global constants used in many different files.</dd> 
<dt><b>*</b></dt> 
<dd>game.c / game.h: contains the main game loop.</dd> 
<dt><b>*</b></dt> 
<dd>main.c / main.h: the file where the main C function is declared. Doesn't contain much except calling init functions and running the GUI.   </dd> 
<dt><b>Menus</b></dt> 

</dl>
<p>The menus are coded using the Allegro GUI system. While this system is very powerfull, it's IMHO not adapted to very complex GUIs, and one of its drawbacks is that it's not so easy to redesign something once you've coded it.</p>
<p>Besides, when I started coding the GUI in 1998, I did it in a rather ugly way, and now I'm paying for my being lazy at that time, since I spent hours coding when I want to change something 8-/</p>
<dl> 
<dt><b>*</b></dt> 
<dd>about.c / about.h: contains the code for the about menu.</dd> 
<dt><b>*</b></dt> 
<dd>advanced.c / advanced.h: contains the GUI advanced options menu.</dd> 
<dt><b>*</b></dt> 
<dd>connect.c / connect.h: contains code for the &quot;connect&quot; menu which displays which players are connected to the server, before the game actually starts.</dd> 
<dt><b>*</b></dt> 
<dd>controls.c / controls.h: contains the code for the controls menu.</dd> 
<dt><b>*</b></dt> 
<dd>graphics.c / graphics.h: code for the graphic options menu.</dd> 
<dt><b>*</b></dt> 
<dd>internet.c / internet.h: contains the code for the &quot;Search for Internet games&quot; menu, where one can pick up a running server automatically with the help of the meta-server.</dd> 
<dt><b>*</b></dt> 
<dd>language.c / language.h: contains the code for the &quot;Language&quot; menu.</dd> 
<dt><b>*</b></dt> 
<dd>level.c / level.h: contains code for the menu where the player can select a level and its options (texture or color).</dd> 
<dt><b>*</b></dt> 
<dd>menu.c / menu.h: contains the code for the main menu.</dd> 
<dt><b>*</b></dt> 
<dd>netgame.c / netgame.h: contains the code for the net game menu.</dd> 
<dt><b>*</b></dt> 
<dd>options.c / options.h: contains the code for the options menu.</dd> 
<dt><b>*</b></dt> 
<dd>play.c / play.h: contains the code which ties the menu to the main gameloop.</dd> 
<dt><b>*</b></dt> 
<dd>rules.c / rules.h: code for the rules menu.</dd> 
<dt><b>*</b></dt> 
<dd>score.c / score.h: functions to display the scores at the end of the game.</dd> 
<dt><b>*</b></dt> 
<dd>speeds.c / speeds.h: contains the code for the speeds menu.</dd> 
<dt><b>*</b></dt> 
<dd>team.c / team.h: code for the team menu, where one choses which teams will play.</dd> 
<dt><b>*</b></dt> 
<dd>volume.c / volume.h: code for the sound menu.</dd> 
<dt><b>*</b></dt> 
<dd>wave.c / wave.h: code for the wave menu.   </dd> 
<dt><b>GUI tools</b></dt> 

</dl>
<p>These files contain various utilities which are used in the menus.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>alleg2.c / alleg2.h: contains some tweaked allegro functions. I wanted to use bitmaps with sevral colors for my fonts, and change some of the allegro default behavior. So rather than modifying the allegro source code right in the library I copied it in this file and then modified it.</dd> 
<dt><b>*</b></dt> 
<dd>back.c / back.h: this modules displays the background image.</dd> 
<dt><b>*</b></dt> 
<dd>dialog.c / dialog.h: contains code for standard dialog boxes.</dd> 
<dt><b>*</b></dt> 
<dd>error.c / error.h: contains functions to display error messages once the game is in graphical mode.</dd> 
<dt><b>*</b></dt> 
<dd>help.c / help.h: generic functions to display the various help pages.   </dd> 
<dt><b>Core algorithm</b></dt> 

</dl>
<p>Here's *the* interesting part. All the rest of the code is just sugar coat to display stuff, receive players commands, communicate with other computers, handle errors, etc... But the real thing is here!</p>
<p>It's funny to note that these files have almost not been modified since Liquid War 5.0.</p>
<p>It's also interesting to note that they represent a small percentage of the total amount of code in the game. This tends to prove - and I'm convinced of it - that game programming does not only consists in having great ideas, but also requires a lot of &quot;dirty&quot; and boring work. Honestly, coding an option menu is as boring as coding Liquid War algorithm is fun.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>fighter.c / fighter.h: contains code to move the armies, once the gradient has been calculated.</dd> 
<dt><b>*</b></dt> 
<dd>grad.c / grad.h: this module calculates the gradient for each team. One could say it's the &quot;kernel&quot; of the game, since most of the CPU time is spent in this module (except if you have a slow display...).</dd> 
<dt><b>*</b></dt> 
<dd>mesh.c / mesh.h: contains code to set up a usable mesh with a map. Mesh are re-calculated at each time a new game is started, the reason for this being that meshes are *very* big so it would not be reasonnable to save them directly on the HD.</dd> 
<dt><b>*</b></dt> 
<dd>monster.s / monster.h: assembly functions to speed-up the game. It's a replacement for some fighter.c functions.</dd> 
<dt><b>*</b></dt> 
<dd>spread.s / spread.h: contains assembly replacements for some functions of grad.c. These replacements do the same than the original ones from grad.c, but faster. Could still be optimized.   </dd> 
<dt><b>Moving cursors</b></dt> 

</dl>
<p>It looks like nothing, but moving a cursor and deciding where it should go if there's a wall in front of it is not that easy, especially if you want things to work nicely.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>autoplay.c / autoplay.h: contains the code for the computer AI. This module simulates keypresses from the computer, then the computer is handled as any other player.</dd> 
<dt><b>*</b></dt> 
<dd>move.c / move.h: provides an API to move the cursors.   </dd> 
<dt><b>User input</b></dt> 

</dl>
<p>Until 5.4.0, Liquid War did not have network support. As it is designed to be multiplayer, one needed to have several players on the same computer. The mouse also needed to be handled in a special way since cursors can *not* pass walls in Liquid War. Additionnally, I wanted all input channels (keyboard mouse and joystick) to be handled in a unified way.</p>
<p>This explains why there's so much code for user input, when one would think at first sight that &quot;polling the keyboard is enough&quot;.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>joystick.c / joystick.h: contains code to support joystick input. It wraps joystick buttons to virtual keyboard keys, so that joystick and keyboard behave exactly the same.</dd> 
<dt><b>*</b></dt> 
<dd>keyboard.c / keyboard.h: contains code to handle key presses.</dd> 
<dt><b>*</b></dt> 
<dd>mouse.c / mouse.h: wraps the mouse movements to virtual keyboard keys. This way the mouse can be used to control the players.   </dd> 
<dt><b>Initialisations</b></dt> 

</dl>
<p>These files contain functions to intialize various game components. 100% boring code.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>area.c / area.h: contains functions to create the game area. Basically it contains functions to create the data structures in which the level is stored during the game.</dd> 
<dt><b>*</b></dt> 
<dd>army.c / army.h: functions to create the armies, and place them on the battlefield.</dd> 
<dt><b>*</b></dt> 
<dd>asm.c / asm.h: various constants, macros and utilities to ensure that asembly code works correctly.</dd> 
<dt><b>*</b></dt> 
<dd>bigdata.c / bigdata.h: I had a really hard time with the malloc function with DJGPP under Win95 dos box. I tried to have it working for hours and hours but my program kept being buggy. So I decided to allocate the memory myself, in a memory zone I create at startup. This is what this module does: create a huge memory zone and then give parts of it to the rest of the program.</dd> 
<dt><b>*</b></dt> 
<dd>config.c / config.h: contains everything that is related to the game configuration. This module contains in global variables all the parameters that are stored in the config file.</dd> 
<dt><b>*</b></dt> 
<dd>cursor.c / cursor.h: contains the code to init the cursors and place them on the battlefield at the beginning of the game.</dd> 
<dt><b>*</b></dt> 
<dd>decal.c / decal.h: This module makes the link between teams and players. Its coding is quite ugly, for some modules in LW assume that when 2 teams are playing they are always teams 0 and 1. So when 3 teams are playing are playing and the second team loses, one has to make team 2 become team 1. That's what this module is for.</dd> 
<dt><b>*</b></dt> 
<dd>exit.c / exit.h: contains code that is executed when the game ends, it shuts down Allegro and displays messages on the console.</dd> 
<dt><b>*</b></dt> 
<dd>gfxmode.c / gfxmode.h: contains code to set up the various video modes, and defines which modes are available for each platform.</dd> 
<dt><b>*</b></dt> 
<dd>init.c / init.h: contains code to initialize Allegro with proper options and analyze failures.</dd> 
<dt><b>*</b></dt> 
<dd>palette.c / palette.h: contains function to set up the current color palette. Liquid War uses different palettes, depending on what colors are chosen for teams.   </dd> 
<dt><b>Graphics</b></dt> 

</dl>
<p>Here lies most of the graphic functions in Liquid War. There's not that much code since Liquid War's strength is not its visual effects, but rather its gameplay.</p>
<p>The only &quot;funny&quot; thing is the wave effect. I'm quite happy with it, and honestly, I do think it is rather fast, given the fact that it uses no 3D hardware at all.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>disp.c / disp.h: contains functions to display the battlefield.</dd> 
<dt><b>*</b></dt> 
<dd>distor.c / distor.h: this module contains code to create the &quot;wave effect&quot;. It uses a lot of data tables, and is quite complicated to understand...</dd> 
<dt><b>*</b></dt> 
<dd>glouglou.s / glouglou.h: assembly module, it is a replacement for some functions of distor.c. It goes much faster but does the same.</dd> 
<dt><b>*</b></dt> 
<dd>info.c / info.h: contains code to display the info bar. The info bar is the bar which display the time left and the amount of players for each team while the game is running.</dd> 
<dt><b>*</b></dt> 
<dd>message.c / message.h: provides an API to display messages during the game. Very useful if you want to debug the game: you can trace and display anything.</dd> 
<dt><b>*</b></dt> 
<dd>pion.c / pion.h: contains code to display the cursors.</dd> 
<dt><b>*</b></dt> 
<dd>viewport.c / vieport.h: code to allocate and resize the zone where the map is displayed, also called &quot;viewport&quot;.   </dd> 
<dt><b>Sound and music</b></dt> 

</dl>
<p>Sound and music routines required some encapsulation, since the game must be able to run even if the sound and/or music did not load correctly.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>music.c / music.h: contains the code to control MIDI playback.</dd> 
<dt><b>*</b></dt> 
<dd>sound.c / sound.h: functions to play sound.   </dd> 
<dt><b>Data management</b></dt> 

</dl>
<p>These functions handle the datafile contents and also the custom data.</p>
<p>Note that the various utilities such as liquidwarcol, liquidwarmap and liquidwartex do not share code with the main executable. This is obviously a design error, for liquidwarmap will handle maps in a very poor way and is unable to autodetect map errors, whereas the game does it rather well. Blame the programmer.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>disk.c / disk.h: contains all the code to access data from the hard drive. In fact, all the HD access is done at startup.</dd> 
<dt><b>*</b></dt> 
<dd>map.c / map.h: contains code to load the maps from a datafile raw data or a user defined bitmap to a usable structure in RAM.</dd> 
<dt><b>*</b></dt> 
<dd>maptex.c / maptex.h: contains code to handle the &quot;use default texture&quot; option, and associate a map with a given texture automatically.</dd> 
<dt><b>*</b></dt> 
<dd>texture.c / texture.h: contains code to handle textures. Textures are stored in a special format which uses 5 bits per pixel.   </dd> 
<dt><b>Random map generator</b></dt> 

</dl>
<p>Liquid War has a &quot;generate random map&quot; feature which is available within the game and also as an external program. The source code for the external program is in ./utils/lwmapgen in Liquid War source distribution. This program has been coded by David Redick, is also available on http://www.cs.clemson.edu/~dredick/lwmapgen/ and works on GNU/Linux. Compiling this program under DOS and/or Windows is untested and unsupported.</p>
<p>The random map generator within Liquid War - which of course works on any platform support by LW - uses for its greater part the same source code as the external lwmapgen program.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>random.c / random.h: wrapper for the map generator written by David Redick. It basically does the same as ./utils/lwmapgen/main.c except that it does it within Liquid War as it is running and not in an external independant program.   </dd> 
<dt><b>Time handling</b></dt> 

</dl>
<p>Time handling is fundamental in a game. Time is used for visual effects (waves...) during the game, it's used to generate some pseudo random stuff, well, it's used everywhere!</p>
<p>Note that on the client, I use 2 &quot;different&quot; clocks. The first counts the &quot;real&quot; time, in seconds. The second one is counts &quot;rounds&quot; and is incremented by 1 at each game round.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>srvtime.c / srvtime.h: code used to handle time on the server, where Allegro's functions are not available.</dd> 
<dt><b>*</b></dt> 
<dd>ticker.c / ticker.h: sets up a timer callback.</dd> 
<dt><b>*</b></dt> 
<dd>time.c / time.h: functions to know how long the game has been running, knowing that it can be interrupted.   </dd> 
<dt><b>In-game utilities</b></dt> 

</dl>
<p>These are various utilities use to monitor and control the game while one's playing.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>capture.c / capture.h: code used to capture the video output of the game and store it in .bmp files while playing.</dd> 
<dt><b>*</b></dt> 
<dd>checksum.c / checksum.h: utilities to generate a checksum from a given game state. Used in network code to make sure all the clients stay synchronized.</dd> 
<dt><b>*</b></dt> 
<dd>code.c / code.h: This file contains the code to handle key presses during the game. That's to say the pause key for instance.</dd> 
<dt><b>*</b></dt> 
<dd>profile.c / profile.h: provides tools to calculate how fast the game is runnning and what operations slow it down.</dd> 
<dt><b>*</b></dt> 
<dd>watchdog.c / watchdog.h: this module waits for &quot;secret codes&quot; to be typed while the game is running, and traps them.   </dd> 
<dt><b>Command line handling</b></dt> 

</dl>
<p>OK, now to all the UNIX guys, I *know* there are many ways to do things in a better and simple way than I did. But keep in mind that in 1998, under DOS, I had a rotten command line and even now I need everything to work on both UNIX and Microsoft platforms.</p>
<p>These utilities are not perfect, but they work, that's all I ask them.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>basicopt.c / basicopt.h: handles basic command line parameters such as &quot;-v&quot; or &quot;-h&quot;.</dd> 
<dt><b>*</b></dt> 
<dd>parser.c / parser.h: contains code to parse and analyze the command line parameters.</dd> 
<dt><b>*</b></dt> 
<dd>startup.c / startup.h: analyzes the command line parameters and stores them into global variables.   </dd> 
<dt><b>Locale support</b></dt> 

</dl>
<p>Liquid War now has locale support. Basically, all the labels and texts in the UI are stored in constants. There's simply file per language.</p>
<p>Note to translators: if you decide to translate the menus in another language, keep in mind that all the translations must fit in the various buttons and textboxes. The best resolution to test this - the one where letters take most place - is 640x480.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>lang.c / lang.h: contains code to handle language dependant stuff.</dd> 
<dt><b>*</b></dt> 
<dd>langen.c / langen.h: contains code to handle English specific stuff.</dd> 
<dt><b>*</b></dt> 
<dd>langfr.c / langfr.h: contains code to handle French specific stuff.   </dd> 
<dt><b>Log and various messages</b></dt> 

</dl>
<p>OK, the API of the log routines is a piece of crap. Now I'm simply too lazy to change it. It works, that's all I ask.</p>
<p>BTW, there's a clear advantage in using custom-made log functions instead of plain calls to &quot;fprintf(stderr,...&quot;. It might not be obvious for UNIX users, but think about Windows. Nothing like a &quot;tail -f&quot; there, nor a proper output redirection system. When a user clicks on the Liquid War icon, I want &quot;console&quot; information to be logged in a file!</p>
<dl> 
<dt><b>*</b></dt> 
<dd>log.h: common header for logcli.c and logsrv.c.</dd> 
<dt><b>*</b></dt> 
<dd>logcli.c: contains code to display messages on the console. It's usefull for console may have different behaviors when the games is used on different platforms. This file is used to compile the client.</dd> 
<dt><b>*</b></dt> 
<dd>logsrv.c: contains code to display messages on the console. This file is used to compile the server, which does not use Allegro at all.</dd> 
<dt><b>*</b></dt> 
<dd>popupgen.h: common header for popup functions.</dd> 
<dt><b>*</b></dt> 
<dd>popupw32.c: code to handle popup on the Win32 platform. Popups are a must-have under Windows for error diagnostics, since the average Windows user never gives any look at any log file...   </dd> 
<dt><b>Macros, utilities and string support</b></dt> 

</dl>
<p>As usual, I needed to prepare a small set of usefull macros.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>macro.h: contains basic wrappers/macros for snprintf like functions. This mostly to ease up string manipulation which is - as always - a nightmare in standard C.</dd> 
<dt><b>*</b></dt> 
<dd>path.c / path.h: code used to handle filenames and paths, for instance remove path and file extension from a filename.  </dd>
</dl>
<p>It's also important to note that Liquid War uses snprintf instead of sprintf, for using the latter is very likely to cause buffer overflows. Under Linux glibc provides this function but Microsoft does not provide it natively on Windows. Therefore I used a third party snprintf implementation by Mark Martinec: http://www.ijs.si/software/snprintf/ and its source is available in the ./utils directory of Liquid War source distribution.</p>

<dl> 
<dt><b>Byte order and endianess</b></dt> 

</dl>
<p>As you might know, PC Intel based computers are &quot;little-endian&quot; while Sun Sparc stations and Mac computers are &quot;big-endian&quot;. This is an issue for LW since in network games maps are transmitted in binary format. Therefore I needed to set up some (un)serialization fonctions.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>serial.c / serial.h: code used to transform integers and map headers into an uniform cross-platform byte stream which is readable by both little and big endian machines.   </dd> 
<dt><b>Thread support</b></dt> 

</dl>
<p>Liquid War does have thread support, but it is a &quot;limited&quot; thread support. I mean that the game is generally monothreaded, but a few functions use threads. For instance, calls to the meta-server are done within threads.</p>
<p>Basically, I do not really enjoy programming in a multithreaded environnement. So when possible, I chose the monothread path, and used threads only where I simply would not be able to find another acceptable solution.</p>
<p>I also needed to use some mutexes to prevent crashes in the user interface.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>mutxdos.c: provides fake mutex support under DOS. This module is here only to make compilation easier.</dd> 
<dt><b>*</b></dt> 
<dd>mutxgen.h: header for mutxdos.c, mutxunix.c and mutxw32.c.</dd> 
<dt><b>*</b></dt> 
<dd>mutxunix.c: provides mutex support on UNIX.</dd> 
<dt><b>*</b></dt> 
<dd>mutxw32.c: provides mutex support on Win32.</dd> 
<dt><b>*</b></dt> 
<dd>thrddos.c: provides fake thread support under DOS. This module is here only to make compilation easier.</dd> 
<dt><b>*</b></dt> 
<dd>thrdgen.h: header for thrddos.c, thrdunix.c and thrdw32.c.</dd> 
<dt><b>*</b></dt> 
<dd>thrdunix.c: provides thread support on UNIX.</dd> 
<dt><b>*</b></dt> 
<dd>thrdw32.c: provides thread support on Win32.   </dd> 
<dt><b>Launching external programs</b></dt> 

</dl>
<p>Liquid War might sometimes launch external programs. This is (for security reason) not a default behavior and has to be activated and configured by yourself, using the &quot;-callback&quot; command line option on the server for instance.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>execgen.h: header for execunix.c and execw32.c.</dd> 
<dt><b>*</b></dt> 
<dd>execunix.c: code to launch external programs on UNIX.</dd> 
<dt><b>*</b></dt> 
<dd>execw32.c: code to launch external programs on Win32.</dd> 
<dt><b>*</b></dt> 
<dd>exec2.c: code to launch external programs within the client, without any interaction with the user, ie no unwanted popping window for instance.   </dd> 
<dt><b>Low-level network code</b></dt> 

</dl>
<p>There are network packages for Allegro, but I decided not to use them. Socket support is not that hard to implement under UNIX and Win32 and besides, I've done it for my job recently, so I just knew how to do it.</p>
<p>Another reason which decided me to code my own toolbox is that I did not want Liquid War to have external dependencies - except Allegro of course. This way, UNIX gamers to not have to set up and/or download a specific network library. It's also easier to integrate the game in projects like Debian if it has few dependencies.</p>
<p>This network code is not a masterpiece, it's just a little set of tools that have proven to work. That's all.</p>
<p>BTW, it's important to notice that when linking with Allegro, most blocking UNIX calls (&quot;sleep&quot; or &quot;recv&quot; for instance) stop working: they alwasys return immediately. This led me to implement weird ugly hacks, like calling &quot;recv&quot; in a loop until it gets what it wants... This is theorically and practically a performance killer, but I found no other way to fix this. And FYI, this is not an Allegro bug, it's a feature 8-)</p>
<dl> 
<dt><b>*</b></dt> 
<dd>dnsutil.c / dnsutil.h: wrapper code to issue DNS requests, without having to handle the hostent struct.</dd> 
<dt><b>*</b></dt> 
<dd>sock2cli.c: sode used to wrap low-level network function on the client.</dd> 
<dt><b>*</b></dt> 
<dd>sock2gen.h: header for sock2cli.c and sock2srv.c.</dd> 
<dt><b>*</b></dt> 
<dd>sock2srv.c: code used to wrap low-level network function on the server.</dd> 
<dt><b>*</b></dt> 
<dd>sockdos.c: network API for DOS.</dd> 
<dt><b>*</b></dt> 
<dd>sockex.c: netowrk routines shared by sockunix and sockw32.</dd> 
<dt><b>*</b></dt> 
<dd>sockgen.h: header for sockdos.c, sockunix.c and sockw32.c.</dd> 
<dt><b>*</b></dt> 
<dd>sockunix.c: network API for UNIX.</dd> 
<dt><b>*</b></dt> 
<dd>sockw32.c: network API for Win32.   </dd> 
<dt><b>High-level network code</b></dt> 

</dl>
<p>These files contains network utilities which are Liquid War specific.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>chat.c / chat.h: functions used to handle chat messages in network games.</dd> 
<dt><b>*</b></dt> 
<dd>keyexch.c / keyexch.h: functions to send and receive keys to the server. Used on the client.</dd> 
<dt><b>*</b></dt> 
<dd>netconf.c / netconf.h: code to send and receive the config of the clients over the network.</dd> 
<dt><b>*</b></dt> 
<dd>netkey.c / netkey.h: contains some tools to manipulate key strokes over the network.</dd> 
<dt><b>*</b></dt> 
<dd>netmap.c / netmap.h: code to send and receive the maps over the network.</dd> 
<dt><b>*</b></dt> 
<dd>netmess.c / netmess.h: contains a parser to interpret plain text messages. Used when exhanging information over the network.</dd> 
<dt><b>*</b></dt> 
<dd>netplay.c / netplay.h: contains the code to set up and start network games.</dd> 
<dt><b>*</b></dt> 
<dd>network.c / network.h: contains some network related functions and constants used on the client.</dd> 
<dt><b>*</b></dt> 
<dd>ping.c / ping.h: code used on the client to estimate the average ping time with a server.</dd> 
<dt><b>*</b></dt> 
<dd>protocol.c / protocol.h: contains the sequence of messages send and recevied by the client when connecting on the server.</dd> 
<dt><b>*</b></dt> 
<dd>startinf.c / startinf.h: contains struct and tools to handle some network informations while starting a network game.   </dd> 
<dt><b>Communication with the meta-server</b></dt> 

</dl>
<p>The meta-server is called by both client and server. Basically, the server registers itself, and the client asks for a list of servers.</p>
<p>The meta-server itself is just a set of simple PHP scripts with a simple MySQL database. I chose PHP because my provider allows execution of PHP pages, that's all.</p>
<p>The protocol is *very* basic, and uses HTTP 1.0 for requests. Answers are received in plain text, with one information per line. There's no garantee that this would work with any HTTP server, but experience proved that it works with my provider 8-)</p>
<dl> 
<dt><b>*</b></dt> 
<dd>httputil.c / httputil.h: low level functions to handle http requests.</dd> 
<dt><b>*</b></dt> 
<dd>wwwcli.c / wwwcli.h: code used on the client to communicate with the meta-server.</dd> 
<dt><b>*</b></dt> 
<dd>wwwsrv.c / wwwsrv.h: code used on the server to communicate with the meta-server.   </dd> 
<dt><b>Server code</b></dt> 

</dl>
<p>The Liquid War server is a rather small program. The only thing it does is accept new players, transmit map and game parameters between them, and then &quot;replicate keys&quot;.</p>
<p>By &quot;replicate keys&quot; I mean that the server asks each client what keys have been pressed during the last round, and then dispatches this informations to all clients. This implies that the server has absolutely no idea of who's loosing, who's winning, etc...</p>
<p>All the &quot;logic&quot; of the server is coded in these files, the rest is only utilities and helper functions.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>server.c / server.h: main code for the server (equivalent of main.c for the client).</dd> 
<dt><b>*</b></dt> 
<dd>srvchan.c / srvchan.h: code used to handles channels on the server. A channel is associated to a given computer and may manage several teams.</dd> 
<dt><b>*</b></dt> 
<dd>srvcont.c / srvcont.h: global network controler used on the server.</dd> 
<dt><b>*</b></dt> 
<dd>srvteam.c / srvteam.h: code used to handle teams on the server.    </dd>
</dl> <h2>Bugs</h2> <h3>Report a new bug</h3>
<p>If you have troubles with Liquid War 5, if you think it is a bug, and if it is not described in this file, then just send a (precise...) decription of your problem to the Liquid War user mailing list.</p>
<p>Besides, it happens that now most bug reports come from the Debian tracking system &quot;http://bugs.debian.org/cgi-bin/pkgreport.cgi?pkg=liquidwar&quot;. Thanks to the Debian users and maintainers, it's a very valuable feedback source.</p>
<p>Additionnaly, on online bug tracking system is availalable on &quot;https://github.com/ufoot/liquidwar5/issues&quot;. I try to collect everything here : bugs reported on the mailing-list, bugs from Debian, and bugs I found myself. Alternatively you can report bugs directly on it 8-)</p>
 <h3>Network</h3>
<p>Network support in Liquid War is far from being perfect, so there are a bunch of little problems which can appear. Basically, once the game is correctly started on a LAN, you should have no problems, but getting the game started might be difficult.</p>
 <h3>Mouse does not work</h3>
<p>Some users reported that they were unable to control the Liquid War cursor with the mouse. Well, the answer is a typical Microsoftish &quot;this ain't a bug, it's a feature!&quot;.</p>
<p>More seriously, you're supposed to move the cursor with the keyboard in Liquid War. There's no way to handle the cursor &quot;like a mouse pointer&quot; (*). This is due to:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Severe limitations in the Liquid War core algorithm.</dd> 
<dt><b>*</b></dt> 
<dd>The fact that moving the cursor &quot;too fast&quot; would really change the gameplay of Liquid War. As a Liquid War integrist 8-) I can tell you the game would really not be the same if you could move the cursor as fast as you wish. It's part of the game that sometimes it takes you ages to recover from a strategical mistakes. You need to think twice before going to the very end of a level. That's strategy. At least that's how I view things... Anyways as I mentionned above there's a limitation in the core algorithm.  </dd>
</dl>
<p>(*) This is not perfectly true, there's a way to control the cursor with the mouse, but it's designed for the case &quot;4 people want to play on the same computer and one single keyboard is not enough&quot;. Controlling the cursor with the mouse in Liquid War is possible but yet rather hard to master 8-/ Try it and you'll understand what I mean. This mode can be set up in the &quot;Teams&quot; menu.</p>
 <h3>Game does not start</h3>
<p>On non UNIX platforms such as Windows or DOS, Liquid War is distributed in a .zip file. It's IMPORTANT that you unzip the .zip files with an &quot;unzipper&quot; which preserves the directory structure. Most install problems under Windows come from broken unzipping programs which extract all files in the same directory... WinZip 8.x or the unzip32.exe utility that comes with DJGPP are both able to uncompress Liquid War .zip files correctly.</p>
<p>On Liquid War 5.5.9 and later, the Windows version should detect this problem automatically and warn you with a message which basically says something like &quot;Unable to load datafile. Are you sure Liquid War is correctly installed?&quot;. If you get this message, you need to reinstall the game by unzipping it with a &quot;correct&quot; unzipping program which does not wreck directory structrure up.</p>
 <h3>Datafile bugs</h3>
<p>Sometimes there are some problems when compiling the datafile, this includes:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>The liquidwarcol, liquidwarmap and liquidwartex utilities might freeze or segfault. Typing &quot;make&quot; again often solves the problem.</dd> 
<dt><b>*</b></dt> 
<dd>The background image sometimes ends up using the wrong palette, which has a very nasty consequence: it looks ugly.  </dd>
</dl>
<p>These bugs are quite hard to get rid off, since I can not reproduce them easily. The good solution would be to completely rewrite the liquidwarcol, liquidwarmap and liquidwartex utilities.</p>
 <h3>Midi does not work on OSS</h3>
<dl> 
<dt><b>Preamble</b></dt> 

</dl>
<p>IF your midi music on Liquid War, or indeed any other Allegro game, doesn't work and you are using the OSS (Open Sound System) drivers (these are the sound drivers which come with the standard kernel distribution), this may well be because Allegro only supports &quot;FM synthesis&quot; and not &quot;wavetable&quot; when it is using OSS. FM synthesis is a very old method of making sound from MIDI and has long since been replaced by wavetable synthesis, with the net result that it's quite possible you've got OSS MIDI working nicely in other applications without having FM support set up at all. This is what I found. (It has to be said that I didn't find the FM sound quality quite as bad as people have said, though).</p>
<p>In this situation, it looks to me like you have the following choices:</p>

<dl> 
<dt><b>Hack Allegro...</b></dt> 

</dl>
<p>to implement wavetable midi on OSS :-)</p>
<p>and for the rest of us...</p>

<dl> 
<dt><b>Use Allegro's DIGMID midi driver...</b></dt> 

</dl>
<p>which creates audio from MIDI using a set of patches (more info here: http://www.talula.demon.co.uk/allegro/digmid.html) and plays back through your sound card's audio.</p>

<dl> 
<dt><b>Get an FM driver up and running...</b></dt> 

</dl>
<p>Which is comprised of the following steps:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Find out which FM driver is appropriate for your sound card. If you have distribution-specific tools and docs for setting up sound, try those. If not, you will need to be familiar with the knowledge in the Sound-HOWTO and Kernel-HOWTO i.e. know how to compile kernels and modules and deal with sound drivers.</dd> 
<dt><b>*</b></dt> 
<dd>Look through the OSS modules in 'make menuconfig' and see if anything catches your eye. See if there is any specific documentation on your sound card on http://www.linuxdoc.org. Do a few web searches. For my AWE64, I use the OPL3 driver.</dd> 
<dt><b>*</b></dt> 
<dd>Compile and install the FM driver module, or set up your system to use the new kernel if you want to compile the driver in.</dd> 
<dt><b>*</b></dt> 
<dd>Load the module, or boot your new kernel. It is very important that you pay attention to what is said in the 'help' for your FM driver in 'make menuconfig' and read any necessary files in the Documentation/sound/ directory. For example, I just had a nice half-hour wondering why the hell my FM wasn't working now when it had been before - with the OPL3 driver, you have to give the option io=0x388 to insmod. Which is stated nice and clear in the docs, but of course I had forgotten since then. You can prevent such happenings by recording options permanently in /etc/modules.conf - see the manpage etc.</dd> 
<dt><b>*</b></dt> 
<dd>Try the game. If it's worked you will hear particularly beepy music. Enjoy!   </dd> 
<dt><b>Opl3 occult FAQ</b></dt> 

</dl>
<p>--IMPORTANT-- If you are using Liquid War, your FM will only work if you go to the map 'Elephant inside a boa' and proceed to chase each other round in circles for at least 10 minutes. This cures a bug in the design of the OPL3 interface which conflicts badly with the core Liquid War algorithms. How the hell the music hardware even knows about the core algorithms I don't know, but that's what I made of the now-defunct opl3-occult-FAQ, from which here is an excerpt:</p>
<p>Many roads a man must take. Those with one-track minds are DOOMED, I tells ya.</p>
<p>---- The Liquid War algorithm calculates distances to one place, the cursor.</p>
<p>And:</p>
<p>Man or machine, face or code, must stand strong and solid; must not just ooze away as slime.</p>
<p>---- We think it might just take objection to the whole 'slimy' nature of the LW beings. As well as it being LIQUID War.</p>
<p>So, our carefully tailored approach, is to firstly have the players going in all the possible different directions evenly by moving around the map in circles, and secondly to divert the opl3's attention from the general slimy liquidness of it all by emphasizing the solidity, reality, and natural goodness of that classic tapestry: an elephant inside a boa.</p>
<p>That and it's a f***ing ace level.</p>

 <h3>Checksum errors</h3>
<p>The Liquid War server is a &quot;light&quot; servers which - to some extent - has no idea about what is going on in the game. It simply replicates key strokes between clients and each client maintains its own game state. Normally, the game is designed so that given the same user input, it will behave exactly the same.</p>
<p>However, it happens that sometimes 2 clients can behave differently, and this is a (severe) bug. One consequence is that messages reporting &quot;Checksum errors&quot; appear on the server's and on the client's console output. This bug appears when using non-default rules settings. Basically, if someones tweaks his rules, then the checksum errors appear. Of course I double-triple checked that options were correctly sent on the network, but, well, could not fix the bug. Yet. The short term solution seems to play with default factory settings...</p>
<p>I'm highly interested in bug-reports concerning this problem.</p>
 <h2>To do</h2> <h3>Bug-fixing</h3>
<p>In its latest releases Liquid War is quite stable IMHO. However there are still some issues with network under Windows for instance. I'm aware of these bugs and I'm trying to fix them but this does really take time.</p>
<p>I always welcome bug-reports and patches, as making Liquid War W 5.x.x as stable and bug-free as possible is really important to me - and most of the time players also appreciate stable programs 8-)</p>
<p>The most important bug-fixing area is probably cross-platform support. That is, make sure that the game runs fine on every supported OS. For instance, it's quite common for Mac OS/X and/or FreeBSD users to &quot;crash&quot; the game. This rarely happens on GNU/Linux, just because it has been so much more tested on this platform. This applies to Liquid War itself and also, to some extent, to Allegro.</p>
 <h3>New features</h3>
<p>Let's be clear: no new features in Liquid War 5. It's bloated, complicated, old, uninteresting to hack. All new features should be found in Liquid War 6.</p>
 <h3>Liquid War 6</h3>
<p>Since summer 2005, Liquid War 6, a complete rewrite of Liquid War, is on its way. See http://www.gnu.org/software/liquidwar6/ or &quot;https://ufoot.org/liquidwar/v6&quot; for more informations.</p>
 <h2>Work in progress</h2> <h3>Note on releases</h3>
<p>Whenever Liquid War is released, I usually pass the good news to Freshmeat ( http://freshmeat.net/projects/liquidwar/ ). Then all releases are accessible from the main download page, which is &quot;https://ufoot.org/liquidwar/v5/download&quot;.</p>
<p>Releasing the game takes time, for I want all binaries to install properly and sources to compile cleanly. Therefore there might be some delay before the time coding is over and the time a release is actually ready. So for impatients and/or for people who need to test out the very latest versions (eg someone who wants to compile the game on a new platform), it's possible to access the source repository directly.</p>
 <h3>About GIT</h3>
<p>Historically, Liquid War has used CVS, GNU Arch (aka tla), and now uses git http://www.kernel.org/pub/software/scm/git/docs/gittutorial.html.</p>
<p>So FYI the previously active CVS and GNU Arch repositories, on Sourceforge and Savannah, are currently unmaintained. It has moved to Github.</p>
 <h3>How to get latest releases</h3>
<p>A typical git command would be:</p>
<p>git clone https://github.com/ufoot/liquidwar5.git</p>
<p>If you are interested, I can open this repository in read/write mode, however one of the points of git is that it is distributed and allows cooperative developpement with multiple depots, so this isn't mandatory. And anyways, importing myself patches received by email has never been a real burden.</p>
<p>Besides, most developpement is now done on Liquid War 6. See http://www.gnu.org/software/liquidwar6/ or &quot;https://ufoot.org/liquidwar/v6&quot; for more informations.</p>
 <h2>Copying</h2>
<p>Liquid War is a multiplayer wargame.</p>
<p>Copyright (C) 1998-2025 Christian Mauduit (ufoot@ufoot.org)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A partICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA</p> <h2>AUTHOR</h2>
<p>Christian Mauduit &lt;ufoot@ufoot.org&gt;</p>
