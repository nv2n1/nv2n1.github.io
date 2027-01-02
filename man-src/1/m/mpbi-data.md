---
title: "mpbi-data(1)"
name: "mpbi-data"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpbi-data/"
description: "mpb-data – transformations of HDF5 files output by MPB"
---

<p>mpb-data – transformations of HDF5 files output by MPB</p> <h2>SYNOPSIS</h2>
<pre><code>mpb-data [OPTION]... [HDF5FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>mpb-data is a utility to perform additional processing and transformations of HDF5 files output by MPB, the MIT Photonic-Bands program. In particular, it is designed to make the output more amenable to visualization by reformatting it into a rectangular grid, extending it to multiple periods, and rescaling the data.</p>
<p>MIT Photonic Bands (MPB) is a free program to compute the band structures (dispersion relations) and electromagnetic modes of periodic dielectric structures.</p>
<p>HDF5 is a free, portable binary format and supporting library developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign. A single <i>h5</i> file can contain multiple data sets; by default, <i>mpb-data</i> operates on all of the MPB-produced datasets in the file, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i>.</p>
<p><i>mpb-data</i> writes its output datasets as additional datasets in the input file(s), with &quot;-new&quot; appended to the dataset names. Alternatively, it can write its output to a separate file, specified by the <b>-o</b> option.</p>
<p>Note also that, by default, the output datasets are identical to the input datasets; you must use one or more of the options below to specify a transformation (e.g. the <b>-r</b>/<b>-e</b> and <b>-n</b> options are very useful).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for mpb-data.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Write output datasets to <i>file</i> (for the first input file only) rather than as additional datasets in the input file(s) (the default).</dd> 
<dt><b>-r</b></dt> 
<dd>Output a rectangular cell with the same volume as the cell of the input data. This option is particularly useful for visualizing data from non-orthogonal unit cells (e.g. a triangular lattice), as otherwise the data will appear skewed or warped in most graphics programs. This option should almost always be accompanied by the <b>-n</b> option to ensure a uniform resolution.</dd> 
<dt><b>-e</b> <i>x,y,z</i></dt> 
<dd>As the <b>-r</b> option, but also make the first axis of the output along the <i>x,y,z</i> direction (in Cartesian coordinates) instead of along the first lattice vector as for <b>-r</b>.</dd> 
<dt><b>-P</b> <i>phaseangle</i></dt> 
<dd>For complex-valued datasets, this option causes the output values to be rotated by <i>phaseangle</i> degrees in the complex plane. That is, they are multiplied by exp(2 pi i <i>phaseangle</i> / 360).</dd> 
<dt><b>-n</b> <i>n</i></dt> 
<dd>Output <i>n</i> grid points per lattice unit (&quot;a&quot;). This is useful not only for interpolating to finer (or coarser) resolutions, but also to ensure that the resolution is uniform in each direction (to prevent the data from looking distorted when you visualize it).</dd> 
<dt><b>-x</b> <i>mx</i>, <b>-y</b> <i>my</i>, <b>-z</b> <i>mz</i></dt> 
<dd>This tells <i>mpb-data</i> to output multiple periods in the corresponding lattice directions. to use a particular slice of a two- or three-dimensional dataset. e.g. <b>-x 3.2</b> causes the output of 3.2 periods in the first lattice direction. The default is to output only a single period.</dd> 
<dt><b>-m</b> <i>s</i></dt> 
<dd>Output <i>s</i> periods in each lattice direction; equivalent to: <b>-x</b> <i>s</i> <b>-y</b> <i>s</i> <b>-z</b> <i>s</i>.</dd> 
<dt><b>-T</b></dt> 
<dd>The output has the first two dimensions (x and y) transposed. This is useful in conjunction with the parallel (MPI) version of MPB, which for performance reasons outputs all arrays with the first two dimensions transposed. <b>-T</b> can undo this transposition.</dd> 
<dt><b>-p</b></dt> 
<dd>Pixellized output. Normally, the input data is linearly interpolated to the output grid, but the <b>-p</b> option causes it to instead use the nearest grid point in the input data. This is useful, for example, if you want to study the discretization of the dielectric-function representation.</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Use dataset <i>name</i> from the input files; otherwise, the first dataset from each file is used. Alternatively, use the syntax <i>HDF5FILE:DATASET</i>, which allows you to specify a different dataset for each file. You can use the <i>h5ls</i> command (included with hdf5) to find the names of datasets within a file. <p>Note that this option is generally unnecessary, since mpb-data can already find the relevant dataset(s) for files created by MPB. Also, note that mpb-data treats the dataset specified by this option as a real scalar dataset and does not include the exp(ikx) factors when extending the dataset to multiple periods.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 1999-2012 by the Massachusetts Institute of Technology.</p> <h2>SEE ALSO</h2>
<p>mpb(1)</p>
