---
title: "sopwith(6)"
name: "sopwith"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sopwith/"
description: "sopwith – classic aerial combat shoot em up game"
---

<p>sopwith – classic aerial combat shoot em up game</p> <h2>SYNOPSIS</h2>
<pre><code>sopwith [ -n | -s | -c | -l | -j host ] [-f] [-glevel] [-m filename] [-q]</code></pre><h2>DESCRIPTION</h2>
<p>Sopwith is a modern port of the classic 1980s shoot 'em up game of the same name. The game has a World War I aviation theme. The object of Sopwith is to destroy all enemy targets with a somewhat limited airforce.</p>
<p>It can be played both in single player and multiplayer mode over a TCP/IP network.</p>
<p>Sopwith looks for a configuration file in the user's home directory at <i>~/.local/share/SDL Sopwith/sopwith.cfg</i>; the configuration file is only generated after the user changes one of the settings from the in-game options menu. Details about the contents of this file can be found in <b>sopwith.cfg</b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n</dt> 
<dd>Start a single player game in novice mode. In novice mode there are no oxen or birds, you have infinite ammo and bombs, and it is not possible to stall the plane. This is a good option if you are new to the game, or if you're just interested in more casual gameplay without so much of a challenge.</dd> 
<dt>-s</dt> 
<dd>Start a single player game in expert mode</dd> 
<dt>-c</dt> 
<dd>Start a single player vs. computer game</dd> 
<dt>-l</dt> 
<dd>Start a network game listening for a network connection. See the section &quot;MULTIPLAYER SERVERS&quot; below for more details.</dd> 
<dt>-p</dt> 
<dd>Use a different TCP port for multiplayer games than the default (3847).</dd> 
<dt>-j <i>host:port</i></dt> 
<dd>Start a network game, connecting to another listening host as specified by <i>host:port</i>. If the port number is not specified then TCP port 3847 is used.</dd> 
<dt>-f</dt> 
<dd>Start in full screen mode if possible.</dd> 
<dt>-g<i>level</i></dt> 
<dd>Start the game on the indicated difficulty level. For instance, use -g2 to start the game on level 2. The default is level 0.</dd> 
<dt>-q</dt> 
<dd>Turn off sound (quiet)</dd> 
<dt>-m <i>filename</i></dt> 
<dd>Load new mission (level) from the given filename. See <b>sopwith-mission</b>(5) for details of the level format.</dd> 
<dt>-v or --version</dt> 
<dd>Show version number and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>sopwith -c -q</dt> 
<dd>Start a single player game vs. the computer with sound disabled.</dd> 
<dt>sopwith -g3 -p 9999 -l</dt> 
<dd>Start a game server, listening on TCP port 9999, playing on level three difficulty.</dd> 
<dt>sopwith -j example.com:9999</dt> 
<dd>Connect to a game server at <i>example.com</i> on TCP port 9999.</dd>
</dl> <h2>CONTROLS</h2>
<p>The standard controls on a US layout keyboard are as follows:</p>
<dl> 
<dt>comma</dt> 
<dd>pull up</dd> 
<dt>slash</dt> 
<dd>pull down</dd> 
<dt>period</dt> 
<dd>flip plane</dd> 
<dt>Z</dt> 
<dd>decrease speed</dd> 
<dt>X</dt> 
<dd>increase speed</dd> 
<dt>space</dt> 
<dd>fire machine gun</dd> 
<dt>B</dt> 
<dd>drop bomb</dd> 
<dt>H</dt> 
<dd>autopilot plane to home base</dd> 
<dt>S</dt> 
<dd>turn on sound effects</dd> 
<dt>Ctrl+R</dt> 
<dd>restart the current game, only works in single player mode</dd> 
<dt>Ctrl+Q</dt> 
<dd>quit the current game, only works in single player mode</dd> 
<dt>Ctrl+C</dt> 
<dd>quit</dd> 
<dt>Ctrl+C Ctrl+C Ctrl+C</dt> 
<dd>quit immediately</dd>
</dl> <h2>SCORING</h2>
<p>Playing the game, you can rack up a score based on targets destroyed. You <i>lose</i> the same number of points if your own targets get destroyed. The scoring is as follows:</p>
<dl> 
<dt>Enemy Plane</dt> 
<dd>50 points</dd> 
<dt>Ground target</dt> 
<dd>100 points</dd> 
<dt>Oil tank</dt> 
<dd>200 points</dd> 
<dt>Planes left over when completing a level</dt> 
<dd>25 points each</dd>
</dl>
<p>If you do very well, you may obtain a high score! The high score is shown on the title screen of the game after 10 seconds. High scores are stored in the high score file: <i>~/.local/share/SDL Sopwith/hiscores.txt</i></p> <h2>DASHBOARD</h2>
<p>At the bottom of the screen, the plane's dashboard is shown. This consists of several components:</p>
<dl> 
<dt>Score</dt> 
<dd>Your current score, which is accumulated from the enemy targets and planes you have successfully destroyed (see <b>SCORING</b> above). In multiplayer two scores are shown, so that both players can see each others' scores.</dd> 
<dt>Lives (Cyan)</dt> 
<dd>Number of lives remaining. You have five lives.</dd> 
<dt>Fuel (Cyan)</dt> 
<dd>Amount of fuel remaining in your aircraft. Once this becomes empty, you need to return to your home base to refuel, or your plane will crash.</dd> 
<dt>Bombs (Magenta)</dt> 
<dd>Number of bombs remaining. You can carry a maximum of five bombs. Once you have dropped all of them, you must return to your home base to get more.</dd> 
<dt>Bullets (White)</dt> 
<dd>Number of bullets left for your machine gun. Once you have used up all your ammunition, you mut return to your home base to get more.</dd> 
<dt>Map</dt> 
<dd>Shows the contents of the level. Cyan and magenta dots indicate the positions of allied and enemy planes and ground targets.</dd>
</dl> <h2>TIPS</h2>
<p>The following are some tips for playing the game:</p>
<ul> <li>Start off by playing in single player mode before playing against the computer. This will allow you to &quot;get the feel of the stick&quot; without being attacked by enemy planes. Practice dropping bombs on ground targets, as this is a key skill.</li> <li>Accelerate to maximum speed on takeoff, otherwise you may stall the plane. Moving at speed is particularly important when playing against the computer, as you are otherwise likely to be outmanuevered by the enemy planes.</li> <li>Bombs can be used against planes as well as ground targets. It can sometimes be easier to hit a plane with a bomb instead of the machine gun.</li> <li>The machine gun can be used to destroy ground targets as well as planes. This can save time if you run out of bombs, and some targets at the edges of the map are even easier to destroy this way. Since the machine gun has a limited range, reducing your speed when attacking a ground target can give you more time to aim and attack before you have to pull away. But don't reduce the speed too much or the plane may stall.</li> <li>Computer planes will try to tail you so that they can shoot you down. Don't allow them to get a clear shot. &quot;Wiggling&quot; the plane by repeatedly pulling up and down can be an effective evasive maneuver.</li> <li>Firing your machine gun through a flock of birds will cause the birds to disperse, and the computer planes will sometimes hit a bird and crash. However, this tactic can also backfire for obvious reasons.</li> <li>Each computer plane has a &quot;territory&quot; and if you escape that territory they will break off their pursuit. At the boundary between territories you can sometimes trick two planes into crashing into each other.</li> <li>When your plane is crashing, the pull up/down keys still have a small effect on your trajectory. You can use this to try to crash your plane into an enemy ground target.</li> <li>Hitting the top of your screen stalls your plane. Hold down the pull up key to break out of the stall before your plane crashes into the ground.</li> <li>The autopilot can make mistakes that lead to a crash. This is particularly a risk in higher levels if you're flying at very high speed. To avoid crashing, make sure that you're as close as possible to your home base before hitting the home key, and that you have a clear path to the runway.</li> <li>It's possible to fly upside down, but trying to drop bombs while inverted is usually unwise.</li>
</ul> <h2>MEDALS</h2>
<p>If the &quot;medals&quot; game option is turned on, the player is rewarded with ribbons and medals for the following:</p>
<dl> 
<dt>Flying Ace Ribbon (cyan with a single white stripe)</dt> 
<dd>Shooting down 5 planes</dd> 
<dt>Top Flying Ace Ribbon (cyan with two white stripes)</dt> 
<dd>Shooting down 25 planes (difficult!)</dd> 
<dt>Service Ribbon (cyan with white edges)</dt> 
<dd>Three successful raids</dd> 
<dt>Perfect Ribbon (white with two magenta stripes)</dt> 
<dd>Finishing a level with no planes lost</dd> 
<dt>Competence Medal (white medal on a cyan ribbon)</dt> 
<dd>Gaining 25 points in a single flight, where 3 points are awarded per plane and 4 per building</dd> 
<dt>Ribbon of Competence (white with magenta stripe)</dt> 
<dd>As above, a second time</dd> 
<dt>Purple Heart (magenta heart on a cyan ribbon)</dt> 
<dd>Returning to base after having been damaged. This medal is impossible to attain if wounded planes are turned off.</dd> 
<dt>Ribbon of Valour (magenta with white stripe)</dt> 
<dd>Gaining a certain number of points for destroyed planes and buildings; the points depend on whether the player was damaged at that point in time, and how far away the destroyed object was from the player's base</dd> 
<dt>Victoria Cross (cyan cross on a magenta ribbon)</dt> 
<dd>As above, but a few more points</dd>
</dl>
<p>Medals are only awarded if you get back to base safely. For example, if you destroy some targets but then crash, or if you shoot down a plane but get shot down yourself, it doesn't count.</p> <h2>MULTIPLAYER SERVERS</h2>
<p>When run in &quot;listen&quot; mode with the <b>-l</b> command line flag (see above), <b>sopwith</b> runs as a server that listens for an incoming connection. To make this server available from a home Internet connection, you will typically have to set up a port forward from your Internet router. The port to forward is TCP port 3847. You will also need to find out your public IP address so that the other player can connect.</p>
<p>Alternatively, if you have access to a *nix-based server then it may be preferable to run something like a dedicated server that avoids the hassle of port forwarding and dynamic IPs. All that is needed in order to do this is to run a TCP server that forwards connections between two clients. This can be done using <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1); for example:</p>
<p>nc -l -p 3847 -c &quot;nc -l -p 3847&quot;</p><p>Developing the above command into a complete shell script for a continually-active dedicated server is left as an exercise for the reader.</p><h2>WWW</h2>
<p><a href="https://fragglet.github.io/sdl-sopwith">https://fragglet.github.io/sdl-sopwith</a></p> <h2>BUGS</h2>
<ul> <li>Multiplayer is currently very limited; only two player games are supported. The original game allowed up to four players per game when using the Imaginet network hardware.</li> <li>Planes fly increasingly faster at higher levels and the game eventually becomes unplayable.</li> <li>The plane AI (used for computer planes and for the autopilot) sometimes does very stupid things.</li> <li>There is only one level (although you can, at least, make your own now!)</li>
</ul> <h2>BUG REPORTS</h2>
<p>Bugs can be reported to the GitHub issue tracker:</p>
<p><a href="https://github.com/fragglet/sdl-sopwith">https://github.com/fragglet/sdl-sopwith</a></p> <h2>FILES</h2>
<dl> 
<dt>~/.local/share/SDL Sopwith/sopwith.cfg</dt> 
<dd>Configuration file. See <b>sopwith.cfg</b>(5).</dd> 
<dt>/var/games/sopwith/hiscores.txt</dt> 
<dd>High scores file. This is shared between all users on the system. On Debian systems, the file can only be written by users that are in the games group. If you want to share system-wide high scores with multiple friends on the same Debian system, add everyone's user into the games group. Be aware that once you do this, those other users can cheat and edit their names into the list.</dd> 
<dt>~/.local/share/SDL Sopwith/hiscores.txt</dt> 
<dd>Alternate high scores file. If the system-wide high scores file can't be used, the game will save one here instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sopwith.cfg</b>(5), <b>sopwith-mission</b>(5), <b>triplane</b>(6), <b>airstrike</b>(6), <b>piu-piu</b>(1)</p> <h2>AUTHORS</h2>
<p>Originally written by David L. Clark for BMB Compuscience <br/> Modern SDL port By <a href="mailto:fraggle@gmail.com">Simon Howard</a>, Jesse Smith</p> <h2>HISTORY</h2>
<p>Sopwith was originally developed by BMB Compuscience of Canada as a demonstration game for their Imaginet Networking System. The system was not commercially successful but Sopwith became a popular game for the IBM PC and compatibles. A sequel that is referred to by fans as &quot;Sopwith 2&quot; was actually a newer version rather than a different game, but included extra features, such as oxen and birds (the oxen being an in-joke reference to a BMB employee who was nicknamed &quot;Ox&quot;).</p>
<p>The original author, David L. Clark, later released &quot;Sopwith - The Network Edition&quot; with several extra features including comical heads-up &quot;splats&quot; and wounded planes; a follow-up titled &quot;The Author's Edition&quot; contained the same features. This version of Sopwith is based on the released source code to the Author's Edition.</p>
<p>The real Sopwith Camel F.1 was one of the most famous fighter planes of World War I; Camel pilots shot down 1,294 enemy aircraft over the course of the war, more than any other aircraft. The plane gained a reputation for being agile but difficult to fly; many novice pilots crashed the plane on takeoff. The Camel was designed and manufactured by the Sopwith Aviation Company, founded by aviation pioneer Thomas Sopwith; 5,490 aircraft were produced. In popular culture the Camel is known for being the biplane flown by the protagonist in the <i>Biggles</i> series of novels, and by Snoopy in the <i>Peanuts</i> comic strip.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1984, 1985, 1987 BMB Compuscience Inc. <br/> Copyright © 1984-2000 David L. Clark <br/> Copyright © 2001-2024 Simon Howard, Jesse Smith</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
