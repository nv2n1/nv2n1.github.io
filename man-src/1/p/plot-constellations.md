---
title: "plot-constellations(1)"
name: "plot-constellations"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plot-constellations/"
description: "plot-constellations – Annotates images with constellations etc."
---

<p>plot-constellations – Annotates images with constellations etc.</p> <h2>SYNOPSIS</h2>
<pre><code>plot-constellations -w file | -L | -o file</code></pre><h2>DESCRIPTION</h2>
<p>Annotates images with constellations, bright stars, Messier/NGC objects, Henry Draper catalog stars, etc.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>WCS input file</dd> 
<dt><b>-L</b></dt> 
<dd>just list the items in the field</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>image output file; &quot;-&quot; for stdout</dd> 
<dt><b>-p</b></dt> 
<dd>write PPM output - default is PNG ([<b>-i</b> <i>PPM input file</i>] OR [<b>-W</b> <i>width</i> <b>-H</b> <i>height</i>] )</dd> 
<dt><b>-s</b> <i>scale</i></dt> 
<dd>scale image coordinates by this value before plotting.</dd> 
<dt><b>-N</b></dt> 
<dd>plot NGC objects</dd> 
<dt><b>-F</b> <i>fraction</i></dt> 
<dd>minimum NGC size, relative to image size (default 0.02)</dd> 
<dt><b>-C</b></dt> 
<dd>plot constellations</dd> 
<dt><b>-B</b></dt> 
<dd>plot named bright stars</dd> 
<dt><b>-D</b></dt> 
<dd>plot HD objects</dd> 
<dt><b>-d</b></dt> 
<dd>path to HD catalog</dd> 
<dt><b>-b</b> <i>N</i></dt> 
<dd>just plot the <i>N</i> brightest stars</dd> 
<dt><b>-c</b></dt> 
<dd>only plot bright stars that have common names.</dd> 
<dt><b>-j</b></dt> 
<dd>if a bright star has a common name, only print that</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose</dd> 
<dt><b>-n</b> <i>width</i></dt> 
<dd>NGC circle width (default 2)</dd> 
<dt><b>-f</b> <i>size</i></dt> 
<dd>font size.</dd> 
<dt><b>-M</b></dt> 
<dd>show only NGC/IC and Messier numbers (no common names)</dd> 
<dt><b>-G</b> <i>spacing</i></dt> 
<dd>Plot RA,Dec grid with specified grid spacing in arcmin.</dd> 
<dt><b>-g</b> <i>r</i>:<i>g</i>:<i>b</i></dt> 
<dd>grid color (default 0.2:0.2:0.2)</dd> 
<dt><b>-J</b></dt> 
<dd>print JSON output to stderr</dd> 
<dt><b>-V</b></dt> 
<dd>vertical alignment of text labels, &quot;C&quot;enter/&quot;T&quot;op/&quot;B&quot;ottom: default C</dd> 
<dt><b>-O</b></dt> 
<dd>horizontal alignment of text labels, &quot;L&quot;eft/&quot;C&quot;enter/&quot;R&quot;ight, default L</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
