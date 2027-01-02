---
title: "minccopy(1)"
name: "minccopy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minccopy/"
description: "minccopy – copy minc image values from one minc file to another"
---

<p>minccopy – copy minc image values from one minc file to another</p> <h2>SYNOPSIS</h2>
<pre><code>minccopy [-pixel_values] [-real_values] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p><i>minccopy</i> copies image values from one minc file to another. Both the input and output files must exist, and the images in both files must have an equal number dimensions and equal dimension lengths.</p>
<p>By default the <i>real</i> value of each pixel is copied. Use the <b>-pixel_values</b> to copy the pixel values instead.</p>
<p><b>NOTE</b>: This program is intended primarily for use with scripts such as <b>mincedit</b>. It does not follow the typical design rules of most MINC command-line tools and therefore should be used only with caution.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-pixel_values</b> Copy voxel values in raw mode.</dt> 
 
<dt><b>-real_values</b> Copy voxel intensities (default).</dt> 
 
<dt><b>-help</b> Print summary of command-line options and exit.</dt> 
 
<dt><b>-version</b> Print version number of program and exit.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
