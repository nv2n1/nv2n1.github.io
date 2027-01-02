---
title: "xblast-tnt-smpf(6)"
name: "xblast-tnt-smpf"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xblast-tnt-smpf/"
description: "XBlast (TNT) – Multi-player \"Blast the Others\" game"
---

<p>XBlast (TNT) – Multi-player &quot;Blast the Others&quot; game</p>

 <h2>SYNOPSIS</h2>
<pre><code>xblast-tnt [options]</code></pre><h2>DESCRIPTION</h2>
<p>XBlast is a multi-player arcade game for X11R5/R6. The game can be played with at least two players and up to six players. It was inspired by the video/computer game Bomberman/Dynablaster which was to my knowledge first programmed for NEC's PC Engine/Turbo Grafx. Other (commercial) versions of the original game exist for IBM-PC, Atari ST, Amiga, NES, GameBoy and Super NES.</p>

 <h2>Actualized information you can obtain on the web page:</h2>
<p>http://xblast.sourceforge.net/ Follow the link Player-Tutorials</p>

 <h2>LAUNCHING XBLAST</h2>
<p>Just type xblast-tnt in an xconsole.</p>

 <h2>SOUND OPTIONS</h2>
<p>This option is only valid when <i>XBlast</i> was compiled with the optional sound support. Freebsd, Linux and Sun should be supported.</p>
<dl> 
<dt><b>-ns</b></dt> 
<dd>This disables the sound support.</dd>
</dl>

 <h2>OTHER OPTIONS</h2>
<p>The program <i>XBlast</i> supports the following command-line options:</p>
<dl> 
<dt><b>-central</b></dt> 
<dd>This option starts the program as central server.</dd> 
<dt><b>-check</b></dt> 
<dd>This option verifies if all levels are loadable.</dd>
</dl>

 <h2>PLAYING XBLAST</h2>
<p>The idea of the game is quite simple: &quot;There can be only one ...&quot;. So the aim is to blast away all the other players. Use your bombs to blast away the other players and certain blocks (e.g. the ?-Blocks in the 1st level). Below some of these blocks there are extras.</p>
<p>The program <i>XBlast</i> can be played locally or in network. After you started <i>XBlast</i> it will display an intro. The next step will show you the &quot;Main Menu&quot;. In the &quot;Main Menu&quot; you can decide if you want to start a local game, join a network game or host a network game. For detailed information please go to the web site.</p>

 <h2>CONTROLS</h2>
