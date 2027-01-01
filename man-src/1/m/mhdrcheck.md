---
title: "mHdrCheck(1)"
name: "mhdrcheck"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhdrcheck/"
description: "mHdrCheck – Check the validity of a FITS image's header"
---

<p>mHdrCheck – Check the validity of a FITS image's header</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHdrCheck [-s statusfile] img.fits</code></pre><h2>DESCRIPTION</h2>
<p><b>mHdrCheck</b> reads in the header from a FITS image (or an ASCII header template file) and checks to see if any header lines are invalid. If it finds one, it will print out a message stating which keyword is invalid and exit before checking the rest of the header. It will <i>not</i> report on multiple invalid values. If all value are correct, <b>mHdrCheck</b> will print out a &quot;Valid FITS/WCS&quot; message.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>img.fits</dt> 
<dd>Path of FITS file to be validated.  </dd>
</dl> <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>Valid WCS in FITS file.</dd> 
<dt>OK</dt> 
<dd>Valid FITS/WCS in header file.</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>File <i>filename</i> not found.</dd> 
<dt>ERROR</dt> 
<dd>File (<i>filename</i>) is not a FITS image</dd> 
<dt>ERROR</dt> 
<dd>FITS header lines cannot be greater than 80 characters</dd> 
<dt>ERROR</dt> 
<dd>No BITPIX keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No NAXIS keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No NAXIS1 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No NAXIS2 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CTYPE1 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CTYPE2 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CRPIX1 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CRPIX2 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CRVAL1 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CRVAL2 keyword in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CDELT1 keyword (or incomplete CD matrix) in FITS header</dd> 
<dt>ERROR</dt> 
<dd>No CDELT2 keyword (or incomplete CD matrix) in FITS header</dd> 
<dt>ERROR</dt> 
<dd>BITPIX keyword in FITS header not an integer</dd> 
<dt>ERROR</dt> 
<dd>Invalid BITPIX in FITS header (must be 8,16,32,64,-32 or -64)</dd> 
<dt>ERROR</dt> 
<dd>NAXIS keyword in FITS header not an integer</dd> 
<dt>ERROR</dt> 
<dd>NAXIS keyword in FITS header must be &gt;= 2</dd> 
<dt>ERROR</dt> 
<dd>NAXIS1 keyword in FITS header not an integer</dd> 
<dt>ERROR</dt> 
<dd>NAXIS1 keyword in FITS header must be &gt; 0</dd> 
<dt>ERROR</dt> 
<dd>NAXIS2 keyword in FITS header not an integer</dd> 
<dt>ERROR</dt> 
<dd>NAXIS2 keyword in FITS header must be &gt; 0</dd> 
<dt>ERROR</dt> 
<dd>CRPIX1 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CRPIX2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CRVAL1 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CRVAL2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CDELT1 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CDELT2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CROTA2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CD1_1 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CD1_2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CD2_1 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>CD2_2 keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>EQUINOX keyword in FITS header not a real number</dd> 
<dt>ERROR</dt> 
<dd>No WCS information (or not FITS header)</dd> 
<dt>ERROR</dt> 
<dd>Must have at least two dimensions</dd> 
<dt>ERROR</dt> 
<dd>Invalid projection</dd> 
<dt>ERROR</dt> 
<dd>Invalid NAXIS1</dd> 
<dt>ERROR</dt> 
<dd>Invalid NAXIS2</dd> 
<dt>ERROR</dt> 
<dd>CTYPE1 and CTYPE2 don't match</dd> 
<dt>ERROR</dt> 
<dd>Invalid CTYPE1</dd> 
<dt>ERROR</dt> 
<dd>Invalid CD matrix</dd> 
<dt>ERROR</dt> 
<dd>Invalid CDELT1</dd> 
<dt>ERROR</dt> 
<dd>Invalid CDELT2</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mHdrCheck input/badfits/bad-crota2.fits</dt> 
<dd>[struct stat=&quot;ERROR&quot;, msg=&quot;CROTA2 keyword in FITS header not a real number&quot;]</dd> 
<dt>$ mHdrCheck input/2mass.fits</dt> 
<dd>[struct stat=&quot;OK&quot;, msg=&quot;Valid FITS/WCS.&quot;]</dd> 
<dt>$ mHdrCheck input/badfits/bad-ctype.fits</dt> 
<dd> <p>[struct stat=&quot;ERROR&quot;, msg=&quot;Invalid projection&quot;]</p>   </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
