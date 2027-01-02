---
title: "mincsample(1)"
name: "mincsample"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincsample/"
description: "mincsample – generate samplings from minc files."
---

<p>mincsample – generate samplings from minc files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincsample [&lt;options&gt;] &lt;in1.mnc&gt; [&lt;in2.mnc&gt; [&lt;..&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincsample</i> produces a data sampling on STDOUT from an input series of minc files. The output can be either ascii (-ascii) or as a raw binary stream of doubles (-double). The output data is ordered first by file then voxel. When -ascii is used the data values from each file are separated by a tab and the sampling points with a newline. When using -double, no separators are used.</p>
<p>If -coords is also specified, the world co-ordinate at each sampling point will precede the data from each of the files. An optional -outfile argument can also be used to direct the output to a file and -append used to append the data to the file as opposed to overwriting the file.</p>
<p>By default all data points are written out (-all) the output of points can also be constrained to be points within a mask (-mask and -mask_val) and further by a random sampling of a sub-set of points via the -random_samples and -random_seed arguments</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>Print extra information during processing.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Print only the output sampling data.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite existing output files (when used with -outfile)</dd> 
<dt><b>-max_buffer</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4096 (4MB).</dd> 
<dt><b>-mask</b> <i>mask.mnc</i></dt> 
<dd>Specify and input mask, only sampling points within this mask will be used.</dd> 
<dt><b>-mask_val</b> <i>value</i></dt> 
<dd>Specify the value to use from the mask (Default: 1).</dd> 
<dt><b>-all</b></dt> 
<dd>Sample all the data points.</dd> 
<dt><b>-random_seed</b> <i>value</i></dt> 
<dd>Specify the random seed value to use during random sampling, this is to enable reproducible runs. If no seed is given a semi-random seed will be chosen (from time).</dd> 
<dt><b>-random_samples</b> <i>value</i></dt> 
<dd>Specify the number of random samples to take from the input files. This value must be smaller than the maximum possible number of samples.</dd> 
<dt><b>-sample</b> <i>sample.mnc</i></dt> 
<dd>Output a mask file that corresponds to where samples were taken from.</dd> 
<dt><b>-outfile</b> <i>file</i></dt> 
<dd>Output sampling data to a file. (Default: STDOUT).</dd> 
<dt><b>-append</b></dt> 
<dd>Append output data to an existing file.</dd> 
<dt><b>-ascii</b></dt> 
<dd>Write out data as ascii strings (Default).</dd> 
<dt><b>-ascii</b></dt> 
<dd>Write out data as double precision floating-point values.</dd> 
<dt><b>-coords</b></dt> 
<dd>Write out world co-ordinates as well as sampling values.</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke and Mark Griffin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2004 by Andrew Janke and Mark Griffin</p>