<p>The following will explain the default bindings. These keys control the first (right) player at your display:</p>
<dl> 
<dt><i>KP_8</i>,<i> KP_Up</i></dt> 
<dd>Player starts walking up.</dd> 
<dt><i>KP_2</i>,<i> KP_Down</i></dt> 
<dd>Player starts walking down.</dd> 
<dt><i>KP_4</i>,<i> KP_Left</i></dt> 
<dd>Player starts walking to the left.</dd> 
<dt><i>KP_6</i>,<i> KP_Right</i></dt> 
<dd>Player starts walking to the right.</dd> 
<dt><i>KP_5</i></dt> 
<dd>Player stops (in the center of the next block).</dd> 
<dt><i>KP_0</i>,<i> KP_Insert</i></dt> 
<dd>Player drops a bomb (in the center of the current block).</dd> 
<dt><i>Return</i>,<i> KP_Add</i></dt> 
<dd>Player uses special function (e.g. remote control, special bombs).</dd> 
<dt><i>KP_Subtract</i></dt> 
<dd>Pause of level in Local Game.</dd> 
<dt><i>KP_Multiply</i></dt> 
<dd>Request to abort the level.</dd> 
<dt><i>KP_Divide</i></dt> 
<dd>Cancel abort request.</dd>
</dl>
<p>The following keys control the second (left) player at your display:</p>
<dl> 
<dt><i>T</i></dt> 
<dd>Player starts walking up.</dd> 
<dt><i>V</i>,<i> B</i></dt> 
<dd>Player starts walking down.</dd> 
<dt><i>F</i></dt> 
<dd>Player starts walking to the left.</dd> 
<dt><i>H</i></dt> 
<dd>Player starts walking to the right.</dd> 
<dt><i>G</i></dt> 
<dd>Player stops (in the center of the next block).</dd> 
<dt><i>Space</i></dt> 
<dd>Player drops a bomb (in the center of the current block).</dd> 
<dt><i>Tab</i></dt> 
<dd>Player uses special function (e.g. remote control, special bombs).</dd> 
<dt><i>P</i></dt> 
<dd>Pause of level in Local Game.</dd> 
<dt><i>A</i></dt> 
<dd>Request to abort of level.</dd> 
<dt><i>Z</i></dt> 
<dd>cancel abort request.</dd>
</dl>
<p>A single player can use both key sets for playing. Furthermore the following keys effect all players:</p>
<dl> 
<dt><i>P</i></dt> 
<dd>pause game, resume game after pause.</dd> 
<dt><i>Escape</i></dt> 
<dd>Go to previous menu.</dd>
</dl>
<p>Please note that since <i>XBlast 2.7.x</i> the keybindings can be customised via Options Menu Controls (see also https://blast.sf.net/ <i>).</i></p>

 <h2>EXTRA SYMBOLS</h2>
<p>There are many extras to be found in xblast. Most of the time they can be found under blastable blocks, sometimes they are just lying around. The following extras can be found in nearly any level. You will keep these extras until you have lost all your lives or the level ends. See the web site for actualized information.</p>
<dl> 
<dt><b>Bomb <i>(red frame)</i></b></dt> 
<dd>This extra increases the number of bombs you can drop by one.</dd> 
<dt><b>Flame <i>(yellow flame)</i></b></dt> 
<dd>This extra increases the range of your bombs by one field.</dd>
</dl>
<p>Furthermore in several levels the following symbol can be found:</p>
<dl> 
<dt><b>Skull <i>(cyan frame)</i></b></dt> 
<dd>This is not really an extra, but you will be infected with an random illness when picking it up. You will be healed automatically after a certain time, or if you loose one life. Additionally you can infect other players while being ill by running past them.</dd>
</dl>
<p>In many levels there is also a special extra. There will always be only one type of special extra per level and you will loose it if you loose a life. The following special extras can be found:</p>
<dl> 
<dt><b>Kick extra <i>(moving bomb in blue frame)</i></b></dt> 
<dd>This extra enables you to kick bombs by running into them.</dd> 
<dt><b>Invincibility <i>(star in golden frame)</i></b></dt> 
<dd>This extra makes you invincible for some time. You are not killed by explosions, stunned by moving bombs, nor infected by skulls.</dd> 
<dt><b>Global Detonator <i>(button in deep pink frame)</i></b></dt> 
<dd>Picking up this extra ignites all bombs on the map. Use with care.</dd> 
<dt><b>Construction Bombs <i>(bricks and bombs in firebrick frame)</i></b></dt> 
<dd>This extra gives you construction bombs as special bombs. These bombs create a blastable block when exploding. Use the special key to drop them.</dd> 
<dt><b>Remote Control <i>(button box in spring green frame)</i></b></dt> 
<dd>This extra enables you to ignite all your bombs by pressing the special key.</dd> 
<dt><b>Teleport Extra <i>(beaming player in orchid frame)</i></b></dt> 
<dd>This extra enables you to beam away to a random location. You must be in the center of a block to activate it. Use the special key to teleport.</dd> 
<dt><b>Airpump <i>(clouds in sky blue frame)</i></b></dt> 
<dd>This extra enables you to blow away (not to blast away) bombs within a range of 2 fields. It also works when your are trapped between two bombs. Use the special key to activate it.</dd> 
<dt><b>Napalm Bombs <i>(burning bombs in orange red frame)</i></b></dt> 
<dd>This extra allows you to drop a high powered napalm bomb using the special key. This bomb has a much larger explosion than normal, and is bigger if you have more Flames. If the bomb is struck with an explosion, it will explode as a normal bomb. For the large explosion to occur, it must explode on its own.</dd> 
<dt><b>Firecrackers <i>(firecrackers in orange frame)</i></b></dt> 
<dd>This extra allows you to drop firecracker bombs with the special key. Firecracker bombs set off a series of explosions that can clear away a small area. One in ten firecracker bombs is high powered and clears away a much larger area. There is no way to tell if a firecracker is high powered or not until it explodes. Unlike napalm bombs there is no way to stop the firecracker explosion, although it is blocked by walls and other solid objects.</dd> 
<dt><b>Pyro bombs <i>(firecrackers in orange frame)</i></b></dt> 
<dd>This extra allows you to drop pyro bombs with the special key. Pyro bombs explode with a series of small explosions that dance around the level. These explosions are blocked by walls and other bombs but are able to travel through corridors with ease. They explode randomly and cannot be controlled. Pyro bombs have the same range irrespective of how many flame extras you have. Even if the bomb is struck with an explosion it will still explode as pyro bomb.</dd> 
<dt><b>Junkie Virus <i>(syringe in yellow green frame)</i></b></dt> 
<dd>This extra infects you with the junkie virus. Whilst you have the junkie virus you are randomly infected with illnesses (as if you were picking up skulls). You MUST touch other players to pass on the illness within a certain time limit or you will lose a life. Any touched players are given the junkie virus as well. There is currently no way to get rid of the junkie virus (but look for a rehabilitation centre in the next release). :)</dd> 
<dt><b>Poison <i>(black skull in steel blue frame)</i><i></i></b></dt> 
<dd>This extra?! cost you one of your lives. So avoid to step on it. At least if you are not currently invincible.</dd> 
<dt><b>Spinner <i>(looks like normal floor)</i><i></i></b></dt> 
<dd>When picking up this extra you will be stunned for some time. Your opponents might want to blast you while you are spinning.</dd> 
<dt><b>Speed <i>(moving head in light blue frame)</i><i></i></b></dt> 
<dd>This extra enables you too run twice as fast as normal. Try to overtake other players and catch them between bombs.</dd> 
<dt><b>Mayhem <i>(moving head and bomb in blue frame)</i><i></i></b></dt> 
<dd>This extra gives you speed and kicking. Make the best of it.</dd> 
<dt><b>Holy Grail <i>(a grail with blue light in white frame)</i><i></i></b></dt> 
<dd>This extras transfers life energy to you from your opponents. Be sure you are the one to get there first.</dd> 
<dt><b>Life <i>(head and first aid kit in red frame)</i></b></dt> 
<dd>This extra increases your number of lives by one. Comes in handy while in &quot;hot&quot; environments.</dd> 
<dt><b>Random <i>(question mark in light blue frame)</i><i></i></b></dt> 
<dd>Picking up this extra will give you one of the following extras: <i>Speed</i>,<i> Poison</i>,<i> Invincibility</i>,<i> Spinner</i>,<i> Air Pump</i> or <i>Life</i>. Avoid it if you have only one life left.</dd> 
<dt><b>Cloak <i>(vanishing player in violet frame)</i><i></i></b></dt> 
<dd>This extras allows you to cloak yourself using the special key. You become invisible for all other players. The extras wears out after a certain time of use.</dd> 
<dt><b>Morph <i>(bomb with eyes in green frame)</i><i></i></b></dt> 
<dd>Get this extra to morph into a bomb with the special key. You still move as a bomb although you cannot alter course while on the run. You cannot be harmed by explosions while you are a bomb. Beware not to be kicked in the wall while the level shrinks.</dd>
</dl>

 <h2>GAME RESOURCES</h2>
