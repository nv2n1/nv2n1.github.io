---
title: "mShrinkCube(1)"
name: "mshrinkcube"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mshrinkcube/"
description: "mShrinkCube – Reduce the size of a FITS cube"
---

<p>mShrinkCube – Reduce the size of a FITS cube</p>
 <h2>SYNOPSIS</h2>
<pre><code>mShrinkCube [-f] [-d level] [-h hdu] [-m factor] [-s statusfile] in.fits out.fits factor</code></pre><h2>DESCRIPTION</h2>
<p>A utility for reducing the size of a FITS cube, by averaging blocks of pixels by any factor spatially and by integer factors in the third dimension.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Fixed-size flag - specify output size of image, instead of the size of blocks of pixels to be averaged</dd> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-4).</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Use the specified FITS extension (default is to use the first HDU with image data)</dd> 
<dt>-m <i>factor</i></dt> 
<dd>The (positive integer) factor by which to compress the cube in the third (usually wavelength-related) dimension.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS cube</dd> 
<dt>out.fits</dt> 
<dd>Path to output FITS cube.</dd> 
<dt>factor</dt> 
<dd>Size of blocks, in (fractional) pixels, to average. File size will be reduced by 1/<i>factor</i> squared. If the -f (fixed-size) flag is used, <i>factor</i> is the desired width of the output image.  </dd>
</dl> <h2>RESULT</h2>
<p>[Normal mode]: FITS output image, reduced in size by a factor of (1/<i>factor</i>)^2 .</p>
<p>[Fixed-size mode]: FITS output image of width <i>factor</i></p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Image size <i>factor</i> cannot be interpreted as an real number</dd> 
<dt>ERROR</dt> 
<dd>Shrink factor <i>factor</i> cannot be interpreted as an real number</dd> 
<dt>ERROR</dt> 
<dd>[struct stat=&quot;ERROR&quot;, msg=</dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>n</i>) must be a non-negative integer</dd> 
<dt>ERROR</dt> 
<dd>Third axis compression factor (<i>n</i>) must be a positive integer</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>in.fits</i> missing of invalid FITS.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mShrinkCube final/out.fits final/out-lowres_5.fits 5</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
