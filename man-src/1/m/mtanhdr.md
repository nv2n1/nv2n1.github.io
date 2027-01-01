---
title: "mTANHdr(1)"
name: "mtanhdr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtanhdr/"
description: "mTANHdr – Determine if there would be an equivalent distorted TAN projection"
---

<p>mTANHdr – Determine if there would be an equivalent distorted TAN projection</p>
 <h2>SYNOPSIS</h2>
<pre><code>mTANHdr [-d] [-o order][-i maxiter][-t tolerance][-s statusfile] orig.hdr new.hdr</code></pre><h2>DESCRIPTION</h2>
<p>Analyzes a template file and determines if there would be an adequate equivalent distorted TAN projection, within a specified tolerance, and outputs the alternate header. This header can be used in conjunction with <b>mProjectPP</b> to produce a TAN plane image. This process is considerably faster than projecting with the general purpose tool <b>mProject</b>.</p>
<p>The output header is a FITS header template containing a TAN projection with polynomial focal plane distortions. (Link to an example output header)</p>
<p><b>mTANHdr</b> is most suitable for projections which can be approximated by tangent-plane projections (TAN, SIN, ZEA, STG, ARC), and is also therefore not suited for images covering large portions of the sky.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Print additional debugging information to stdout.</dd> 
<dt>-o <i>order</i></dt> 
<dd>Order of output header polynomial focal plane distortions (default = 4)</dd> 
<dt>-i <i>maxiter</i></dt> 
<dd>Maximum number of iteration attempts to produce header (default = 50)</dd> 
<dt>-t <i>tolerance</i></dt> 
<dd>Distortion tolerance value for acceptable output (default = 0.01)</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of stdout.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>orig.hdr</dt> 
<dd>Input FITS header</dd> 
<dt>new.hdr</dt> 
<dd>Path to output header to be created  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, fwdxerr=</b><i>fwdxerr</i><b>, fwdyerr=</b><i>fwdyerr</i><b>, fwditer=</b><i>iter</i><b>, revxerr=</b><i>revxerr</i><b>, revyerr=</b><i>revyerr</i><b>, reviter=</b><i>reviter</i><b>]</b><i></i></p>
<p>where <i>fwdxerr</i> and <i>fwdyerr</i> are the maximum errors along each axis found when projecting from the original image to the distorted header; <i>revxerr</i> and <i>revyerr</i> are the maximum errors along each axis found when projecting from the distorted header back to the original header; and <i>fwditer</i> and <i>reviter</i> are the number of iterations required in each direction to converge on a solution.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, fwdxerr=<i>fwdxerr</i>, fwdyerr=<i>fwdyerr</i>, fwditer=<i>iter</i>, revxerr=<i>revxerr</i>, revyerr=<i>revyerr</i>, reviter=<i>reviter</i>]</dd> 
<dt>ERROR</dt> 
<dd>-i (iterations) argument</dd> 
<dt>ERROR</dt> 
<dd>-o (order) argument</dd> 
<dt>ERROR</dt> 
<dd>-t (tolerance) argument</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Cannot open output template file <i>new.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>All points offscale in forward transform</dd> 
<dt>ERROR</dt> 
<dd>All points offscale in reverse transform</dd> 
<dt>ERROR</dt> 
<dd>Bad template: <i>orig.hdr</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd>Singular Matrix-1</dd> 
<dt>ERROR</dt> 
<dd>Singular Matrix-2</dd> 
<dt>ERROR</dt> 
<dd>Allocation failure in ivector()  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mTANHdr input/SIN_1.hdr alternate.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, fwdxerr=4.31068e-05, fwdyerr=4.42599e-05, fwditer=4, revxerr=1.22123e-05, revyerr=1.19694e-05, reviter=4]</dd>
</dl>
<p>The output header is a FITS header template containing a TAN projection with polynomial focal plane distortions: alternate.hdr</p>

 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
