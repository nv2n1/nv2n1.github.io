---
title: "mSubCube(1)"
name: "msubcube"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msubcube/"
description: "mSubCube – Create a subimage of a cube"
---

<p>mSubCube – Create a subimage of a cube</p>
 <h2>SYNOPSIS</h2>
<p>mSubCube [-d] [-D3 index-selection-string] [-D4 index-selection-string] [-a] [-h hdu] [-s statusfile] in.fits out.fits ra dec xsize [ysize]</p><p>mSubCube -p [-d] [-D3 index-selection-string] [-D4 index-selection-string] [-h hdu] [-s statusfile] in.fits out.fits xstartpix ystartpix xpixsize [ypixsize]</p><h2>DESCRIPTION</h2>
<p>Creates a subimage (or &quot;cutout&quot;) of a FITS file. Note that in &quot;normal&quot; mode, all the parameters (location and size) are in degrees; in pixel (-p) mode, all of them are in pixels.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turns on debugging.</dd> 
<dt>-D3</dt> 
<dd>This argument is a string (quoted if it contain spaces) defining the subset of indices desired. The string has the form of an ordered set of comma-separated values, which each value is either an index or a range of indices. For instance, &quot;2, 4:46, 58, 101:120&quot; would copy dimension three planes 2, 4 through 46, 58 and 101 through 120 to the output cube. Note that these numbers refer to indices in a FITS cube, so are one-offset, not zero. Attempts to go outside the available data result in an error.</dd> 
<dt>-D4</dt> 
<dd>The same sort of thing as -D3, but for the fourth dimension.</dd> 
<dt>-a</dt> 
<dd>All pixels - Force retrieval of whole image (useful to extract an entire HDU)</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Operate on the specified FITS header extension (HDU)</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout</dd> 
<dt>-p</dt> 
<dd>Pixel mode - create subimage using pixel locations, instead of a location on the sky  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS file.</dd> 
<dt>out.fits</dt> 
<dd>Path to output FITS file.</dd> 
<dt>ra</dt> 
<dd>In normal mode, RA of center of output image.</dd> 
<dt>dec</dt> 
<dd>In normal mode, declination of center of output image.</dd> 
<dt>xstartpix</dt> 
<dd>In pixel mode, pixel along the x-axis where the cutout image will begin</dd> 
<dt>ystartpix</dt> 
<dd>In pixel mode, pixel along the y-axis where the cutout image will begin</dd> 
<dt>xsize</dt> 
<dd>In normal mode, width of output image in degrees.</dd> 
<dt>ysize</dt> 
<dd>In normal mode, height of output image in degrees (default is equal to <i>xsize</i>.</dd> 
<dt>xpixsize</dt> 
<dd>In pixel mode, width of output image in pixels</dd> 
<dt>ypixsize</dt> 
<dd>In pixel mode, height of output image in pixels (default is equal to <i>xpixsize</i>  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, content=&quot;</b><i>blank, flat or normal</i><b>&quot;]</b><i></i></p>
<p>The content keyword indicates whether all pixels where NaN (blank), all pixels were the same value (flat), or the image appears to be normal.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, content=&quot;<i>blank, flat or normal</i>&quot;]</dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>hdu</i>) must be a non-negative integer</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Center RA string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Center Dec string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>X size string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Y size string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Invalid 'x' size</dd> 
<dt>ERROR</dt> 
<dd>Invalid 'y' size</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>filename</i> missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd>Cannot find HDU <i>hdu</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd>Location is off image</dd> 
<dt>ERROR</dt> 
<dd>Region outside image</dd> 
<dt>ERROR</dt> 
<dd>No pixels match area.</dd> 
<dt>ERROR</dt> 
<dd>Can't create output file: <i>out.fits</i></dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mSubCube image1.fits subimage.fits 307.9 37.29 .01 .01</dt> 
<dd>[struct stat=&quot;OK&quot;, content=&quot;normal&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
