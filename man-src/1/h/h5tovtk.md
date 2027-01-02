---
title: "h5tovtk(1)"
name: "h5tovtk"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5tovtk/"
description: "h5tovtk – convert datasets in HDF5 files to VTK format"
---

<p>h5tovtk – convert datasets in HDF5 files to VTK format</p> <h2>SYNOPSIS</h2>
<pre><code>h5tovtk [OPTION]... [HDF5FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>h5tovtk is a program to generate VTK data files from multidimensional datasets in HDF5 files. VTK, the Visualization ToolKit, is an open-source, freely available software system for 3D computer graphics, image processing, and visualization. VTK itself is a programming library, but it is also the basis for a number of end-user graphical visualization programs.</p>
<p>HDF5 is a free, portable binary format and supporting library developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign. A single <i>h5</i> file can contain multiple datasets; by default, <i>h5tovtk</i> takes the first dataset, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i>.</p>
<p>1d/2d/3d datasets are converted into 3d VTK datasets. Normally, a single scalar VTK dataset is output, but vectors and fields can be output via the <b>-o</b> option below.</p>
<p>A typical invocation is of the form 'h5tovtk foo.h5', which will output a VTK data file foo.vtk from the data in foo.h5.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for h5tovtk.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Save all the input datasets to a single VTK <i>file</i>. If there is only one dataset, it is output to a VTK scalar dataset; if there are three datasets, they are output as a VTK vector dataset; all other numbers of datasets are combined into a VTK field dataset. <p>Otherwise, the default behavior is to save each dataset to a separate VTK file, with the .h5 suffix of the input filename replaced by .vtk in the output filename.</p> <p>Only three-dimensional datasets may be written to the VTK file. If you have a four (or more) dimensional data set, then you must take a three-dimensional &quot;slice&quot; of the multi-dimensional data. To do this, you specify coordinates in one (or more) slice dimension(s), via the <b>-xyzt</b> options.</p> </dd> 
<dt><b>-1</b>, <b>-2</b>, <b>-4</b></dt> 
<dd>Use 1 , 2, or 4 bytes to store each data point in the output file. Fewer bytes require less storage and memory, but will decrease the resolution in the values. <b>-1</b> will break up the data values into one of 256 possible values (on a linear scale from the minimum to the maximum value in your data), <b>-2</b> will allow 65536 possible values, and <b>-4</b> (the default) will use 4-byte floating-point numbers for an &quot;exact&quot; representation.</dd> 
<dt><b>-a</b></dt> 
<dd>Output in ASCII format; otherwise, VTK's more compact, but less readable and somewhat less portable binary format is used.</dd> 
<dt><b>-n</b></dt> 
<dd>For binary output (see <b>-a</b> above), by default the data is written in bigendian byte order, which is normally the order that VTK expects. However, some external tools and a few VTK classes use the native byte ordering instead (which may not be bigendian), and the <b>-n</b> option causes <i>h5tovtk</i> to output binary data in the native ordering.</dd> 
<dt><b>-m</b> <i>min</i>, <b>-M</b> <i>max</i></dt> 
<dd>When <b>-1</b> or <b>-2</b> are used, the input data are converted to a linear integer scale. Normally, the bottom and top of this scale correspond to the minimum and maximum values in the data. Using the <b>-m</b> and <b>-M</b> options, you can make the bottom and top of the scale correspond to <i>min</i> and <i>max</i> instead, respectively. Data values below or above this range will be treated as if they were <i>min</i> or <i>max</i> respectively. See also the <b>-Z</b> option.</dd> 
<dt><b>-Z</b></dt> 
<dd>For <b>-1</b> or <b>-2</b> output, center the linear integer scale on the value zero in the data.</dd> 
<dt><b>-r</b></dt> 
<dd>Invert the output values (map the minimum to the maximum and vice versa).</dd> 
<dt><b>-x</b> <i>ix</i>, <b>-y</b> <i>iy</i>, <b>-z</b> <i>iz</i>, <b>-t</b> <i>it</i></dt> 
<dd>This tells <i>h5tovtk</i> to use a particular slice of a multi-dimensional dataset. e.g. <b>-x</b> uses the subset (with one less dimension) at an x index of <i>ix</i> (where the indices run from zero to one less than the maximum index in that direction). Here, x/y/z correspond to the first/second/third dimensions of the HDF5 dataset. The <b>-t</b> option specifies a slice in the last dimension, whichever that might be. See also the <b>-0</b> option to shift the origin of the x/y/z slice coordinates to the dataset center.</dd> 
<dt><b>-0</b></dt> 
<dd>Shift the origin of the x/y/z slice coordinates to the dataset center, so that e.g. -0 -x 0 (or more compactly -0x0) returns the central x plane of the dataset instead of the edge x plane. (<b>-t</b> coordinates are not affected.)</dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Use dataset <i>name</i> from the input files; otherwise, the first dataset from each file is used. Alternatively, use the syntax <i>HDF5FILE:DATASET</i>, which allows you to specify a different dataset for each file. You can use the <i>h5ls</i> command (included with hdf5) to find the names of datasets within a file.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2005 by the Massachusetts Institute of Technology.</p>
