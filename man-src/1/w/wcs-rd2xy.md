---
title: "wcs-rd2xy(1)"
name: "wcs-rd2xy"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcs-rd2xy/"
description: "wcs-rd2xy – Convert lists of pixel from (RA,Dec) to (x,y) positions."
---

<p>wcs-rd2xy – Convert lists of pixel from (RA,Dec) to (x,y) positions.</p> <h2>SYNOPSIS</h2>
<pre><code>wcs-rd2xy [options] -w file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>WCS input file</dd> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>FITS HDU number to read WCS from (default 0 = primary)</dd> 
<dt><b>-i</b> <i>file</i></dt> 
<dd>rdls input file</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>xyls output file</dd> 
<dt><b>-f</b> <i>index</i></dt> 
<dd>rdls field index (default: all)</dd> 
<dt><b>-R</b> <i>name</i></dt> 
<dd>RA column name</dd> 
<dt><b>-D</b> <i>name</i></dt> 
<dd>DEC column name</dd> 
<dt><b>-t</b></dt> 
<dd>Just use TAN projection, even if SIP extension exists</dd> 
<dt><b>-L</b></dt> 
<dd>Force using WCSlib rather than Astrometry.net routines</dd> 
<dt><b>-r</b> <i>ra</i> <b>-d</b> <i>ra</i></dt> 
<dd>Specify a single point (in deg) to convert (printed to stdout)</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
