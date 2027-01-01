---
title: "mPix2Coord(1)"
name: "mpix2coord"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpix2coord/"
description: "mPix2Coord – Output the sky location corresponding to a pixel coordinate"
---

<p>mPix2Coord – Output the sky location corresponding to a pixel coordinate</p>
 <h2>SYNOPSIS</h2>
<pre><code>mPix2Coord [-d] template.hdr ixpix jypix</code></pre><h2>DESCRIPTION</h2>
<p>Takes an image FITS header template and a pixel (x,y) coordinate, and outputs the corresponding sky location. Newer mExamine can do the same and more for real image files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Print out additional debugging information  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>template.hdr</dt> 
<dd>ASCII header template describing the image (either a FITS image, or a JPEG file created from the FITS file)</dd> 
<dt>ixpix</dt> 
<dd>X coordinate (pixel location) on image</dd> 
<dt>jypix</dt> 
<dd>Y coordinate (pixel location) on image  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, lon=</b><i>ra</i><b>, lat=</b><i>dec</i><b>]</b><i></i></p>
<p>where <i>ra, dec</i> are the sky coordinates that correspond to the input pixel.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, lon=<i>ra</i>, lat=<i>dec</i>]</dd> 
<dt>ERROR</dt> 
<dd>Bad template: <i>template.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To find out what the coordinates are at the <i>100,130</i> pixel on an image defined by <b>template.hdr</b>:</p>
<dl> 
<dt>$ mPix2Coord template.hdr 100 130</dt> 
<dd>[struct stat=&quot;OK&quot;, lon=0.027777, lat=0.036110]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
