---
title: "mTileImage(1)"
name: "mtileimage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtileimage/"
description: "mTileImage – Create a set of tiled images or header templates from a FITS file or header"
---

<p>mTileImage – Create a set of tiled images or header templates from a FITS file or header</p>
 <h2>SYNOPSIS</h2>
<pre><code>mTileHdr [-d] [-s statusfile] orig.hdr new.hdr nx ny ix iy [xpad [ypad]]</code></pre><h2>DESCRIPTION</h2>
<p>Takes a header template file and creates another which represents one of a regular set of tiles covering the original. The user specifies the tile gridding and which tile is desired.</p>
<p>Only the NAXIS and CRVAL keyword lines are changed (pixel size and reference point location); all other keyword values will be inherited from the input header.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turns on debugging.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>orig.hdr</dt> 
<dd>ASCII header template from which to derive tiled headers</dd> 
<dt>new.hdr</dt> 
<dd>Path to output header</dd> 
<dt>nx</dt> 
<dd>Number of tiles in the x-direction</dd> 
<dt>ny</dt> 
<dd>Number of tiles in the y-direction</dd> 
<dt>ix</dt> 
<dd>Integer identifying the x location of the output tile on the grid (counting from 0)</dd> 
<dt>iy</dt> 
<dd>Integer identifying the y location of the output tile on the grid (counting from 0)</dd> 
<dt>xpad</dt> 
<dd>Number of pixels to overlap tiles in the x direction (optional; default is 0)</dd> 
<dt>ypad</dt> 
<dd>Number of pixels to overlap tiles in the y direction (optional; default is 0)  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, naxis1=</b><i>xsize</i><b>, naxis1=</b><i>ysize</i><b>, crpix1=</b><i>xref</i><b>, crpix2=</b><i>yref</i><b>]</b><i></i></p>
<p>Where <i>xsize</i> and <i>ysize</i> are the x and y dimensions of the image described by the output header, and <i>crpix1</i> and <i>crpix2</i> are the new offset from the original reference pixel on the sky.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, naxis1=<i>xsize</i>, naxis2=<i>ysize</i>, crpix1=<i>xref</i>, crpix2=<i>yref</i>]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>(nx,ny) have to be positive integers and (ix,iy) have to be in the range (0..nx-1, 0..ny-1)</dd> 
<dt>ERROR</dt> 
<dd>Cannot open output template <i>new.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>Bad template:<i>orig.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>Bad template:<i>new.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>template.hdr is 850x850 pixels, and we want to generate the center tile out of 9 (3 by 3):</p>
<dl> 
<dt>$ mTileHdr template.hdr tile_1_1.hdr 3 3 1 1</dt> 
<dd>[struct stat=&quot;OK&quot;, naxis1=283, naxis2=283, crpix1=-283, crpix2=-283]</dd>
</dl>
<p>tile_1_1.hdr has the same reference location and pixel scale as the input header, but a new pixel offset (CRPIX) and size (NAXIS).</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
