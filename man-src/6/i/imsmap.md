---
title: "imsmap(6)"
name: "imsmap"
section: "6"
letter: "i"
url: "/docs/linux/man/6-imsmap/"
description: "imsmap – generate fractal maps"
---

<p>imsmap – generate fractal maps</p> <h2>SYNOPSIS</h2>
<pre><code>imsmap [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--ncolors int] [--delay seconds] [--delay2 microseconds] [--iterations int] [--mode h|s|v|random] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imsmap</i> program generates map or cloud-like patterns. It looks quite different in monochrome and color.</p> <h2>OPTIONS</h2>
<p><i>imsmap</i> accepts the following options:</p>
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
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors to use. Default 50.</dd> 
<dt><b>--delay <i>integer</i></b></dt> 
<dd>How long to delay between images. Default 10 seconds.</dd> 
<dt><b>--delay2 <i>integer</i></b></dt> 
<dd>How long to delay between bitmaps. Default 200000 (0.2 seconds).</dd> 
<dt><b>--iterations <i>integer</i></b></dt> 
<dd>A measure of the resolution of the resultant image, from 0 to 7. Default 7.</dd> 
<dt><b>--mode [ hue | saturation | value | random ]</b></dt> 
<dd>The axis upon which colors should be interpolated between the foreground and background color. Default random.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Juergen Nickelsen &lt;nickel@cs.tu-berlin.de&gt;, 23-aug-92.</p>
<p>Hacked on by Jamie Zawinski &lt;jwz@jwz.org&gt;, 24-aug-92, 17-May-97.</p>
