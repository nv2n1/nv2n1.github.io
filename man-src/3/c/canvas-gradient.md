---
title: "canvas::gradient(3)"
name: "canvas-gradient"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-gradient/"
description: "canvas::gradient – Canvas with a gradient background"
---

<p>canvas::gradient – Canvas with a gradient background</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::gradient ?0.2?</p><p>::canvas::gradient pathName ?options?...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command to set background gradients on canvases.</p>
<p><i>NOTE!</i> This package reserves the canvas tag <b>canvas::gradient</b> for its use.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::gradient</b> <i>pathName</i> ?options?...</dt> 
<dd>Creates a background gradient on the canvas <i>pathName</i>. An existing gradient is replaced by the new definition. <p>The set of available options is decribed below, in section <b>Options</b>.</p> </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-direction</b> <i>direction</i></dt> 
<dd>The value for this option specifies the <i>direction</i> of the gradient. If not specified the system defaults to <b>x</b>, a horizontal gradient. The package supports five directions:</dd>
</dl> <dl> 
<dt><b>x</b></dt> 
<dd>for a horizontal gradient (default). Color changes along the x-axis, with the start color at the left.</dd> 
<dt><b>y</b></dt> 
<dd>for a vertical gradient. Color changes along the y-axis, with the start color at the top.</dd> 
<dt><b>d1</b></dt> 
<dd>for a diagonal gradient from left+top to bottom+right. Color changes along the diagonal. with the start color at left+top.</dd> 
<dt><b>d2</b></dt> 
<dd>for a diagonal gradient from left+bottom to top+right. Color changes along the diagonal. with the start color at left+bottom.</dd> 
<dt><b>r</b></dt> 
<dd>for a radial gradient around the center of the viewport Color changes from the center outward, with the start color at the center.</dd>
</dl> <dl> 
<dt><b>-color1</b> <i>color</i></dt> 
<dd>The value for this option specifies the starting color of the gradient. If not specified it defaults to <b>red</b>.</dd> 
<dt><b>-color2</b> <i>color</i></dt> 
<dd>The value for this option specifies the ending color of the gradient. If not specified it defaults to <b>green</b>.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>The value for this option specifies how the gradient is calculated. The package currently supports on ly one method, which is the default, naturally:</dd>
</dl> <dl> 
<dt><b>linear</b></dt> 
<dd>for linear interpolation between the start and end colors (default).</dd>
</dl> <h2>EXAMPLE</h2> <pre>	package require canvas::gradient
	canvas .c
	canvas::gradient .c -direction x -color1 yellow -color2 blue
	pack .c -fill both -expand 1
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>background, canvas, color gradient, gradients, image, widget background</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2013 Jarek Lewandowski, MaxJarek
Copyright (c) Origin http://wiki.tcl.tk/6100
Copyright (c) Origin http://wiki.tcl.tk/37242
Copyright (c) Origin http://wiki.tcl.tk/9079
</pre>
