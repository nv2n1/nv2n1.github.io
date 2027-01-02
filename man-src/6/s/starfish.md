---
title: "starfish(6)"
name: "starfish"
section: "6"
letter: "s"
url: "/docs/linux/man/6-starfish/"
description: "starfish – radially-symmetric throbbing colormap-hacking graphics demo"
---

<p>starfish – radially-symmetric throbbing colormap-hacking graphics demo</p> <h2>SYNOPSIS</h2>
<pre><code>starfish [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay usecs] [--delay2 secs] [--thickness pixels] [--rotation degrees] [--duration seconds] [--colors int] [--blob] [--no-blob] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>starfish</i> program draws radially symmetric objects, which expand, contract, rotate, and turn inside out. It uses these shapes to lay down a field of smooth colors, and then rotates the colormap.</p> <h2>OPTIONS</h2>
<p><i>starfish</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10000, or about 1/100th second.</dd> 
<dt><b>--thickness <i>pixels</i></b></dt> 
<dd>How wide each color band should be. Default 0, meaning random (the chosen value will be between 0 and 15.)</dd> 
<dt><b>--rotation <i>degrees</i></b></dt> 
<dd>How quickly the objects should rotate at each step. Default 0, meaning random (the chosen value will be between 0 and 12 degrees.)</dd> 
<dt><b>--colors <i>int</i></b></dt> 
<dd>How many colors to use. Default 200. The more colors, the smoother the transitions will be, and the nicer the resultant images.</dd> 
<dt><b>--duration <i>seconds</i></b></dt> 
<dd>How long to run before choosing a new shape. Default 30 seconds.</dd> 
<dt><b>--delay2 <i>seconds</i></b></dt> 
<dd>When <i>duration</i> expires, how long to wait before starting a new run. Default 5 seconds.</dd> 
<dt><b>--blob</b></dt> 
 
<dt><b>--no-blob</b></dt> 
<dd>If <i>blob</i> option is specified, then the raw shapes will be shown, instead of a field of colors generated from them.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 14-Jun-97.</p>
