---
title: "mincextract(1)"
name: "mincextract"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincextract/"
description: "mincextract – dump a hyperslab of MINC file data"
---

<p>mincextract – dump a hyperslab of MINC file data</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincextract [options] mincfile</code></pre><h2>DESCRIPTION</h2>
<p><i>mincextract</i> dumps a chunk of MINC file data to standard output in the format of your choice.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-ascii</b></dt> 
<dd>Write out data as ascii strings (default)</dd> 
<dt><b>-byte</b></dt> 
<dd>Write out data as 8-bit integers</dd> 
<dt><b>-short</b></dt> 
<dd>Write out data as 16-bit integers</dd> 
<dt><b>-int</b></dt> 
<dd>Write out data as 32-bit integers</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b></dd> 
<dt><b>-float</b></dt> 
<dd>Write out data as single precision floating-point values</dd> 
<dt><b>-double</b></dt> 
<dd>Write out data as double precision floating-point values</dd> 
<dt><b>-filetype</b></dt> 
<dd>Write out data in the type of the file</dd> 
<dt><b>-signed</b></dt> 
<dd>Write out signed data (applies only to integer types)</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Write out unsigned data (applies only to integer types)</dd> 
<dt><b>-range</b> <i>low high</i></dt> 
<dd>Specify the range of output values</dd> 
<dt><b>-normalize</b></dt> 
<dd>Normalize integer pixel values to file max and min (Default)</dd> 
<dt><b>-nonormalize</b></dt> 
<dd>Turn off pixel normalization</dd> 
<dt><b>-big-endian</b></dt> 
<dd>Request big-endian (most significant byte first) format.</dd> 
<dt><b>-little-endian</b></dt> 
<dd>Request little-endian (least significant byte first) format.</dd> 
<dt><b>-image_range</b> <i>low high</i></dt> 
<dd>Specify the range of real image values for normalization</dd> 
<dt><b>-image_minimum</b> <i>min</i></dt> 
<dd>Specify the minimum real image value for normalization</dd> 
<dt><b>-image_maximum</b> <i>max</i></dt> 
<dd>Specify the maximum real image value for normalization</dd> 
<dt><b>-start</b> <i>indexvector</i></dt> 
<dd>Specifies corner of hyperslab (C conventions for indices). Indices are either separated by spaces (enclosed by quotes) or commas (no quotes required).</dd> 
<dt><b>-count</b> <i>indexvector</i></dt> 
<dd>Specifies edge lengths of hyperslab to read. Indices are either separated by spaces (enclosed by quotes) or commas (no quotes required).</dd> 
<dt><b>-positive_direction</b></dt> 
<dd>Flip images to always have positive direction.</dd> 
<dt><b>-negative_direction</b></dt> 
<dd>Flip images to always have negative direction.</dd> 
<dt><b>-any_direction</b></dt> 
<dd>Do not flip images (Default).</dd> 
<dt><b>+xdirection</b></dt> 
<dd>Flip images to give positive xspace:step value (left-to-right).</dd> 
<dt><b>-xdirection</b></dt> 
<dd>Flip images to give negative xspace:step value (right-to-left).</dd> 
<dt><b>-xanydirection</b></dt> 
<dd>Don't flip images along x-axis (default).</dd> 
<dt><b>+ydirection</b></dt> 
<dd>Flip images to give positive yspace:step value (post-to-ant).</dd> 
<dt><b>-ydirection</b></dt> 
<dd>Flip images to give negative yspace:step value (ant-to-post).</dd> 
<dt><b>-yanydirection</b></dt> 
<dd>Don't flip images along y-axis (default).</dd> 
<dt><b>+zdirection</b></dt> 
<dd>Flip images to give positive zspace:step value (inf-to-sup).</dd> 
<dt><b>-zdirection</b></dt> 
<dd>Flip images to give negative zspace:step value (sup-to-inf).</dd> 
<dt><b>-zanydirection</b></dt> 
<dd>Don't flip images along z-axis (default).</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
 <h2>SEE ALSO</h2>
<p><b>minctoraw</b>(1)</p>
