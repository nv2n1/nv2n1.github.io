---
title: "coadd(1)"
name: "coadd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coadd/"
description: "coadd – Co-add images for astrometry.net"
---

<p>coadd – Co-add images for astrometry.net</p> <h2>SYNOPSIS</h2>
<p>coadd image ext weight ext wcs ext...</p><dl> 
 
<dd>use &quot;none&quot; as weight filename for no weighting</dd>
</dl><h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>Output WCS file (default: input file)</dd> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>FITS extension to read WCS from (default: primary extension, 0)</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output image file</dd> 
<dt><b>-O</b> <i>order</i></dt> 
<dd>Lanczos order (default 3)</dd> 
<dt><b>-p</b> <i>plane</i></dt> 
<dd>Image plane to read (default 0)</dd> 
<dt><b>-N</b></dt> 
<dd>Use nearest-neighbour resampling (default: Lanczos)</dd> 
<dt><b>-s</b> <i>sigma</i></dt> 
<dd>Smooth before resampling</dd> 
<dt><b>-D</b></dt> 
<dd>Divide each image by its weight image before starting</dd> 
<dt><b>-v</b></dt> 
<dd>More verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
