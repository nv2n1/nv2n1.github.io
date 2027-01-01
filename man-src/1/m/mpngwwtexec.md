---
title: "mPNGWWTExec(1)"
name: "mpngwwtexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpngwwtexec/"
description: "mPNGWWTExec – None"
---

<p>mPNGWWTExec – None</p>
 <h2>SYNOPSIS</h2>
<p>mPNGWWTExec [-d lev] colorTable tileLevel baseName grayDir gray.hist pngDir</p><p>mPNGWWTExec -c [-d lev] trueColor tileLevel baseName blueTileDir blue.hist greenTileDir green.hist redTileDir red.hist pngDir</p><h2>DESCRIPTION</h2>
<p>Runs mViewer for all the tiles needed for a WWT TOAST set. FITS tile files should already have been generated using mProjWWTExec.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c</dt> 
<dd>Switches to color mode (different argument set)</dd> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to some level  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>colorTable</dt> 
<dd>The grayscale color table. See mViewer docs for details.</dd> 
<dt>tileLevel</dt> 
<dd>The depth of WWT TOAST tiles desired. This should be no bigger than the depth to which FITS files were created.</dd> 
<dt>baseName</dt> 
<dd>Base name for tiles. For instance, an output tile named &quot;planck3102.png&quot; has the base name &quot;planck&quot;.</dd> 
<dt>grayDir</dt> 
<dd>Directory containing grayscale FITS TOAST files, previously created with mProjWWTExec.</dd> 
<dt>gray.hist</dt> 
<dd>Histogram used for stretching grayscale FITS files, previously created with mHistogram.</dd> 
<dt>pngDir</dt> 
<dd>Directory for output PNGs.</dd> 
<dt>trueColor</dt> 
<dd>Color enhancement parameter. See mViewer docs for details; set to zero for no special enhancement.</dd> 
<dt>tileLevel</dt> 
<dd>The depth of WWT TOAST tiles desired. This should be no bigger than the depth to which FITS files were created.</dd> 
<dt>baseName</dt> 
<dd>Base name for tiles. For instance, an output tile named &quot;planck3102.png&quot; has the base name &quot;planck&quot;.</dd> 
<dt>blueDir</dt> 
<dd>Directory containing blue FITS TOAST files, previously created with mProjWWTExec.</dd> 
<dt>blue.hist</dt> 
<dd>Histogram used for stretching blue FITS files, previously created with mHistogram.</dd> 
<dt>greenDir</dt> 
<dd>Directory containing green FITS TOAST files, previously created with mProjWWTExec.</dd> 
<dt>green.hist</dt> 
<dd>Histogram used for stretching green FITS files, previously created with mHistogram.</dd> 
<dt>redDir</dt> 
<dd>Directory containing red FITS TOAST files, previously created with mProjWWTExec.</dd> 
<dt>red.hist</dt> 
<dd>Histogram used for stretching red FITS files, previously created with mHistogram.</dd>
</dl>
<p>pngDir Directory for output PNGs.</p>

 <h2>RESULT</h2>
<p>Like mProjWWTExec, this utility has a limitation: all the output files are put in a single directory. This may become unworkable if the tiles go deep enough. This shortcoming can be easily overcome but the details will depend on the details of the input data so we have opted for a simple initial approach.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, level=<i>level</i>, nimage=<i>count</i>]</dd> 
<dt>ERROR</dt> 
<dd>Problem with FITS file.</dd> 
<dt>ERROR</dt> 
<dd>Cannot find histogram file [<i>histfile</i>].</dd> 
<dt>ERROR</dt> 
<dd>[<i>dir</i>] is not a directory.</dd> 
<dt>ERROR</dt> 
<dd>Problem creating output PNG directory.</dd> 
<dt>ERROR</dt> 
<dd>Problem with output PNG directory.</dd> 
<dt>ERROR</dt> 
<dd><i>mViewer error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mPNGWWTExec -d 1 4 4 Planck fits gray.hist pngs</dt> 
<dd>[struct stat=&quot;OK&quot;, level=4, nimage=341]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
