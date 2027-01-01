---
title: "mHdrWWTExec(1)"
name: "mhdrwwtexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhdrwwtexec/"
description: "mHdrWWTExec – None"
---

<p>mHdrWWTExec – None</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHdrWWTExec [-d level] tileLevel hdrDir</code></pre><h2>DESCRIPTION</h2>
<p>Runs <b>mHdrWWT</b> to create all the header template file needed for WWT TOAST tiles down to a specified level.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>tileLevel</dt> 
<dd>The depth to which the tiles are created. Level 0 is just produces the all-sky header, 1 is that plus the four main quadrants, <i>etc.</i>. Level 4 produces files like &quot;tile3102.hdr&quot;.</dd> 
<dt>hdrDir</dt> 
<dd>Output directory for the header files.  </dd>
</dl> <h2>RESULT</h2>
<p>The set of header files.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, level=<i>n</i>, nheader=<i>nheader</i>]</dd> 
<dt>ERROR</dt> 
<dd>Problem creating output header directory.</dd> 
<dt>ERROR</dt> 
<dd>Problem with output header directory.</dd> 
<dt>ERROR</dt> 
<dd>[<i>hdrDir</i>] is not a directory.</dd> 
<dt>ERROR</dt> 
<dd><i>mHdrWWT error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mHdrWWTExec 4 hdrs</dt> 
<dd>[struct stat=&quot;OK&quot;, level=4, nheader=341]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
