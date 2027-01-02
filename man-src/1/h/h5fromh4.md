---
title: "h5fromh4(1)"
name: "h5fromh4"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5fromh4/"
description: "h5fromh4 – convert HDF4 scientific datasets to an HDF5 file"
---

<p>h5fromh4 – convert HDF4 scientific datasets to an HDF5 file</p> <h2>SYNOPSIS</h2>
<pre><code>h5fromh4 [OPTION]... [HDF4FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>h5fromh4 takes one or more files in HDF4 format and outputs files in HDF5 format containing the datasets from the HDF4 files. (Currently, only a single dataset per HDF4 file is converted.)</p>
<p>HDF4 and HDF5 are free, portable binary formats and supporting libraries developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign.</p>
<p>A single <i>h5</i> file can contain multiple data sets; by default, <i>h5fromh4</i> creates a dataset called &quot;data&quot;, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i> with the <b>-o</b> option. The <b>-a</b> option can be used to append new datasets to an existing HDF5 file. If the <b>-o</b> option is used and multiple HDF4 files are specified, all the HDF4 datasets are output into that HDF5 file with the input filenames (minus the &quot;.hdf&quot; suffix) used as the dataset names.</p>
<p>The most basic usage is something like 'h5fromh4 foo.hdf', which will output a file foo.h5 containing the scientific dataset from foo.hdf.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for h5fromh4.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-a</b></dt> 
<dd>If the HDF5 output file already exists, append the data as a new dataset rather than overwriting the file (the default behavior). An existing dataset of the same name within the file is overwritten, however.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Send HDF5 output to <i>file</i> rather than to the input filename with .hdf replaced with .h5 (the default). If multiple input files were specified, this causes all input datasets to be stored in <i>file</i> (rather than in separate files), with the input filenames (minus the .hdf suffix) as the dataset names.</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Write to dataset <i>name</i> in the output; otherwise, the output dataset is called &quot;data&quot; by default. Alternatively, use the syntax <i>HDF5FILE:DATASET</i> with the <b>-o</b> option.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2005 by the Massachusetts Institute of Technology.</p>
