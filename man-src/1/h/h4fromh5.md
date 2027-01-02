---
title: "h4fromh5(1)"
name: "h4fromh5"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h4fromh5/"
description: "h4fromh5 – convert HDF5 scientific dataset to an HDF4 file"
---

<p>h4fromh5 – convert HDF5 scientific dataset to an HDF4 file</p> <h2>SYNOPSIS</h2>
<pre><code>h4fromh5
[OPTIONS] [HDF5-FILES]</code></pre><h2>DESCRIPTION</h2>
<p><b>h4fromh5</b> takes one or more files in HDF5 format and outputs files in HDF4 format containing the datasets from the HDF5 files. (Currently, only a single dataset per HDF5 file is converted.)</p>
<p>HDF4 and HDF5 are free, portable binary formats and supporting libraries developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign.</p>
<p>A single h5 file can contain multiple data sets; by default, <b>h4fromh5</b> converts the first dataset, but this can be changed via the <b>-d</b> option, or by using the syntax HDF5FILE:DATASET.</p>
<p>The most basic usage is something like ’<b>h4fromh5</b> <i>foo.h5</i>’, which will output a file <i>foo.hdf</i> containing the scientific dataset from <i>foo.h5</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for <b>h4fromh5</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-T</b></dt> 
<dd>Transpose the output dataset (e.g. LxMxN becomes NxMxL). This is often useful because HDF5 programs typically follow C (row-major) conventions while HDF4 programs often follow Fortran (column-major, transposed) conventions for array ordering.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Send HDF output to <i>file</i> rather than to the input filename with .h5 replaced with .hdf (the default).</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Read from dataset <i>name</i> in the input; otherwise, the first dataset in the input file is used. Alternatively, use the syntax HDF5FILE:DATASET when the input file names are specified.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2005 by the Massachusetts Institute of Technology.</p>
