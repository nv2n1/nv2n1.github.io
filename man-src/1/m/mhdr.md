---
title: "mHdr(1)"
name: "mhdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhdr/"
description: "mHdr – Connect to the IRSA service to create a header template"
---

<p>mHdr – Connect to the IRSA service to create a header template</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHdr [-s system] [-e equinox] [-h height] [-p pixsize] [-r rotation] [-t 2mass-band] object|location width outfile</code></pre><h2>DESCRIPTION</h2>
<p>Connects to the IRSA service <b>HdrTemplate</b> to create a header template based on a location, size, resolution and rotation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s <i>system</i></dt> 
<dd> <p>Specify a coordinate system. Can be one of:</p> <p>&quot;equatorial&quot; or &quot;eq&quot; (default) &quot;ecliptic&quot; or &quot;ec&quot; &quot;galactic&quot; or &quot;ga&quot; &quot;supergalactic&quot; or &quot;sgal&quot;</p>  </dd> 
<dt>-e <i>equinox</i></dt> 
<dd> <p>Specify an equinox. Default is 2000.0</p> </dd> 
<dt>-h <i>height</i></dt> 
<dd>Height (y-axis) of area in degrees. Default is equal to <i>width</i></dd> 
<dt>-p <i>pixsize</i></dt> 
<dd>Size of a pixel (in arcsec); default is 1</dd> 
<dt>-r <i>rotation</i></dt> 
<dd>Rotation of image; default is 0</dd> 
<dt>-t <i>2mass-band</i></dt> 
<dd>If the data is 2MASS, the correct MAGZP will be added to the header.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>object|location</dt> 
<dd>Object string or coordinate location; should be in quotes if there are any spaces or special characters.</dd> 
<dt>width</dt> 
<dd>Width (x-axis) of area</dd> 
<dt>outfile</dt> 
<dd>Path to output header template  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, count=</b><i>header-lines</i><b>]</b><i></i></p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=<i>header-lines</i>]</dd> 
<dt>ERROR</dt> 
<dd>Can't open output file <i>outfile</i></dd> 
<dt>ERROR</dt> 
<dd>location parameter required</dd> 
<dt>ERROR</dt> 
<dd>width parameter required</dd> 
<dt>ERROR</dt> 
<dd>Invalid object/coordinates</dd> 
<dt>ERROR</dt> 
<dd>Couldn't find host irsa.ipac.caltech.edu</dd> 
<dt>ERROR</dt> 
<dd>Couldn't create socket</dd> 
<dt>ERROR</dt> 
<dd>irsa.ipac.caltech.edu: connect failed  </dd>
</dl> <h2>EXAMPLES</h2>
<p>If a user wants to create a mosaic centered on m31, 1 degree on each side, the first step is to create a header template that describes the desired mosaic:</p>
<dl> 
<dt>mHdr &quot;10.68469 +41.26904&quot; 1 m31.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, count=16]</dd>
</dl>
<p>Now <b>m31.hdr</b> can be used by other Montage modules to generate a mosaic.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
