---
title: "mBackground(1)"
name: "mbackground"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbackground/"
description: "mBackground – Remove a background plane from a FITS image"
---

<p>mBackground – Remove a background plane from a FITS image</p>
 <h2>SYNOPSIS</h2>
<p>mBackground [-d level] [-n(o-areas)] [-s statusfile] in.fits out.fits A B C</p><p>mBackground [-t] [-d level] [-n(o-areas)] [-s statusfile] in.fits out.fits images.tbl corrfile.tbl</p><h2>DESCRIPTION</h2>
<p>Remove a background plane from a FITS image. The background correction applied to the image is specified as Ax+By+C, where (x,y) is the pixel coordinate using the image center as the origin, and (A,B,C) are the background plane parameters specified as linear coefficients.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level.</dd> 
<dt>-n</dt> 
<dd>Indicates that no area images are present (assumes equal weighting for each data pixel)</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>mBackground output and errors will be written to <i>statusfile</i> instead of stdout.</dd> 
<dt>-t</dt> 
<dd>Run in table mode. Starts a group of mBackground runs in parallel, reading off the same pair of tables to determine which files and background corrections to work with. Recommended for running only on grids or parallel processors.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS file</dd> 
<dt>out.fits</dt> 
<dd>Output FITS file</dd> 
<dt>A B C</dt> 
<dd>Corrections (as given by mFitplane or mFitExec)</dd> 
<dt>images.tbl</dt> 
<dd>When run as part of a GRID processing job, mBackground requires the image metadata table to retrieve the filenames of images.</dd> 
<dt>corrections.tbl</dt> 
<dd>When run as part of a GRID processing job, mBackground requires a table of corrections (from mFitplane and mFitExec) to apply to the corresponding image (from images.tbl).  </dd>
</dl> <h2>RESULT</h2>
<p>Output FITS image with background subtraction applied.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat = &quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>No status file name given</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: <i>string</i></dd> 
<dt>ERROR</dt> 
<dd>Debug level value cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>Invalid input file <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>Invalid output file <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>A coefficient string is not a number</dd> 
<dt>ERROR</dt> 
<dd>B coefficient string is not a number</dd> 
<dt>ERROR</dt> 
<dd>C coefficient string is not a number</dd> 
<dt>ERROR</dt> 
<dd>Invalid image metadata file: <i>images.tbl</i></dd> 
<dt>ERROR</dt> 
<dd>Image table needs columns cntr and fname</dd> 
<dt>ERROR</dt> 
<dd>Hit end of image table without finding file name</dd> 
<dt>ERROR</dt> 
<dd>Need columns: id,a,b,c in corrections file</dd> 
<dt>ERROR</dt> 
<dd>Hit end of corrections table without finding data</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error message</i></dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is sample output from <b>mFitplane</b> for a FITS image, <b>in.fits</b>: [struct stat=&quot;OK&quot;, a=-0.000144415, b=-0.000133642, c=-31.8984, crpix1=758.5, crpix2=-1032, xmin=-758.5, xmax=-349.5, ymin=1032, ymax=1498, xcenter=-555.007, ycenter=1265.26, rms=0.576727]</p>
<p>We use the plane coefficients calculated by <b>mFitplane</b> to subtract the background from the image:</p>
<dl> 
<dt>$ mBackground projdir/in.fits bg_removed/in.fits -0.000144415 -0.000133642 -31.8984</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
