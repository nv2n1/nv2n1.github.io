---
title: "h5topng(1)"
name: "h5topng"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5topng/"
description: "h5topng – generate PNG images from 2d slices of HDF5 files"
---

<p>h5topng – generate PNG images from 2d slices of HDF5 files</p> <h2>SYNOPSIS</h2>
<pre><code>h5topng [OPTION]... [HDF5FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>h5topng is a utility to generate images in PNG (Portable Network Graphics) format from two-dimensional slices of datasets in HDF5 files. It is designed for quick-and-dirty visualization of scientific data, and for batch processing thereof via shell scripts.</p>
<p>HDF5 is a free, portable binary format and supporting library developed by the National Center for Supercomputing Applications at the University of Illinois in Urbana-Champaign. A single <i>h5</i> file can contain multiple data sets; by default, <i>h5topng</i> takes the first dataset, but this can be changed via the <b>-d</b> option, or by using the syntax <i>HDF5FILE:DATASET</i>.</p>
<p>For a three- or four-dimensional dataset you must specify coordinates in one or two slice dimensions, respectively, to get a two-dimensional slice, via the <b>-xyzt</b> options. Yet more options control things like the colormap and magnification. Still, the most basic usage is something like 'h5topng foo.h5', which will output a file foo.png containing an image from the two-dimensional data in foo.h5.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help on the command-line options and usage.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and copyright info for h5topng.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output. This output includes the minimum and maximum values encountered in the data, which is useful to know for the <b>-mM</b> options.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Send PNG output to <i>file</i> rather than to the filename with .h5 replaced with .png (the default).</dd> 
<dt><b>-x</b> <i>ix</i>, <b>-y</b> <i>iy</i>, <b>-z</b> <i>iz</i>, <b>-t</b> <i>it</i></dt> 
<dd>This tells <i>h5topng</i> to use a particular slice of a multi-dimensional dataset. e.g. <b>-x</b> causes a yz plane (of a 3d dataset) to be used, at an x index of <i>ix</i> (where the indices run from zero to one less than the maximum index in that direction). Here, x/y/z correspond to the first/second/third dimensions of the HDF5 dataset. The <b>-t</b> option specifies a slice in the last dimension, whichever that might be. See also the <b>-0</b> option to shift the origin of the x/y/z slice coordinates to the dataset center. <p>Instead of specifying a single index as an argument to these options, you can also specify a range of indices in a Matlab-like notation: <i>start</i>:<i>step</i>:<i>end</i> or <i>start</i>:<i>end</i> (<i>step</i> defaults to 1). This loops over that slice index, from <i>start</i> to <i>end</i> in steps of <i>step</i>, producing a sequence of output PNG files (with the slice index appended to the filename, before the &quot;.png&quot;).</p> </dd> 
<dt><b>-0</b></dt> 
<dd>Shift the origin of the x/y/z slice coordinates to the dataset center, so that e.g. -0 -x 0 (or more compactly -0x0) returns the central x plane of the dataset instead of the edge x plane. (<b>-t</b> coordinates are not affected.)</dd> 
<dt><b>-X</b> <i>scalex</i>, <b>-Y</b> <i>scaley</i>, <b>-S</b> <i>scale</i></dt> 
<dd>Scale the x and y dimensions of the image by <i>scalex</i> and <i>scaley</i> respectively. The <b>-S</b> option scales both x and y. The default is to use scale factors of 1.0; i.e. the image has the same dimensions (in pixels) as the data. Linear interpolation is used to fill in the pixels when the scale factors are not 1.0.</dd> 
<dt><b>-s</b> <i>skewangle</i></dt> 
<dd>Skew the image by <i>skewangle</i> (in degrees) to the left or right. The result is a parallelogram, with the leftover space in the (square) image filled with either black or white pixels, depending upon the color map.</dd> 
<dt><b>-T</b></dt> 
<dd>Transpose the data (interchange the image axes). By default, the first (x) coordinate of the data corresponds to the columns, and the second (y) coordinate corresponds to the rows; transposition reverses this convention.</dd> 
<dt><b>-c <i>colormap</i></b></dt> 
<dd>Use a color map <i>colormap</i> rather than the default <b>gray</b> color map (a grayscale ramp from white to black). <i>colormap</i> is normally the name of one of the color maps provided with <i>h5topng</i> (in the /usr/share/h5utils/colormaps directory), or can instead be the name of a color-map file. <p>Three useful included color maps are <b>hot</b> (black-red-yellow-white, useful for intensity data), <b>bluered</b> (blue-white-red, useful for signed data), and <b>hsv</b> (a multi-color &quot;rainbow&quot;). If you use the <b>bluered</b> color map for signed data, you may also want to use the <b>-Z</b> option so that the center of the color scale (white) corresponds to zero.</p> <p>A color-map file is a sequence of whitespace-separated R G B A quadruples, where each value is in the range 0.0 to 1.0 and indicates the fraction of red/green/blue/alpha. (An alpha of 0 is transparent and of 1 is opaque; this is only used for the <b>-a</b> option, below.) The colors in the color map are linearly interpolated as necessary to provide a continuous color ramp.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>Reverse the ordering of the color map. You can also accomplish this by putting a &quot;-&quot; before the colormap name in the <b>-c</b> or <b>-a</b> option.</dd> 
<dt><b>-Z</b></dt> 
<dd>Center the color scale on the value zero in the data.</dd> 
<dt><b>-m</b> <i>min</i>, <b>-M</b> <i>max</i></dt> 
<dd>Normally, the bottom and top of the color map correspond to the minimum and maximum values in the data. Using these options, you can make the bottom and top of the color map correspond to <i>min</i> and <i>max</i> instead. Data values below or above this range will be treated as if they were <i>min</i> or <i>max</i> respectively. See also the <b>-Z</b> and <b>-R</b> options.</dd> 
<dt><b>-R</b></dt> 
<dd>When multiple files are specified, set the bottom and top of the color maps according to the minimum and maximum over all the data. This is useful to process many files using a consistent color scale, since otherwise the scale is set for each file individually.</dd> 
<dt><b>-C</b> <i>file</i>, <b>-b</b> <i>val</i></dt> 
<dd>Superimpose contour outlines from the first dataset in the <i>file</i> HDF5 file on all of the output images. (If the contour dataset does not have the same dimensions as the output data, it is peridically &quot;tiled&quot; over the output.) You can use the syntax <i>file:dataset</i> to specify a particular dataset within the file. The contour outlines are around a value of <i>val</i> (defaults to middle of value range in <i>file</i>).</dd> 
<dt><b>-A</b> <i>file</i>, <b>-a</b> <i>colormap</i>:<i>opacity</i></dt> 
<dd>Translucently overlay the data from the first dataset in the <i>file</i> HDF5 file, which should have the same dimensions as the input dataset, on all of the output images, using the colormap <i>colormap</i> with opacity (from 0 for completely transparent to 1 for completely opaque) <i>opacity</i> multiplied by the opacity (alpha) values in the colormap. (If the overlay dataset does not have the same dimensions as the output data, it is peridically &quot;tiled&quot; over the output.) You can use the syntax <i>file:dataset</i> to specify a particular dataset within the file. <p>Some predefined colormaps that work particularly well for this feature are <b>yellow</b> (transparent white to opaque yellow) <b>gray</b> (transparent white to opaque black), <b>yarg</b> (transparent black to opaque white), <b>green</b> (transparent white to opaque green), and <b>bluered</b> (opaque blue to transparent white to opaque red). You can prepend &quot;-&quot; to the colormap name to reverse the colormap order. (See also <b>-c</b>, above.) The default for <b>-a</b> is yellow:0.3 (yellow colormap multiplied by 30% opacity).</p> </dd> 
<dt><b>-d</b> <i>name</i></dt> 
<dd>Use dataset <i>name</i> from the input files; otherwise, the first dataset from each file is used. Alternatively, use the syntax <i>HDF5FILE:DATASET</i>, which allows you to specify a different dataset for each file. You can use the <i>h5ls</i> command (included with hdf5) to find the names of datasets within a file.</dd> 
<dt><b>-8</b></dt> 
<dd>Use 8-bit (indexed) color for the PNG output, instead of 24-bit (direct) color (the default). (This shrinks the image size slightly, with some degradation in quality.) Not supported in conjunction with the <b>-A</b> (translucent overlay) option.</dd>
</dl> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 2004 by the Massachusetts Institute of Technology.</p>
