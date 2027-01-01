---
title: "mArchiveList(1)"
name: "marchivelist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marchivelist/"
description: "mArchiveList – Retrieve a list of archive images from the IRSA server"
---

<p>mArchiveList – Retrieve a list of archive images from the IRSA server</p>
 <h2>SYNOPSIS</h2>
<pre><code>mArchiveList survey band object|location width height outfile</code></pre><h2>DESCRIPTION</h2>
<p>Given a location on the sky, archive name, and size in degrees, contact the IRSA server to retrieve a list of archive images. The list contains enough information to support mArchiveGet downloads.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt>survey</dt> 
<dd>Can be one of: <p>2MASS DSS SDSS DPOSS</p>  </dd> 
<dt>band</dt> 
<dd>Case insensitive - can be one of: <p>(2MASS) j, h, k (SDSS) u, g, r, i, z (DPOSS) f, j, n (DSS) DSS1, DSS1R, DSS1B, DSS2, DSS2B, DSS2R, DSS2IR</p>    </dd> 
<dt>object|location</dt> 
<dd>Object name or coordinate string to be resolved by NED (if string includes spaces, must be surrounded by double quotes)</dd> 
<dt>width</dt> 
<dd>Width of area of interest, in degrees</dd> 
<dt>height</dt> 
<dd>Height of area of interest, in degrees</dd> 
<dt>outfile</dt> 
<dd>Path to output table  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, count=</b><i>num-images</i><b>]</b><i></i></p>
<p><b>outfile</b> is an ASCII table of image metadata for the region and survey of interest. The last column in the table is a URL that <b>mArchiveGet</b> can use to retrieve the image.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=<i>num-files</i>]</dd> 
<dt>ERROR</dt> 
<dd>Can't open output file <i>outfile</i></dd> 
<dt>ERROR</dt> 
<dd><i>Error message from IRSA's ImgList service</i></dd> 
<dt>ERROR</dt> 
<dd>Couldn't find host <i>hostname</i></dd> 
<dt>ERROR</dt> 
<dd>Couldn't create socket()</dd> 
<dt>ERROR</dt> 
<dd><i>hostname</i>: connect failed  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To retrieve metadata and file handles for 2MASS J-band images, covering a half-degree by half-degree area around m31:</p>
<dl> 
<dt>mArchiveList 2mass j m31 0.5 0.5 2mass_m31_j.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=18]</dd>
</dl>
<p>Output file: <b>2mass_m31_j.tbl</b>.</p>
<p>To retrieve GPFS file handles for SDSS u-band images:</p>
<dl> 
<dt>mArchiveList -s gpfs sdss u m101 0.2 0.2 sdss_m101_u.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=16]</dd>
</dl>
<p>Output file: <b>sdss_m101_u.tbl</b>.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
