---
title: "minctoraw(1)"
name: "minctoraw"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minctoraw/"
description: "minctoraw – copy data from a MINC file."
---

<p>minctoraw – copy data from a MINC file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>minctoraw [options] mincfile</code></pre><h2>DESCRIPTION</h2>
<p><i>minctoraw</i> dumps a chunk of MINC file data to standard output in the format of your choice.</p>
<p>This program is largely superseded by <i>mincextract</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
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
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mincextract</b>(1)</p>
