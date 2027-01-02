---
title: "mincwindow(1)"
name: "mincwindow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincwindow/"
description: "mincwindow – limit voxel values to a given range"
---

<p>mincwindow – limit voxel values to a given range</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincwindow [options] in.mnc out.mnc min max [newvalue]</code></pre><h2>DESCRIPTION</h2>
<p><i>mincwindow</i> copies <i>in.mnc</i> to <i>out.mnc</i>. Each voxel value that lies within the window [<i>min</i>,<i>max</i>] is copied unmodified. If the voxel value is outside that window and <i>newvalue</i> is specified, then that voxel is set to <i>newvalue</i>. Otherwise, the voxel value is set to <i>min</i> if it is less than <i>min</i>, and to <i>max</i> if it is higher than <i>max</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create MINC 2.0 format output files.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out log messages (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print log messages.</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mincmath</b>(1), <b>minccalc</b>(1)</p>
