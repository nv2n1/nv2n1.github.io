---
title: "plotxy(1)"
name: "plotxy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotxy/"
description: "plotxy – plots circles, crosses, etc over images."
---

<p>plotxy – plots circles, crosses, etc over images.</p> <h2>SYNOPSIS</h2>
<pre><code>plotxy [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>file</i></dt> 
<dd>Input file (xylist)</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output file (default: stdout)</dd> 
<dt><b>-I</b> <i>image</i></dt> 
<dd>Input image on which plotting will occur; PPM format.</dd> 
<dt><b>-p</b></dt> 
<dd>Input image is PNG format, not PPM.</dd> 
<dt><b>-P</b></dt> 
<dd>Write PPM output instead of PNG.</dd> 
<dt><b>-J</b></dt> 
<dd>Write PDF output.</dd> 
<dt><b>-W</b> <i>width</i></dt> 
<dd>Width of output image (default: data-dependent).</dd> 
<dt><b>-H</b> <i>height</i></dt> 
<dd>Height of output image (default: data-dependent).</dd> 
<dt><b>-x</b> <i>offset</i></dt> 
<dd>X offset: position of the bottom-left pixel (default: 1).</dd> 
<dt><b>-y</b> <i>offset</i></dt> 
<dd>Y offset: position of the bottom-left pixel (default: 1).</dd> 
<dt><b>-X</b> <i>name</i></dt> 
<dd>X column: name of the FITS column.</dd> 
<dt><b>-Y</b> <i>name</i></dt> 
<dd>Y column: name of the FITS column.</dd> 
<dt><b>-n</b> <i>obj</i></dt> 
<dd>First object to plot (default: 0).</dd> 
<dt><b>-N</b> <i>num</i></dt> 
<dd>Number of objects to plot (default: all).</dd> 
<dt><b>-r</b> <i>radius</i></dt> 
<dd>Size of markers to plot (default: 5.0).</dd> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Linewidth (default: 1.0).</dd> 
<dt><b>-s</b> <i>shape</i></dt> 
<dd>Shape of markers (default: circle): circle, crosshair, square, diamond, X, Xcrosshair</dd> 
<dt><b>-C</b> <i>color</i></dt> 
<dd>Color to plot in (default: white): darkred, red, darkgreen, green, blue, verydarkblue, white, black, cyan, magenta, yellow, brightred, skyblue, orange, gray, darkgray</dd> 
<dt><b>-b</b> <i>color</i></dt> 
<dd>Draw in <i>color</i> behind each marker.</dd> 
<dt><b>-S</b> <i>factor</i></dt> 
<dd>Scale xylist entries by this value before plotting.</dd> 
<dt><b>-e</b> <i>ext</i></dt> 
<dd>FITS extension to read (default 0).</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
