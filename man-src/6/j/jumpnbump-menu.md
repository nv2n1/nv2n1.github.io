---
title: "jumpnbump-menu(6)"
name: "jumpnbump-menu"
section: "6"
letter: "j"
url: "/docs/linux/man/6-jumpnbump-menu/"
description: "jumpnbump – Cute multiplayer platform game with bunnies"
---

<p>jumpnbump – Cute multiplayer platform game with bunnies</p> <h2>SYNOPSIS</h2>
<pre><code>jumpnbump [-dat level_path] [-server clients_number] [-connect hostname] [-player number] [-fullscreen] [-nosound] [-musicnosound] [-nogore] [-noflies] [-mirror] [-scaleup] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>You, as a bunny, have to jump on your opponents to make them explode. It's a true multiplayer game, you can't play this alone. It has network support.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-dat <i>level_path</i></dt> 
<dd>Load <i>level_path</i> (<i>.dat</i> file) and use it as the level for this game.</dd> 
<dt>-server <i>clients_number</i></dt> 
<dd>Start as a server waiting on port TCP 11111 and wait for <i>client_numbers</i> clients to connect before starting the game.</dd> 
<dt>-connect <i>hostname</i></dt> 
<dd>Connect (using IP network) to remote server <i>hostname</i>.</dd> 
<dt>-player <i>number</i></dt> 
<dd>Set the main player to <i>number</i>. Needed for networking.</dd> 
<dt>-fullscreen</dt> 
<dd>Run Jump 'n Bump in fullscreen mode.</dd> 
<dt>-nosound</dt> 
<dd>Run Jump 'n Bump without sound.</dd> 
<dt>-musicnosound</dt> 
<dd>Run Jump 'n Bump with music but no sound effects.</dd> 
<dt>-nogore</dt> 
<dd>Play without blood, familymode.</dd> 
<dt>-noflies</dt> 
<dd>Disable flies.</dd> 
<dt>-mirror</dt> 
<dd>Play with mirrored level.</dd> 
<dt>-scaleup</dt> 
<dd>Play with doublesize resolution (800x512).</dd> 
<dt>-h</dt> 
<dd>Print help.</dd> 
<dt>-v</dt> 
<dd>Print version, compile time and if network code is compiled in.</dd>
</dl> <h2>USAGE</h2>
<p>The goal of the game is to jump on the other players. Each rabbit has three control keys.</p>
<dl> 
<dt>Player 1 (Dott)</dt> 
<dd>Left - Left <br/> Right - Right <br/> Jump - Up</dd> 
<dt>Player 2 (Jiffy)</dt> 
<dd>Left - A <br/> Right - D <br/> Jump - W</dd> 
<dt>Player 3 (Fizz)</dt> 
<dd>Left - J <br/> Right - L <br/> Jump - I</dd> 
<dt>Player 4 (Mijji)</dt> 
<dd>Left - Keypad 4 <br/> Right - Keypad 5 <br/> Jump - Keypad 8</dd> 
<dt>In the game</dt> 
<dd>Turn on/off computer play (AI) of bunny 1 - 1 <br/> Turn on/off computer play (AI) of bunny 2 - 2 <br/> Turn on/off computer play (AI) of bunny 3 - 3 <br/> Turn on/off computer play (AI) of bunny 4 - 4</dd>
</dl> <h2>SECRET CODES</h2>
<p>You can type these while in the game <br/> jetpack - you can fly <br/> pogostick - the bunnies keep jumping <br/> bunniesinspace - gravity is lower, you can jump higher <br/> lordoftheflies - the flies are attracted <br/> bloodisthickerthanwater - water turns to blood</p> <h2>LEVELS</h2>
<p>There are two programs to help you make your own levels: jnbpack and jnbunpack.</p>
<p>jnbpack -o /tmp/newlevel.dat &lt;file1&gt; &lt;file2&gt; &lt;file3&gt; etc</p>
<p>or you can just put all the files in a dir, cd to that dir and do</p>
<p>jnbpack -o /tmp/newlevel.dat *</p>
<p>and it will put all the files in the current dir inside the packfile. Don't try things like jnbpack -o stuff.dat ../file.c because it will add &quot;../file.c&quot; as the filename in the packfile, which won't work.</p>
<p>jnbunpack level.dat <br/> will unpack it in the current directory.</p>
<p>With gobpack you can convert .gob files (which are sprites, described in gob.txt) into .pcx files which you can edit with gimp for example, then convert back to a .gob and use it in your own level.</p>
<p>gobpack -u font menu.pcx</p>
<p>will unpack font.gob using the color palette from menu.pcx and write the files font.pcx font.txt. The other gob files should use level.pcx for the correct palette.</p>
<p>gobpack font</p>
<p>will generate font.gob from font.pcx and the specifications in font.txt. The .pcx files should be resaved with another program, as they are not packed and are thus very large.</p> <h2>AUTHORS</h2>
<p>Jump 'n Bump is originally a DOS game by Brainchild Design, authored by Matthias Brynervall (code), Andreas Brynervall (graphics), Martin Magnusson (graphics), and Anders Nilsson (music). It was open sourced under the GPL license.</p>
<p>The game was ported to Linux using SDL by Chuck Mason, and since then received contributions from multiple people. See the AUTHORS file provided with the game's documentation for details.</p>
<p>This SDL2 port of Jump 'n Bump is maintained by the Libre Games community.</p>
