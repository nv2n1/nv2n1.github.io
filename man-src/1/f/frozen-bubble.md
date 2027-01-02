---
title: "frozen-bubble(1)"
name: "frozen-bubble"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frozen-bubble/"
description: "frozen-bubble – arcade/reflex game"
---

<p>frozen-bubble – arcade/reflex game</p> <h2>SYNOPSIS</h2>
<pre><code>    frozen-bubble [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Frozen-Bubble</b> game is a free software implementation of a popular arcade/reflex game. The game mainly consists of firing randomly chosen bubbles across the board. If the shoot ends up having a clump of at least 3 bubbles of the same color, they all pop. If some bubbles were sticked only on the popping clump, they fall. In 1-player mode, the goal is to pop all the bubbles on the board as quickly as possible. In 2-players or network mode, you have to get your opponent to &quot;die&quot; before you.</p> <h2>CONTROL</h2>
<p>The default controlling mechanism is through the keyboard, but you can play with a joystick or a joypad if it is supported by the system (use the commandline option <b>-ji</b> to make sure frozen-bubble detected your joysticks). A key (or a joystick direction or button) is needed for moving the aim to the left, moving the aim to the right, center, and fire.</p> <h2>1-PLAYER GAME</h2>
<p>In single player mode, as a beginner the best training is to choose <b>Play Default Levelset</b>, which lets you run through 100 levels of an increasing difficulty. Pop all the bubbles of each level to advance to the next level.</p>
<p>If you want to train for multiplayer, choose <b>Multiplayer</b> <b>Training</b> which reproduces the conditions of 2-player or network mode; the only difference is that created malus bubbles are counted in your score, and you must get the highest score you can in 2 minutes.</p> <h2>2-PLAYERS GAME</h2>
<p>In 2-players mode, you can play against a friend (or a foe, actually) on the same computer. The board is populated with random bubbles, and your goal is to make big clumps to send malus bubbles to your opponent.</p> <h2>NETWORK GAME</h2>
<p>If your computer has networking, you can choose LAN GAME to play games against others on your local network (up to 5 players). Frozen-Bubble will look for a game server on the local network with a UDP broadcast, connect to it if found, or start a new game server if not found.</p>
<p>If your computer is connected to Internet, you can choose NET GAME to play against others on Earth (or beyond?). Frozen-Bubble will retrieve the server list from the master server and propose you to choose between available servers. The flag in front of a server indicates the preferred language for chatting with others before the game is started. The ping is the roundtrip when talking with the server, choose a low ping when possible.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>show command-line options summary</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>start the game in fullscreen mode</dd> 
<dt><b>--no-fullscreen</b></dt> 
<dd>don't start the game in fullscreen mode</dd> 
<dt><b>--no-sound</b></dt> 
<dd>disable music and sound effects</dd> 
<dt><b>--no-music</b></dt> 
<dd>disable music (but not sound effects)</dd> 
<dt><b>--no-sfx</b></dt> 
<dd>disable sound effects (but not music)</dd> 
<dt><b>--playlist</b> <i>directory</i></dt> 
<dd>use all files of the given directory as music files and play them</dd> 
<dt><b>--playlist</b> <i>file</i></dt> 
<dd>use all files listed in the given file as music files and play them</dd> 
<dt><b>--slow-machine</b></dt> 
<dd>use this option if <b>frozen-bubble</b> runs too slowly on your machine (disables a few animations)</dd> 
<dt><b>--very-slow-machine</b></dt> 
<dd>same as before, if it is not enough (disables all that can be disabled)</dd> 
<dt><b>--solo</b></dt> 
<dd>directly start solo (1p) game, with random levels</dd> 
<dt><b>--direct</b></dt> 
<dd>directly start 2p game (don't display menu)</dd> 
<dt><b>--gameserver</b> <i>host[:port]</i></dt> 
<dd>directly start NET/LAN game connecting to this game server (if port is omitted, default port is used)</dd> 
<dt><b>--chain-reaction</b></dt> 
<dd>enable chain-reaction</dd> 
<dt><b>--level</b> <i>number</i></dt> 
<dd>start directly the game, at level <i>number</i></dd> 
<dt><b>--colour-blind</b></dt> 
<dd>use special bubbles for colourblind people</dd> 
<dt><b>--no-time-limit</b></dt> 
<dd>disable time limit for shooting (e.g. kids mode)</dd> 
<dt><b>--player-malus</b> <i>number</i></dt> 
<dd>add <i>number</i> malus to the left player (can be negative - doesn't work in network mode)</dd> 
<dt><b>--mp-training-difficulty</b> <i>number</i></dt> 
<dd>set the average duration between receiving malus bubbles in 1 player multiplayer training (default 30 (= every 30 seconds on average), the lower the harder)</dd> 
<dt><b>--joysticks-info</b></dt> 
<dd>print information about detected joystick(s) on startup (if Frozen-Bubble doesn't see your joysticks/joypads, try loading the joydev module with <b>modprobe joydev</b> as root, then retry)</dd> 
<dt><b>--no-echo</b></dt> 
<dd>when sound is enabled, disable echoing each typed character with a typewriter sound (it may get on your nerves)</dd> 
<dt><b>--my-nick</b> <i>nick</i></dt> 
<dd>for NET/LAN games, use this nick instead of username (max 10 chars, ASCII alphanumeric plus dash and underscore only) - notice that the /nick command is also available when connected to a server to set your nick</dd> 
<dt><b>--private</b></dt> 
<dd>after connecting to a server for a NET game, don't use http://hostip.info/ to retrieve your geographical position to send it to other players</dd> 
<dt><b>--record</b> <i>directory</i></dt> 
<dd>specify the recording directory (normally, records are saved in the directory '.frozen-bubble/records' down your home directory)</dd> 
<dt><b>--auto-record</b></dt> 
<dd>automatically record all applicable games (normally, a record is triggered by hitting the Print Screen key during a game)</dd> 
<dt><b>--comment</b> <i>'...'</i></dt> 
<dd>add the comment enclosed between simple quotes to records (must not contain anything else than ASCII), it will be shown on console when playing back the record later</dd> 
<dt><b>--replay</b> <i>record_file|URL</i></dt> 
<dd>playback the specified record file</dd> 
<dt><b>--save-frames</b> <i>directory</i></dt> 
<dd>specify a directory where all (game) frames will be recorded; as the game is slowed down, can only be used with --replay; warning, output is huge as 50 frames of each 900 KB are saved per second (e.g. 43 MB per second); a typical use case is then to build a video out of the frames with e.g. this kind of command:  <pre>    mencoder mf:///tmp/fbframes/frame* -mf fps=50 -o /tmp/output.avi -ovc lavc -lavcopts vcodec=mpeg4
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Guillaume Cottenceau. This manual page was originally written by Josselin Mouette &lt;josselin.mouette at ens-lyon.org&gt;.</p>
<p>Visit official homepage: &lt;http://www.frozen-bubble.org/&gt;</p> <h2>SEE ALSO</h2>
<p>frozen-bubble-editor</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2010 The Frozen-Bubble Team.</p>
<p>This is Free Software; this software is licensed under the GPL version 2, as published by the Free Software Foundation. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
