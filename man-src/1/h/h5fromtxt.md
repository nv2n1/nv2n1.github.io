---
title: "h5fromtxt(1)"
name: "h5fromtxt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5fromtxt/"
description: "h5fromtxt – convert text input to an HDF5 file"
---

<p>h5fromtxt – convert text input to an HDF5 file</p> <h2>SYNOPSIS</h2>
<pre><code>h5fromtxt [OPTION]... [HDF5FILE]</code></pre><h2>DESCRIPTION</h2>
<p>h5fromtxt takes a series of numbers from standard input and outputs a multi-dimensional numeric dataset in an HDF5 file.</p>
<p>HDF5 is a free, portable binary format and supporting library developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign. A single <i>h5</i> file can contain multiple data sets; by default, <i>h5fromtxt</i> creates a dataset called &quot;data&quot;, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i>. The <b>-a</b> option can be used to append new datasets to an existing HDF5 file.</p>
<p>All characters besides the numbers (and associated decimal points, etcetera) in the input are ignored. By default, the data is assumed to be a two-dimensional MxN dataset where M is the number of rows (delimited by newlines) and N is the number of columns. In this case, it is an error for the number of columns to vary between rows. If M or N is 1 then the data is written as a one-dimensional dataset.</p>
<p>Alternatively, you can specify the dimensions of the data explicitly via the <b>-n</b> <i>size</i> option, where <i>size</i> is e.g. &quot;2x2x2&quot;. In this case, newlines are ignored and the data is taken as an array of the given size stored in row-major (&quot;C&quot;) order (where the last index varies most quickly as you step through the data). e.g. a 2x2x2 array would be have the elements listed in the order: (0,0,0), (0,0,1), (0,1,0), (0,1,1), (1,0,0), (1,0,1), (1,1,0), (1,1,1).</p>
<p>A simple example is:</p>
<dl> 
 
<dd>h5fromtxt foo.h5 &lt;&lt;EOF <br/> 1 2 3 4 <br/> 5 6 7 8 <br/> EOF</dd>
</dl>
<p>which reads in a 2x4 space-delimited array from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for h5fromtxt.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-a</b></dt> 
<dd>If the HDF5 output file already exists, append the data as a new dataset rather than overwriting the file (the default behavior). An existing dataset of the same name within the file is overwritten, however.</dd> 
<dt><b>-n</b> <i>size</i></dt> 
<dd>Instead of trying to infer the dimensions of the array from the rows and columns of the input, treat the data as a sequence of numbers in row-major order forming an array of dimensions <i>size</i>. <i>size</i> is of the form MxNxLx... (with M, N, L being numbers) and may be of any dimensionality.</dd> 
<dt><b>-T</b></dt> 
<dd>Transpose the input when it is written, reversing the dimensions.</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Write to dataset <i>name</i> in the output; otherwise, the output dataset is called &quot;data&quot; by default. Alternatively, use the syntax <i>HDF5FILE:DATASET</i>.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2005 by the Massachusetts Institute of Technology.</p>
