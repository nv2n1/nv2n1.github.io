---
title: "fitsgetext(1)"
name: "fitsgetext"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsgetext/"
description: "fitsgetext – Pull out individual header or data blocks from multi-HDU FITS files."
---

<p>fitsgetext – Pull out individual header or data blocks from multi-HDU FITS files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output file</dd> 
<dt><b>-a</b></dt> 
<dd>Write out ALL extensions; the output filename should be a sprintf(1) pattern such as &quot;extension-%04i&quot;.</dd> 
<dt><b>-b</b></dt> 
<dd>Print sizes and offsets in FITS blocks (of 2880 bytes)</dd> 
<dt><b>-M</b></dt> 
<dd>Print sizes in megabytes (using floor(), not round()!)</dd> 
<dt><b>-D</b></dt> 
<dd>Data blocks only</dd> 
<dt><b>-H</b></dt> 
<dd>Header blocks only</dd> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>Extension number</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
