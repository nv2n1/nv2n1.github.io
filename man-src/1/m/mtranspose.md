---
title: "mTranspose(1)"
name: "mtranspose"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtranspose/"
description: "mTranspose – Re-order axes of multi-dimensional data sets"
---

<p>mTranspose – Re-order axes of multi-dimensional data sets</p>
 <h2>SYNOPSIS</h2>
<pre><code>mTranspose [-d level] [-s statusfile] incube.fits outcube.fits [outaxis1 outaxis2 [outaxi3 [outaxis4]]]</code></pre><h2>DESCRIPTION</h2>
<p>Montage (and a lot of other software) find it hard to work with WCS information that are not connected to the first two axes in a datacube. Rather than over-complicate all the cube-related software we have opted for having this utility for transposing the data. The default for the program is to examine the cube and rearrange the data so the first two axes represent sky longitude and latitude but the user can optionally specify the order of the rearrangement themselves (this also allows transforming reprojected cubes back into the original order for use by other programs).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-3).</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>mTranspose output and errors will be written to <i>statusfile</i> instead of stdout.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>incube.fits</dt> 
<dd>Input FITS cube (3 or 4 dimensions).</dd> 
<dt>outcube.fits</dt> 
<dd>Output FITS cube.</dd> 
<dt>outaxis1 ... outaxis4</dt> 
<dd>The input axis numbers (1,2,3,4) in output order.  </dd>
</dl> <h2>RESULT</h2>
<p>mTranspose rearranges the data value so the axes are in a different order. As much as possible, the FITS header keywords are renamed accordingly but as it is not alway possible to identify which parameters have axis &quot;subscripts&quot; it may be necessary to manually modify the headera(<i>e.g.</i>, using mGetHdr / mPutHdr) after the fact.</p>
<dl> 
<dt>$ mTranspose in.fits out.fits 3 2 1 4</dt> 
<dd>[struct stat=&quot;OK&quot;, mindata=2234.5, maxdata=10234.4]  </dd>
</dl> <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat = &quot;OK&quot;, mindata=<i>value</i>, maxdata=<i>value</i>]</dd> 
<dt>ERROR</dt> 
<dd>No status file name given</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: '<i>string</i>'</dd> 
<dt>ERROR</dt> 
<dd>Debug level value cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>Invalid input file '<i>string</i>'</dd> 
<dt>ERROR</dt> 
<dd>Invalid output file '<i>string</i>'</dd> 
<dt>ERROR</dt> 
<dd>Axis ID 1 cannot be interpreted as an integer.</dd> 
<dt>ERROR</dt> 
<dd>Axis ID 2 cannot be interpreted as an integer.</dd> 
<dt>ERROR</dt> 
<dd>Axis ID 3 cannot be interpreted as an integer.</dd> 
<dt>ERROR</dt> 
<dd>Axis ID 4 cannot be interpreted as an integer.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i></dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i>  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
