---
title: "h5totxt(1)"
name: "h5totxt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5totxt/"
description: "h5totxt – generate comma-delimited text from 2d slices of HDF5 files"
---

<p>h5totxt – generate comma-delimited text from 2d slices of HDF5 files</p> <h2>SYNOPSIS</h2>
<pre><code>h5totxt [OPTION]... [HDF5FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>h5totxt is a utility to generate comma-delimited text (and similar formats) from one-, two-, or more-dimensional slices of numeric datasets in HDF5 files. This way, the data can easily be imported into spreadsheets and similar programs for analysis and visualization.</p>
<p>HDF5 is a free, portable binary format and supporting library developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign. A single <i>h5</i> file can contain multiple data sets; by default, <i>h5totxt</i> takes the first dataset, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i>.</p>
<p>By default, the entire dataset is dumped to the output. in row-major order. For 3d datasets, this corresponds to a sequence of yz slices, in order of increasing x, separated by blank lines. If <b>-T</b> is specified, outputs in the transposed (column-major) order instead</p>
<p>Often, however, you want only a one- or two-dimensional slice of multi-dimensional data. To do this, you specify coordinates in one or more slice dimensions, via the <b>-xyzt</b> options.</p>
<p>The most basic usage is something like 'h5totxt foo.h5', which will output comma-delimited text to stdout from the data in foo.h5.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for h5totxt.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Send text output to <i>file</i> rather than to stdout (the default).</dd> 
<dt><b>-s</b> <i>sep</i></dt> 
<dd>Use the string <i>sep</i> to separate columns of the output rather than a comma (the default).</dd> 
<dt><b>-x</b> <i>ix</i>, <b>-y</b> <i>iy</i>, <b>-z</b> <i>iz</i>, <b>-t</b> <i>it</i></dt> 
<dd>This tells <i>h5totxt</i> to use a particular slice of a multi-dimensional dataset. e.g. <b>-x</b> causes a yz plane (of a 3d dataset) to be used, at an x index of <i>ix</i> (where the indices run from zero to one less than the maximum index in that direction). Here, x/y/z correspond to the first/second/third dimensions of the HDF5 dataset. The <b>-t</b> option specifies a slice in the last dimension, whichever that might be. See also the <b>-0</b> option to shift the origin of the x/y/z slice coordinates to the dataset center.</dd> 
<dt><b>-0</b></dt> 
<dd>Shift the origin of the x/y/z slice coordinates to the dataset center, so that e.g. -0 -x 0 (or more compactly -0x0) returns the central x plane of the dataset instead of the edge x plane. (<b>-t</b> coordinates are not affected.)</dd> 
<dt><b>-T</b></dt> 
<dd>Transpose the data (interchange the dimension ordering). By default, no transposition is done.</dd> 
<dt><b>-.</b> <i>numdigits</i></dt> 
<dd>Output <i>numdigits</i> digits after the decimal point (defaults to 16).</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Use dataset <i>name</i> from the input files; otherwise, the first dataset from each file is used. Alternatively, use the syntax <i>HDF5FILE:DATASET</i>, which allows you to specify a different dataset for each file. You can use the <i>h5ls</i> command (included with hdf5) to find the names of datasets within a file.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2005 by the Massachusetts Institute of Technology.</p>
