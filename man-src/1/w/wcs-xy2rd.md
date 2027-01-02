---
title: "wcs-xy2rd(1)"
name: "wcs-xy2rd"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcs-xy2rd/"
description: "wcs-xy2rd – Convert lists of pixel from (x,y) to (RA,Dec) positions."
---

<p>wcs-xy2rd – Convert lists of pixel from (x,y) to (RA,Dec) positions.</p> <h2>SYNOPSIS</h2>
<pre><code>wcs-xy2rd [options] -w file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>WCS input file</dd> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>FITS HDU number to read WCS from (default 0 = primary)</dd> 
<dt><b>-x </b><i>pixel</i> <b>-y </b><i>pixel</i></dt> 
<dd>Specify a single point to convert (result is printed to stdout)</dd> 
<dt><b>-t</b></dt> 
<dd>just use TAN projection, even if SIP extension exists.</dd> 
<dt><b>-L</b></dt> 
<dd>force WCSlib</dd> 
<dt><b>-T</b></dt> 
<dd>force WCStools</dd> 
<dt><b>-s</b></dt> 
<dd>print sexigesimal too</dd> 
<dt><b>-i</b> <i>file</i></dt> 
<dd>xyls input file</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>rdls output file</dd> 
<dt><b>-f </b><i>index</i></dt> 
<dd>xyls field index (default: all)</dd> 
<dt><b>-X </b><i>name</i></dt> 
<dd>X-column-name</dd> 
<dt><b>-Y</b> <i>name</i></dt> 
<dd>Y-column-name</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
