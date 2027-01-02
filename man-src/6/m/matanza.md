---
title: "matanza(6)"
name: "matanza"
section: "6"
letter: "m"
url: "/docs/linux/man/6-matanza/"
description: "matanza – space war multiuser ascii game"
---

<p>matanza – space war multiuser ascii game</p> <h2>SYNOPSIS</h2>
<pre><code>matanza [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Matanza is a multiplayer game. In it, every player controls a ship cruising in space, aiming to destroy the other players (and, eventually, ships controlled by the computer). You connect to the server using a telnet client.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>The first thing you must do is connect to the server.</dt> 
<dd>You must connect to the TCP port `7993' (unless you specified a different port when you ran the server) of the host running the server.</dd> 
<dt>I won't tell you how to do this, Luke.</dt> 

</dl>
<p>Umm.</p>
<p>Don't look at me like that!</p>
<dl> 
<dt>Ok, you win.</dt> 
<dd>It's probably 'telnet localhost 7993'.</dd>
</dl>
<p>Once connected, you'll see some nice (c'mon give us some credits) introduction.</p>
<dl> 
<dt>You must hit &lt;RET&gt; (that's &lt;Enter&gt;) to go to the game's main screen.</dt> 
 
<dt>At the main screen, you must enter your name.</dt> 
<dd>That's right, it can't have more than 8 letters. Oh, and it can not begin with a number. Enter your name and hit &lt;RET&gt; a few times.</dd>
</dl>
<p>If you are in Windows' stupid telnet client, the widgets there will look awful. No colors or anything. We are going to fix that eventually, but... well, you'll have to learn to live with that for the moment. I'm sure you can, Luke. After all, you could stand it when that stupid kid at school used to beat you, remember?</p>
<dl> 
<dt>But back to our game, you'll see a ship in the middle of screen.</dt> 
<dd>Yes, I said ship. Okay, I know it looks more like fire effects than a ship, but with a couple of practice it's going to look better. You just need to train your self to recognize it.</dd>
</dl>
<p>Or you could think of it as a big moth and of the bullets as moth-spit and the goal of this game would be to cover your enemies in your spit.</p>
<dl> 
<dt>Now, that thing in the middle of the screen is YOUR ship.</dt> 
<dd>To control it you can use the following keys:</dd> 
<dt><b>`h' and `l'</b></dt> 
<dd><b>Make the ship rotate.</b> If you are wondering why I used `h' and `l', get a life (in other words, learn to use Vi). It's a matter of style. Actually, I got so many complaints from lukes like you that I added support for arrow keys.</dd> 
<dt><b>`+' and `-'</b></dt> 
<dd>These allow you to <b>zoom in and out.</b></dd> 
<dt><b>`j' and `k'</b></dt> 
<dd><b>Accelerate the ship.</b> Yes, it can move! Yes, at different speeds! Okay, `j' may not work (see --brake and --fly-back). More on that latter. Again, arrows key works as well.</dd>
</dl><dl> 
<dt><b>` ' (that's space, dude)</b></dt> 
<dd><b>Shot.</b> Yay! Bullets! Or (depending on your point of view) Moth-Spit! Sorry, dude, the telnet protocol doesn't support sound so there's no BZZZING when you shot.</dd>
</dl><dl> 
<dt><b>`b'</b></dt> 
<dd><b>Shot bullets backwards.</b> Sometimes this doesn't work. More on that in section 6.</dd> 
<dt><b>`m'</b></dt> 
<dd>Do you see two little imperfections on your ship's wings? Those are the <b>MISSILES.</b> Yoy can <b>shot them with `m'.</b> They do a lot more damage than the bullets, but you have only two, so be careful.</dd>
</dl><dl> 
<dt><b>`n'</b></dt> 
<dd>You can also shot SMALLER missiles. You have ten of these.</dd> 
<dt><b>&lt;Ret&gt;</b></dt> 
<dd>If you hit &lt;Ret&gt;, you'll be able to write a message to send it to all the other players. That's correct, you can use Matanza as a full featured chat and all. You could even have net.sex using it, but don't even get me started on the subject.</dd>
</dl><dl> 
<dt><b>`z'</b></dt> 
<dd>Shows you stats about the game.</dd>
</dl><dl> 
<dt><b>`c'</b></dt> 
<dd>Removes the last message from the list of messages.</dd>
</dl><dl> 
<dt><b>`C'</b></dt> 
<dd>Cleans the list of messages.</dd>
</dl><dl> 
<dt><b>`s'</b></dt> 
<dd>Swaps the position of the list of messages.</dd>
</dl><dl> 
<dt><b>`p'</b></dt> 
<dd>Pauses the game.</dd>
</dl><dl> 
<dt><b>`v'</b></dt> 
<dd>Toggles whether or not you see the messages. Sometimes you'll want to disable them.</dd> 
<dt><b>`i'</b></dt> 
<dd>Make your ship invisible! But beware, you may only make it invisible for a short period of time, after that it becomes visible again and you can't become invisible anymore.</dd>
</dl><dl> 
<dt><b>`q'</b></dt> 
<dd>Quit the game.</dd>
</dl><dl> 
<dt>The following is a list of important command line arguments; this was last</dt> 
<dd>updated for version 0.12, though some are still missing.</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>This shows the list of command line arguments and exits.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Use this to know the version of the server.</dd>
</dl><dl> 
<dt><b>--max-players=NUM</b></dt> 
<dd>If you want to make it so the server will allow at most NUM players to enter the world at any given moment, use this option.</dd>
</dl><dl> 
<dt><b>--bold</b></dt> 
<dd>This instructs the server to use bold characters when rendering images to ASCII art. It improves the quality of the rendering (as of version 0.9 it still has some bugs).</dd>
</dl><dl> 
<dt><b>--imgwidth=NUM</b></dt> 
<dd>This changes the default image width (for the zoom). The default is 320.</dd>
</dl><dl> 
<dt><b>--health=NUM</b></dt> 
<dd>Use this option to set the maximum damage a ship can take before it is destroyed. It defaults to 1000.</dd>
</dl><dl> 
<dt><b>--mapsize-x=NUM --mapsize-y=NUM</b></dt> 
<dd>These options allow you to change the map size. If you make it smaller, players will come across each other more often. On the other hand, if you plan to have a lot of players, you might want to increase the size. The default is 1200 x 1000.</dd>
</dl><dl> 
<dt><b>--lives=NUM</b></dt> 
<dd>With this option you can change the number of lives each player (or team: see --no-share) gets at startup.</dd>
</dl><dl> 
<dt><b>--angles=NUM</b></dt> 
<dd>During its initialization, Matanza calculates rotations for all its images (ships, missiles, asteroids, etc.). It uses 64 different angles by default. You may change this number to increase its quality or decrease its memory consumption.</dd>
</dl><dl> 
<dt><b>--no-chat</b></dt> 
<dd>If you use this option, you will disallow the chat feature. The only reason I can think why someone would want to do that would be to keep newbies from entering the chat buffer and becoming unable to control their ships. Or perhaps to make some team games more exciting by preventing the players to exchange information (though I know it would be very easy to cheat).</dd>
</dl><dl> 
<dt><b>--team=STR</b></dt> 
<dd>If you want to play in teams mode, you will use this option once for every team, specifying its name. Before joining the game, all players must select the team they will play in.</dd>
</dl><dl> 
<dt><b>--password[=STR]</b></dt> 
<dd>You can instruct the server to only accept players who know the password. This might be good for some tournaments.</dd>
</dl><dl> 
<dt><b>--teams-safe</b></dt> 
<dd>This option is only meaningful in teams mode. By default, bullets from a given player hurt everyone, not only players from the other teams. This option changes that behaviour and makes it so bullets from a given player won't hurt players in the same team.</dd>
</dl><dl> 
<dt><b>--no-share</b></dt> 
<dd>This option is only meaningful in teams mode. By default, all the teams have a pool of lives; when a player dies, he comes back to play and the team has one life less. When this option is specified, the lives are no longer shared so each player has its own pool of lives.</dd>
</dl><dl> 
<dt><b>--ang-speed-max=NUM</b></dt> 
<dd>Maximum angular speed for ships (try 0)</dd>
</dl><dl> 
<dt><b>--fly-back</b></dt> 
<dd>If this option is specified, players will be acelerate backwards.</dd>
</dl><dl> 
<dt><b>--brake</b></dt> 
<dd>Players will be able to brake using `j' (or the down arrow).</dd>
</dl><dl> 
<dt><b>--air</b></dt> 
<dd>Ships' speed depend on their direction.  </dd>
</dl><dl> 
<dt><b>--speed-max=NUM</b></dt> 
<dd>Set the maximum speed for the ships to NUM. A value of 0 makes this unlimited.</dd>
</dl><dl> 
<dt><b>--asteroids=NUM</b></dt> 
<dd>With this option you can specify how many asteroids you want at a given moment. If you use `0', you will disable this feature and the memory requirements will decrease.</dd>
</dl><dl> 
<dt><b>--limits</b></dt> 
<dd>Give the world limits; make it end</dd>
</dl><dl> 
<dt><b>--no-radar</b></dt> 
<dd>When enemy is away, don't show the direction</dd> 
<dt><b>--invisible=NUM</b></dt> 
<dd>Allow players to become invisible for NUM rounds</dd>
</dl><dl> 
<dt><b>--ppc=NUM</b></dt> 
<dd>PPC stands for Players Per Connection. With this option, you will be able to set the number of ships each connection will have. For the moment, the only supported values are 1 and 2. The keyboard bindings change and those for a value of 2 are not yet documented.</dd>
</dl><dl> 
<dt><b>--bg=PATH</b></dt> 
<dd>PATH should be the path to a JPEG file. Matanza will load the information in the file and use it as the background, rather than showing the dots. This will only work if libjpeg was installed when you compiled Matanza.</dd>
</dl><dl> 
<dt><b>--mapsize-img</b></dt> 
<dd>This option will be ignored unless `--bg' is also used. It tells Matanza to set the map's size to be the width and height of the background image. When used, the options `-x' and `-y' are ignored.</dd>
</dl><dl> 
<dt><b>--ship-img=FILE</b></dt> 
<dd>Through this option you can specify a file name for Matanza to load the images for the ships from it. The format for the file is very simple, consult ship.txt for more details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please read the extensive README file for more documentation.</p>
<p><a href="/docs/linux/man/1-telnet/">telnet</a>(1)</p> <h2>BUGS</h2>
<p>Alejandro Forero Cuervo &lt;alejo@bachue.com&gt;</p>
