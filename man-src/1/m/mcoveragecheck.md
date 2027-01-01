---
title: "mCoverageCheck(1)"
name: "mcoveragecheck"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcoveragecheck/"
description: "mCoverageCheck – Filter an image metadata table down to those records representing FITS files that overlap a footprint on the sky"
---

<p>mCoverageCheck – Filter an image metadata table down to those records representing FITS files that overlap a footprint on the sky</p>
 <h2>SYNOPSIS</h2>
<pre><code>mCoverageCheck [-s statusfile] in.tbl out.tbl -mode &lt;parameters&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mCoverageCheck</b> can be used to subset an image metadata table (containing FITS/WCS information or image corners) by determining which records in the table represent images that overlap with a region definition (box or circle in the sky) given on the command line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout</dd> 
<dt>-<i>mode</i></dt> 
<dd>Can be one of: <p>points (used to describe a convex polygon) box circle header (area is described in a header file) point (find images that overlap one particular point on the sky) cutout (operates like <i>box</i> mode, but returns metadata that represents what the input images would look like after being subset to exactly match the cutout area)</p>  </dd> 
<dt>in.tbl</dt> 
<dd>Input metadata table.</dd> 
<dt>out.tbl</dt> 
<dd>Output metadata table, to contain subset of in.tbl.</dd> 
<dt><i>parameters</i></dt> 
<dd>Depends on mode as following: <p><i>points</i>: <b>ra1 dec1 ra2 dec2 ... raN decN</b> (must be at least 3 vertices) <i>box</i>: <b>ra dec xsize [ysize [rotation]]</b></p> <p>where <i>ra, dec</i> is the center of the box, and <i>size</i> is in degrees. <i>circle</i>: <b>ra dec radius</b></p> <p>where <i>ra, dec</i> is the center of the circle, and <i>radius</i> is in degrees (default is 0, in which case it's treated like a point search). <i>point</i>: <b>ra dec</b> <i>header</i>: <b>region.hdr</b> (path to an ASCII header template that defines the region of interest) <i>cutout</i>: <b>ra dec xsize [ysize]</b></p> <p>where <i>ra, dec</i> is the center of the cutout area, and <i>size</i> is in degrees.</p>    </dd>
</dl> <h2>RESULT</h2>
<p>The output file <i>out.tbl</i> is created, with <i>nimages</i> records.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=<i>n</i>]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Invalid region definition mode: <i>string</i></dd> 
<dt>ERROR</dt> 
<dd>Too few vertices for region (must be at least three)</dd> 
<dt>ERROR</dt> 
<dd>Longitude <i>n</i> (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Latitude <i>n</i> (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Failed to find bounding polygon for points</dd> 
<dt>ERROR</dt> 
<dd>Too few arguments for box or cutout (must at least have center and size)</dd> 
<dt>ERROR</dt> 
<dd>Center RA string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Center Dec string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>X box size string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>X box size (<i>string</i>) must be a positive number</dd> 
<dt>ERROR</dt> 
<dd>Y box size string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Y box size (<i>string</i>) must be a positive number</dd> 
<dt>ERROR</dt> 
<dd>Box rotation string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Must give header file name</dd> 
<dt>ERROR</dt> 
<dd>Failed to find bounding polygon for points</dd> 
<dt>ERROR</dt> 
<dd>Too few arguments for circle (must at least have center)</dd> 
<dt>ERROR</dt> 
<dd>Circle radius string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Too few arguments for point (must have coordinates)</dd> 
<dt>ERROR</dt> 
<dd>Point RA string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Point Dec string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Error opening table <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>Cannot create output file <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>Need either WCS or corner columns.</dd> 
<dt>ERROR</dt> 
<dd>Failed to create wcs structure for record <i>n</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>As input, we use this table of 2MASS atlas images. The images in this table are in two &quot;clumps&quot; on the sky: 3 overlapping images separated by several degrees from the other 12 overlapping images. Here we will show several ways of isolating the group of 3 images.</p>
<dl> 
<dt>$ mCoverageCheck images.tbl circle.tbl -circle 262.78208 -35.03049 1.0</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;3&quot;]</dd> 
<dt>$ mCoverageCheck images.tbl box.tbl -box 262.84948 -34.81197 1.0</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;3&quot;]</dd> 
<dt>$ mCoverageCheck images.tbl points.tbl -points 263.3796 -34.48881 262.15127 -34.51032 262.90267 -35.38753</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;3&quot;]</dd> 
<dt>$ mCoverageCheck images.tbl point.tbl -point 262.78208 -35.03049</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;3&quot;]</dd>
</dl>
<p>Each of these methods results in this output table containing only 3 records out of the original 15.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
