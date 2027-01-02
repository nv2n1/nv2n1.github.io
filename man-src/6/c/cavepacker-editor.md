---
title: "cavepacker-editor(6)"
name: "cavepacker-editor"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cavepacker-editor/"
description: "cavepacker – Sokoban game"
---

<p>cavepacker – Sokoban game</p>
 <h2>SYNOPSIS</h2>
<pre><code>cavepacker [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>cavepacker</b> CavePacker is a sokoban game. Keep your cave tidy. To do this, make sure that all the spread packages are put onto their targets. You can only push, pulling is not allowed.</p>
<p>You get higher ratings for lesser moves you need. The first few maps might be easy to solve - but the more you progress in the game, the harder the maps will be.</p>
<p>There is also a multiplayer mode available.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b></dt> 
<dd>Start the server for the game (headless mode).</dd> 
<dt><b>-set &lt;varname&gt; &lt;value&gt;</b></dt> 
<dd>Change the value of a config variable.  </dd>
</dl> <h2>CONSOLE COMMANDS</h2>
<p>Open the in-game console with SHIFT+ESC. Just type a config variable name there to get the current value. The console commands can also be triggered from the commandline by just putting a <b>-</b> in front of it.</p>
<dl> 
<dt><b>-loglevel &lt;LEVEL&gt;</b></dt> 
<dd>Possible level values are: TRACE, DEBUG, INFO, WARN, ERROR  </dd>
</dl> <h2>CONFIG VARIABLES</h2>
<p>These variables can be modified by using the <b>-set</b> command - or by providing default values for some of them in the config.lua file in the asset directory. You can override any file by putting it into the same subdir as in your installation folder into ~/.local/share/cavepacker</p>
<dl> 
<dt><b>alreadyrated</b></dt> 
 
<dt><b>blue</b></dt> 
 
<dt><b>debug</b></dt> 
 
<dt><b>debugSleep</b></dt> 
 
<dt><b>debugentity</b></dt> 
 
<dt><b>debugui</b></dt> 
 
<dt><b>editor-lastmap</b></dt> 
 
<dt><b>forcefingercontrol</b></dt> 
 
<dt><b>fpslimit</b></dt> 
 
<dt><b>frontend</b></dt> 
<dd>Change the rendering frontend that is used by the game. Possible values are: sdl, opengl and opengles2  </dd> 
<dt><b>fullscreen</b></dt> 
<dd>Set to false to start in windowed mode - also see <b>width</b> and <b>height</b> vars.</dd> 
<dt><b>gamecontroller</b></dt> 
 
<dt><b>gamecontrollertriggeraxis</b></dt> 
 
<dt><b>googleplaystate</b></dt> 
 
<dt><b>grabmouse</b></dt> 
 
<dt><b>green</b></dt> 
 
<dt><b>height</b></dt> 
<dd>-1 will pick the desktop height</dd> 
<dt><b>language</b></dt> 
 
<dt><b>launchcount</b></dt> 
 
<dt><b>maxzoom</b></dt> 
 
<dt><b>minzoom</b></dt> 
 
<dt><b>mode</b></dt> 
 
<dt><b>mousespeed</b></dt> 
 
<dt><b>musicvolume</b></dt> 
 
<dt><b>name</b></dt> 
<dd>The user name that is used in multiplayer games</dd> 
<dt><b>ncurses</b></dt> 
<dd>If you start in headless mode via <b>-server</b> you can disable the ncurses interface by setting this to false</dd> 
<dt><b>network</b></dt> 
 
<dt><b>particles</b></dt> 
 
<dt><b>persister</b></dt> 
 
<dt><b>port</b></dt> 
 
<dt><b>red</b></dt> 
 
<dt><b>renderer</b></dt> 
<dd>If you have <b>frontend</b> set to sdl, you can change the renderer that sdl is using. Refer to the SDL documentation for a list of valid options here.</dd> 
<dt><b>rendertotexture</b></dt> 
 
<dt><b>servername</b></dt> 
 
<dt><b>showcursor</b></dt> 
 
<dt><b>showfps</b></dt> 
 
<dt><b>solvestepmillis</b></dt> 
 
<dt><b>sound</b></dt> 
 
<dt><b>soundengine</b></dt> 
 
<dt><b>testpayment</b></dt> 
 
<dt><b>testscreenpadding</b></dt> 
 
<dt><b>texturesize</b></dt> 
 
<dt><b>volume</b></dt> 
 
<dt><b>vsync</b></dt> 
 
<dt><b>width</b></dt> 
<dd>-1 will pick the desktop width  </dd>
</dl> <h2>HOMEPAGE</h2>
<p>http://www.caveproductions.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2016 by Martin Gerhardy. Source code licensed under GPL3 - assets under CC-BY-SA 3.0.</p>