<p>These resources define the rest of the game setup of xblast. They will be taken from the following sources (in the given order):</p>
<dl> 
<dt><b>1.</b></dt> 
<dd>internal defaults</dd> 
<dt><b>2.</b></dt> 
<dd>the directory &quot;~/.xblast_tnt&quot;</dd>
</dl>

 <h2>DISPLAY RESOURCES</h2>
<p>These resources are read separately for each display used in xblast. They are read only from the following sources (in the given order):</p>
<dl> 
<dt><b>1.</b></dt> 
<dd>internal defaults</dd> 
<dt><b>2.</b></dt> 
<dd>the directory &quot;~/.xblast_tnt&quot;</dd> 
<dt><b>3.</b></dt> 
<dd>the server resources of the default display (can be set using <i>xrdb</i>).</dd>
</dl>

 <h2>BUGS</h2>
<p>If you found one go to the web site and tell us.</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1993-2005, Oliver Vogel.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public Licences as published by the Free Software Foundation; either version 2; or (at your option) any later version</p>
<p>This program is distributed in the hope that it will be entertaining, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc. 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>

 <h2>AUTHORS</h2>
<dl> 
<dt>Oliver Vogel <i>(Main Author)</i></dt> 
<dd>vogel@ikp.uni-koeln.de</dd> 
<dt>Garth Denley <i>(Coauthor)</i></dt> 
<dd>g0denley@teaching.cs.adelaide.edu.au</dd> 
<dt>Norbert Nicolay <i>(Linux Sound Support, optional)</i></dt> 
<dd>nicolay@ikp.uni-koeln.de</dd> 
<dt>Koen (central, SMPF, teammode on TNT, bugcatcher)</dt> 
 
<dt>EPFL</dt> 
 
<dt>Belgium Guys</dt> 
 
<dt>Skywalker (epfl port, laola, some game functions, user friendliness, Shapes)</dt> 
 
<dt>Kruno Sever (Major network review, Chat, bugcatcher)</dt> 

</dl>

 <h2>CONTRIBUTORS</h2>
<p>Xavier Caron - x-caron@es2.fr <br/> Chris Doherty - cpdohert@teaching.cs.adelaide.edu.au <br/> Patrick Durish - dri@eup.siemens-albis.ch <br/> Keith Gillow - ...@... <br/> Rob Hite - hite@tellabs.com <br/> Christophe Kalt - kalt@hugo.int-evry.fr <br/> Joachim Kaltz - kaltz@essi.fr <br/> Laurent Marsan - mbaye@univ-mlv.fr <br/> Pierre Ramet - ramet@labri.u-bordeaux.fr <br/> Mike Schneider - schneid@tellabs.com <br/> Mark Shepherd - ...@... <br/> Rob, Simon and Tristan - ...@... <br/> Xbresse <br/> Rhonda D'Vine <br/> Rado <br/> Ifi <br/> Bombenfutter <br/> Galatius <br/> Garth Denley <br/> Stephan Natschlaeger <br/> Amilhastre <br/> Fouf <br/> ALu <br/> Larsl <br/> Stefan Stiasny</p>
