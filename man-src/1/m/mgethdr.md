---
title: "mGetHdr(1)"
name: "mgethdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgethdr/"
description: "mGetHdr – Retrieve the header from a FITS image"
---

<p>mGetHdr – Retrieve the header from a FITS image</p>
 <h2>SYNOPSIS</h2>
<pre><code>mGetHdr [-d] [-h hdu] [-s statusfile] img.fits img.hdr</code></pre><h2>DESCRIPTION</h2>
<p>Reads in the header from a FITS image and prints it out to a text file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turns on debugging.</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Retrieve the header from the Fits extension given by <i>hdu</i>. &quot;0&quot; indicates the primary FITS extension, and is the default used by <b>mGetHdr</b>.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>img.fits</i></dt> 
<dd>Path to FITS image from which to retrieve the header.</dd> 
<dt>img.hdr</dt> 
<dd>Path to text file where FITS header should be written.  </dd>
</dl> <h2>RESULT</h2>
<p>Creates output file <b>img.hdr</b> which is a text copy of the FITS header from the input image.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, ncard=nrows]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>hdu</i>) must be a non-negative integer</dd> 
<dt>ERROR</dt> 
<dd>Can't open output header file.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Running <b>mGetHdr</b> on a 2MASS Atlas image:</p>
<dl> 
<dt>$ mGetHdr 2mass.fits test.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, ncard=112]</dd>
</dl>
<p>This creates the text file <b>test.hdr</b>.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
