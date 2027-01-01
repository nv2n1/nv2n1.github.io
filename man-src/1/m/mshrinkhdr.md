---
title: "mShrinkHdr(1)"
name: "mshrinkhdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mshrinkhdr/"
description: "mShrinkHdr – Make a FITS header from a template with different pixel scale"
---

<p>mShrinkHdr – Make a FITS header from a template with different pixel scale</p>
 <h2>SYNOPSIS</h2>
<pre><code>mShrinkHdr [-d][-s scale] template.hdr shrunken.hdr</code></pre><h2>DESCRIPTION</h2>
<p>There are two ways to generate &quot;thumbnail&quot; images. One is to build a full-resolution mosaic and shrink it down using mShrink to the scale desired. This process can be costly if the full resolution image is not desired (or not desired yet). It is much faster to mosaic at the scale of the thumbnail itself. One reason for doing this could be to evaluate whether th full-resolution mosaic is worth building at all.</p>
<p>mShrinkHdr is a simple utility that takes a FITS header template (such as might come out of mMakeHdr or mHdr) and make a new one at a differenc pixel scale. The default scale for this new header is 200 pixels, though the user can override this with any value.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd> <p>Turn on debugging.</p>  </dd> 
<dt>-s <i>scale</i></dt> 
<dd> <p>Set the size in pixels of the larger axis.</p>   </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>template.hdr</dt> 
<dd> <p>Original FITS header template.</p>  </dd> 
<dt>shrunken.hdr</dt> 
<dd> <p>&quot;Thumbnail&quot; FITS header template.</p>   </dd>
</dl> <h2>RESULT</h2>
<p>If successful, the result is a new FITS header template with a size and pixel scale appropriate to making a thumbnail mosaic.</p>

 <h2>MESSAGES</h2>
<dl> 
<dt>ERROR</dt> 
<dd>Cannot open output template file</dd> 
<dt>ERROR</dt> 
<dd>Bad template: <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mShrinkHdr region.hdr thumbnail.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
