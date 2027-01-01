---
title: "mHdrWWT(1)"
name: "mhdrwwt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhdrwwt/"
description: "mHdrWWT – None"
---

<p>mHdrWWT – None</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHdrWWT tileID hdrFile</code></pre><h2>DESCRIPTION</h2>
<p>Creates the header template for a specific WWT/TOAST tile. These tiles are not usually of any use except in serving the WWT interface, though the files are standard FITS and PNG so can be viewed that way if so desired. Tiles are identified by WWT tile ID (a Z-ordered quandrant digits string).</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>tileID</dt> 
<dd>For the top-level (all-sky) TOAST tile, the tileID is an empty string. For the next level down the sky is divided in four &quot;quadrants&quot; with the tileID being &quot;0&quot;, &quot;1&quot;, &quot;2&quot; and &quot;3&quot;. This proceeds to finer granularity, with tiles at the fifth level down having IDs like &quot;3102&quot;.</dd> 
<dt>hdrFile</dt> 
<dd>Output header file, normally having a name that includes the tileID (<i>e.g.</i>, &quot;planck.hdr&quot;, &quot;planck3102.hdr&quot;).  </dd>
</dl> <h2>RESULT</h2>
<p>Generates the specified header file, which will then be used by mProjectQL to reproject input data into TOAST tile FITS files (which in turn are converted by mViewer into TOAST tile PNG files). Normally, all this is only used in conjunction with the WWT interface.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, level=<i>level</i>, xtile=<i>i</i>, ytile=<i>j</i>]</dd> 
<dt>ERROR</dt> 
<dd>Invalid character in ID string (must be in [0,1,2,3])</dd> 
<dt>ERROR</dt> 
<dd>Cannot open output header file.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Tile IDs are in the form of a Z-ordered recursion. For informational purposes, the program also outputs the location of the tile in the &quot;x&quot; and &quot;y&quot; location it has in the array of tiles for its tile level.</p>
<dl> 
<dt>$ mHdrWWT &quot;3102&quot; planck3102.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, level=4, xtile=12, ytile=6]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
