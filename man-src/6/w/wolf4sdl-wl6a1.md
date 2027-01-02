---
title: "wolf4sdl-wl6a1(6)"
name: "wolf4sdl-wl6a1"
section: "6"
letter: "w"
url: "/docs/linux/man/6-wolf4sdl-wl6a1/"
description: "wolf4sdl – An open-source port of id Software's classic first-person shooter"
---

<p>wolf4sdl – An open-source port of id Software's classic first-person shooter</p>
 <h2>SYNOPSIS</h2>
<p>wolf4sdl [options]</p><p>wolf4sdl-wl6 [options]</p><p>wolf4sdl-wl6a [options]</p><p>wolf4sdl-wl6a1 [options]</p><p>wolf4sdl-wl1 [options]</p><p>wolf4sdl-sod [options]</p><p>wolf4sdl-sdm [options]</p><h2>DESCRIPTION</h2>
<p><b>Wolf4SDL</b> is an open-source port of id Software's classic first-person shooter <b>Wolfenstein 3D</b> to the cross-plattform multimedia library <b>Simple DirectMedia Layer (SDL)</b> (http://www.libsdl.org). It is meant to keep the original feel while taking advantage of some improvements.</p>
<p>The <b>wolf4sdl-wl6,</b> <b>wolf4sdl-wl6a,</b> <b>wolf4sdl-wl6a1,</b> <b>wolf4sdl-wl1,</b> <b>wolf4sdl-sod</b> and <b>wolf4sdl-sdm</b> binaries start the <b>Wolf3d Full v1.4 GT/ID/Activision,</b> <b>Wolf3d Full v1.4 Apogee (with ReadThis),</b> <b>Wolf3d Full v1.1 Apogee (with ReadThis),</b> <b>Wolf3d Shareware v1.4,</b> <b>Spear of Destiny Full and Mission Disks</b> and <b>Spear of Destiny Demo</b> games, respectively. The <b>wolf4sdl</b> wrapper script automatically runs the engine that fits to the data files found in <b>/usr/share/games/wolf3d</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>This help page</dd> 
<dt><b>--tedlevel</b> &lt;level&gt;</dt> 
<dd>Starts the game in the given level</dd> 
<dt><b>--baby</b></dt> 
<dd>Sets the difficulty to baby for tedlevel</dd> 
<dt><b>--easy</b></dt> 
<dd>Sets the difficulty to easy for tedlevel</dd> 
<dt><b>--normal</b></dt> 
<dd>Sets the difficulty to normal for tedlevel</dd> 
<dt><b>--hard</b></dt> 
<dd>Sets the difficulty to hard for tedlevel</dd> 
<dt><b>--nowait</b></dt> 
<dd>Skips intro screens</dd> 
<dt><b>--windowed</b></dt> 
<dd>Starts the game in a window</dd> 
<dt><b>--shading</b></dt> 
<dd>Enables shading support</dd> 
<dt><b>--res</b> &lt;width&gt; &lt;height&gt;</dt> 
<dd>Sets the screen resolution (must be multiple of 320x200)</dd> 
<dt><b>--resf</b> &lt;w&gt; &lt;h&gt;</dt> 
<dd>Sets any screen resolution &gt;= 320x200 (which may result in graphic errors)</dd> 
<dt><b>--bits</b> &lt;b&gt;</dt> 
<dd>Sets the screen color depth (use this when you have palette/fading problems allowed: 8, 16, 24, 32, default: &quot;best&quot; depth)</dd> 
<dt><b>--joystick</b> &lt;index&gt;</dt> 
<dd>Use the index-th joystick if available (-1 to disable joystick, default: 0)</dd> 
<dt><b>--joystickhat</b> &lt;index&gt;</dt> 
<dd>Enables movement with the given coolie hat</dd> 
<dt><b>--samplerate</b> &lt;rate&gt;</dt> 
<dd>Sets the sound sample rate (given in Hz, default: 44100)</dd> 
<dt><b>--audiobuffer</b> &lt;size&gt;</dt> 
<dd>Sets the size of the audio buffer (-&gt; sound latency) (given in bytes, default: 2048 / (44100 / samplerate))</dd> 
<dt><b>--ignorenumchunks</b></dt> 
<dd>Ignores the number of chunks in VGAHEAD.* (may be useful for some broken mods)  </dd>
</dl> <h2>AUTHORS</h2>
<p>Wolf4SDL v1.6 ($Revision: 232 $)</p>
<p>Ported by Chaos-Software (http://www.chaos-software.de.vu)</p>
<p>Original Wolfenstein 3D by id Software</p>
<p>This manual page was written by Fabian Greffrath &lt;fabian@debian.org&gt; for the Debian project (but may be used by others).</p>
