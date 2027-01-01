---
title: "mPutHdr(1)"
name: "mputhdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mputhdr/"
description: "mPutHdr – Replace a FITS image's header with one from an ASCII header template"
---

<p>mPutHdr – Replace a FITS image's header with one from an ASCII header template</p>
 <h2>SYNOPSIS</h2>
<pre><code>mPutHdr [-d level] [-s statusfile] [-h hdu] in.fits out.fits hdr.template</code></pre><h2>DESCRIPTION</h2>
<p>Replaces the header of the input file with one supplied by the user.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turns on debugging to the specified level (this version only supports level &quot;1&quot;).</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Write to the specified FITS extnension (HDU).  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>in.fits</i></dt> 
<dd>Input FITS file.</dd> 
<dt><i>out.fits</i></dt> 
<dd>Path to output FITS file (with new header)</dd> 
<dt>hdr.template</dt> 
<dd>ASCII header template to write into <i>out.fits</i>.  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;]</b></p>
<p>Creates FITS file <b>out.fits</b> which contains the same data as <b>in.fits</b>, but has the contents of <b>template.hdr</b> as its header in the specified extension (default 0, or primary extension). <i>numlines</i> is the number of FITS header lines found in the input header template.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>hdu</i>) must be a non-negative integer</dd> 
<dt>ERROR</dt> 
<dd>Not enough memory for output data image array.</dd> 
<dt>ERROR</dt> 
<dd>Input wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>After running <b>mGetHdr</b> to write the contents of a FITS header to a file, we can edit that file to make corrections (remove extraneous lines, add HISTORY lines, etc). Then, to write a file with the fixed header:</p>
<dl> 
<dt>$ mPutHdr acs.fits acs_out.fits acs_fixed.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
