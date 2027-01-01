---
title: "mRotate(1)"
name: "mrotate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrotate/"
description: "mRotate – Rotate a FITS image by an arbitrary angle"
---

<p>mRotate – Rotate a FITS image by an arbitrary angle</p>
 <h2>SYNOPSIS</h2>
<pre><code>mRotate [-d level] [-s statusfile] [-r rotang] in.fits out.fits [ra dec xsize [ysize]]</code></pre><h2>DESCRIPTION</h2>
<p>Rotates a FITS image by an arbitrary angle. This module is meant for quick-look only; it is not flux conserving.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Print out additional debugging information (<i>level</i> can be 1-3)</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of stdout.</dd> 
<dt>-r <i>rotang</i></dt> 
<dd>Provide an angle (in degrees) to rotate the image.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS image.</dd> 
<dt>out.fits</dt> 
<dd>Path to output (rotated) FITS image.</dd> 
<dt>ra dec xsize</dt> 
<dd>Center location and width (in degrees) of output image - optional. By default, entire input image area will be included in output image.</dd> 
<dt>ysize</dt> 
<dd>Height (in degrees) of output image, if a new center location and width are provided. Optional - defaults to <i>xsize</i>.  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;]</b></p>
<p>Output file will contain the same image as the input file, but rotated by <i>rotang</i> degrees. If a new center location and width were provided, the output image will be the &quot;subimage&quot; covering that area.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>No status file name given</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>No rotation angle given</dd> 
<dt>ERROR</dt> 
<dd>Rotation angle string is invalid: '<i>rotang</i>'</dd> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: '<i>level</i>'</dd> 
<dt>ERROR</dt> 
<dd>Debug level value cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>Invalid input file '<i>in.fits</i>'</dd> 
<dt>ERROR</dt> 
<dd>Invalid output file '<i>out.fits</i>'</dd> 
<dt>ERROR</dt> 
<dd>Center RA string (<i>ra</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Center Dec string (<i>dec</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>X size string (<i>xsize</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Y size string (<i>ysize</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Invalid 'x' size</dd> 
<dt>ERROR</dt> 
<dd>Invalid 'y' size</dd> 
<dt>ERROR</dt> 
<dd>Location is off image</dd> 
<dt>ERROR</dt> 
<dd>No pixels match output area</dd> 
<dt>ERROR</dt> 
<dd>No pixels match input area</dd> 
<dt>ERROR</dt> 
<dd>wcsinit() failed</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>in.fits</i> missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mRotate -r 90 in.fits out.fits</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
