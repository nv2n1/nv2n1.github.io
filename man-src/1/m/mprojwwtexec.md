---
title: "mProjWWTExec(1)"
name: "mprojwwtexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mprojwwtexec/"
description: "mProjWWTExec – None"
---

<p>mProjWWTExec – None</p>
 <h2>SYNOPSIS</h2>
<pre><code>mProjWWTExec [-d level] tileLevel input.fits baseName hdrDir tileDir</code></pre><h2>DESCRIPTION</h2>
<p>Runs mProjectQL for all the tiles needed for a WWT TOAST set. Headers for the reprojection should already have been generated using mHdrWWTExec. The base names for all tiles in a WWT TOAST set are the same, so that is needed as an argument, too.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to some level  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>tileLevel</dt> 
<dd>The depth of WWT TOAST tiles desired. This should be no bigger than the depth to which header files were created.</dd> 
<dt>input.fits</dt> 
<dd>Input image to be reprojected into WWT TOAST tile FITS images.</dd> 
<dt>baseName</dt> 
<dd>Base name for tiles. For instance, an output tile named &quot;planck3102.fits&quot; has the base name &quot;planck&quot;.</dd> 
<dt>hdrDir</dt> 
<dd>Directory with header templates. These will have names like &quot;tile3102.hdr&quot;.</dd> 
<dt>tileDir</dt> 
<dd>Directory for output images.  </dd>
</dl> <h2>RESULT</h2>
<p>This utility has two limitations. First, it assumes that all the tiles are reprojections of a single input FITS file. Montage has all the functions needed to use multiple inputs, even coadding across multiple images for any tile. Second, all the output files are put in a single directory. This may become unworkable if the tiles go deep enough. Both of these shortcoming can be easily overcome but the details will depend on the details of the input data so we have opted for a simple initial approach.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, level=<i>level</i>, nimage=<i>count</i>]</dd> 
<dt>ERROR</dt> 
<dd>Problem with FITS file.</dd> 
<dt>ERROR</dt> 
<dd>Cannot find/address header directory [<i>dir</i>].</dd> 
<dt>ERROR</dt> 
<dd>[<i>dir</i>] is not a directory.</dd> 
<dt>ERROR</dt> 
<dd>Problem creating output tile directory.</dd> 
<dt>ERROR</dt> 
<dd>Problem with output tile directory.</dd> 
<dt>ERROR</dt> 
<dd><i>mProjectQL error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mProjWWTExec 4 Planck857.fits planck hdrs fits</dt> 
<dd>[struct stat=&quot;OK&quot;, level=4, nimage=341]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
