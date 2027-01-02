---
title: "plotquad(1)"
name: "plotquad"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotquad/"
description: "plotquad – Draws polygons over images."
---

<p>plotquad – Draws polygons over images.</p> <h2>SYNOPSIS</h2>
<pre><code>plotquad [options] quads &gt; output.png</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b> <i>file</i></dt> 
<dd>Input image (PPM format) to plot over.</dd> 
<dt><b>-p</b></dt> 
<dd>Input image is PNG format, not PPM.</dd> 
<dt><b>-P</b></dt> 
<dd>Write PPM output instead of PNG.</dd> 
<dt><b>-C</b> <i>color</i></dt> 
<dd>Color to plot in (default: white): darkred, red, darkgreen, green, blue, verydarkblue, white, black, cyan, magenta, yellow, brightred, skyblue, orange, gray, darkgray</dd> 
<dt><b>-b</b> <i>color</i></dt> 
<dd>Draw in <i>color</i> behind each line.</dd> 
<dt><b>-c</b></dt> 
<dd>Also plot a circle at each vertex.</dd> 
<dt><b>-W</b> <i>width</i></dt> 
<dd>Width of output image.</dd> 
<dt><b>-H</b> <i>height</i></dt> 
<dd>Height of output image.</dd> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Width of lines to draw (default: 5).</dd> 
<dt><b>-R</b></dt> 
<dd>Read quads from stdin.</dd> 
<dt><b>-o</b> <i>opacity</i></dt> 
<dd>Opacity.</dd> 
<dt><b>-d</b> <i>dim</i></dt> 
<dd>Dimension of &quot;quad&quot;.</dd> 
<dt><b>-s</b> <i>scale</i></dt> 
<dd>Scale quad coordinates before plotting.</dd> 
<dt><b>-m</b> <i>file</i></dt> 
<dd>Get quad from match file. OR <i>x1</i> <i>y1</i> <i>x2</i> <i>y2</i> <i>x3</i> <i>y3</i> <i>x4</i> <i>y4</i> [...]</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
