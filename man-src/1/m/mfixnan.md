---
title: "mFixNaN(1)"
name: "mfixnan"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfixnan/"
description: "mFixNaN – Replace a particular set of values in a FITS image with NaNs (or vice-versa)"
---

<p>mFixNaN – Replace a particular set of values in a FITS image with NaNs (or vice-versa)</p>
 <h2>SYNOPSIS</h2>
<pre><code>mFixNaN [-d level] [-v NaN-value] in.fits out.fits [minblank maxblank]</code></pre><h2>DESCRIPTION</h2>
<p>Converts NaNs found in the image to some other value (given by the user), <i>or</i> converts a range of supplied values into NaNs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turn on debugging to the specified level (1-3)</dd> 
<dt>-b</dt> 
<dd>Check for non-physical boundary area (<i>e.g.</i> the corners of an Aitoff image) and correct them.</dd> 
<dt>-v <i>NaN-value</i></dt> 
<dd>Value to use in place of any NaNs  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS image file</dd> 
<dt>out.fits</dt> 
<dd>Path of output FITS file. To run in &quot;count&quot; mode without creating an output file, use a dash (&quot;-&quot;) for this argument.</dd> 
<dt>minblank maxblank</dt> 
<dd>If the &quot;-v&quot; switch is not used, <b>mFixNaN</b> will replace all pixel values between <i>minblank</i> and <i>maxblank</i> with NaN.  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, rangeCount=</b><i>rangeCount</i><b>, nanCount=</b><i>nanCount</i><b>]</b><i></i></p>
<p><i>rangeCount</i> is the number of pixels that were found between <i>minblank</i> and <i>maxblank</i>, if they were specified. If not (i.e., NaNs were removed and replaced with <i>value</i>), <i>nanCount</i> is the number of NaNs removed.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, rangeCount=<i>rangeCount</i>, nanCount=<i>nanCount</i>&quot;]</dd> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: <i>level</i></dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: <i>level</i></dd> 
<dt>ERROR</dt> 
<dd>Debug level string cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>No value given for NaN conversion</dd> 
<dt>ERROR</dt> 
<dd>NaN conversion value string is invalid: '<i>NaN-value</i>'</dd> 
<dt>ERROR</dt> 
<dd>Invalid input file '<i>in.fits</i>']</dd> 
<dt>ERROR</dt> 
<dd>min blank value string is not a number</dd> 
<dt>ERROR</dt> 
<dd>max blank value string is not a number</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>in.fits</i> missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>A FITS image with BITPIX -64 (double-precision floating point) was generated without using NaNs; all &quot;blank&quot; pixels are represented by very small negative numbers. This can throw off initial attempts to display the image with a proper stretch, and does not conform to the FITS standard. To replace all those &quot;blank&quot; pixels with NaNs:</p>
<dl> 
<dt>mFixNaN original.fits NaN.fits -4.61169e32 -4.61169e10</dt> 
<dd>[struct stat=&quot;OK&quot;, rangeCount=1321, nanCount=0]</dd>
</dl>
<p>To convert those NaNs back into a single pixel value:</p>
<dl> 
<dt>mFixNaN -v -4.6e32 NaN.fits blankval.fits</dt> 
<dd>[struct stat=&quot;OK&quot;, rangeCount=0, nanCount=1321]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
