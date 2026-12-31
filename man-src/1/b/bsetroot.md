---

title: "bsetroot(1)"
name: "bsetroot"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsetroot/"
description: "bsetroot – blackbox utility to change root window appearance"
---

<p>bsetroot – blackbox utility to change root window appearance</p> <h2>SYNOPSIS</h2>
<pre><code>bsetroot -help
bsetroot [ -display display ] -solid color
bsetroot [ -display display ] -mod x y -fg color -bg color
bsetroot [ -display display ] -gradient texture -from color -to color</code></pre><h2>DESCRIPTION</h2>
<p>Bsetroot is a utility that can control the appearance of the root window in three ways: Either give it a solid color, or write a two color modula pattern to it, or render a gradient texture, based on two different colors.</p>
<p>Bsetroot resembles <i><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></i>(1) in this functionality but it supports multiple screen displays, and gradient textures the same way as Blackbox does. It doesn't handle cursors etc. Bsetroot is part of the Blackbox package.</p> <h2>OPTIONS</h2>
<p>Bsetroot operates in three ways, you must choose one of the first 3 options:</p>
<dl> 
<dt><b>-solid</b><i> color</i></dt> 
<dd>Sets the root window to specified color.</dd> 
<dt><b>-mod</b><i> x y</i></dt> 
<dd>Creates a modula pattern. You must specify <b>-bg</b> and <b>-fg</b> colors.</dd> 
<dt><b>-gradient</b><i> texturestring</i></dt> 
<dd>Renders the specified texture string to the root window. For possible texture strings, please refer to <i><a href="/docs/linux/man/1-blackbox/">blackbox</a></i>(1). You must also specify both a <b>-from</b> and a <b>-to</b> color.</dd> 
<dt><b>-display</b><i> display</i></dt> 
<dd>Tells Bsetroot to connect to the specified display.</dd> 
<dt><b>-bg, -background </b><i>color</i></dt> 
<dd>Background color. Needed for <b>-mod</b> patterns.</dd> 
<dt><b>-fg, -foreground </b><i>color</i></dt> 
<dd>Foreground color. Needed for <b>-mod</b> patterns.</dd> 
<dt><b>-from</b><i> color</i></dt> 
<dd>Start color for rendering textures. Needed for <b>-gradient</b> operation mode.</dd> 
<dt><b>-to</b><i> color</i></dt> 
<dd>Ending color for rendering textures. Needed for <b>-gradient</b> operation mode.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints version info and short help text.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bsetroot was written and maintained by Brad Hughes (blackbox@alug.org) and Jeff Raven (jraven@psu.edu).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-blackbox/">blackbox</a></i>(1)</p>
