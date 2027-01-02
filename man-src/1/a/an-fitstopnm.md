---
title: "an-fitstopnm(1)"
name: "an-fitstopnm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-an-fitstopnm/"
description: "an-fitstopnm – Convert FITS images into ugly PNM images."
---

<p>an-fitstopnm – Convert FITS images into ugly PNM images.</p> <h2>SYNOPSIS</h2>
<pre><code>an-fitstopnm -i input-file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output file (default stdout)</dd> 
<dt><b>-e</b> <i>ext</i></dt> 
<dd>FITS extension number (default 0)</dd> 
<dt><b>-p</b> <i>plane</i></dt> 
<dd>Image plane number (default 0)</dd> 
<dt><b>-m</b> <i>margin</i></dt> 
<dd>Number of pixels to avoid at the image edges (default 0)</dd> 
<dt><b>-O</b></dt> 
<dd>Do ordinal transform (default: map 25-95 percentile)</dd> 
<dt><b>-L</b> <i>percentile</i></dt> 
<dd>Set percentile that becomes black (default 25)</dd> 
<dt><b>-H</b> <i>percentile</i></dt> 
<dd>Set percentile that becomes white (default 95)</dd> 
<dt><b>-I</b></dt> 
<dd>Invert black-on-white image</dd> 
<dt><b>-X</b> <i>max</i></dt> 
<dd>Set the input value that will become white</dd> 
<dt><b>-N</b> <i>min</i></dt> 
<dd>Set the input value that will become black</dd> 
<dt><b>-x</b></dt> 
<dd>Set max to the observed maximum value</dd> 
<dt><b>-n</b></dt> 
<dd>Set min to the observed minimum value</dd> 
<dt><b>-r</b></dt> 
<dd>Same as <b>-x</b> <b>-n</b>: set min and max to observed data range.</dd> 
<dt><b>-s</b></dt> 
<dd>Write 16-bit output</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose</dd> 
<dt><b>-M</b></dt> 
<dd>Compute &amp; print median value</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
