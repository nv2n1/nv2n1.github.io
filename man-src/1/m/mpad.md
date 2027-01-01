---
title: "mPad(1)"
name: "mpad"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpad/"
description: "mPad – None"
---

<p>mPad – None</p>
 <h2>SYNOPSIS</h2>
<pre><code>mPad [-nowcs][-d level][-val NaN-value][-bar xmin xmax ymin ymax histfile] in.fits out.fits left right top bottom</code></pre><h2>DESCRIPTION</h2>
<p>Occasionally we want to pad the border of an image so that there is room for annotation, a color bar, or just for visual effect. mPad does this and if a color bar is desired it adds one (wherever the user specifies, which might be in the pad or might be over the image).</p>
<p>The pad around the edges is filled with NULLS (which will be rendered the same as the minimum in the color table but mJPEG/mViewer). However the user can optionally have NULLs translated to another value with the &quot;-val&quot; argument.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-nowcs</dt> 
<dd> <p>If the image has WCS values in the header, these need to be adjusted to compensate for the padding. This flag is used to tell the software that the image does not contain WCS keywords so not to try.</p>  </dd> 
<dt>-d <i>level</i></dt> 
<dd> <p>Set debugging level (default none)</p>  </dd> 
<dt>-val <i>NaN-value</i></dt> 
<dd> <p>Value to which NULL pixels should be converted.</p>  </dd> 
<dt>-bar <i>xmin xmax</i></dt> 
<dd> <p>ymin ymax</p> <p>histfile<i></i></p> <p>Adding a color bar as part of the image is a little trickier than it might at first seem.</p> <p>A color bar is a rectangular region of pixels whose data values are set so that it gives the impression of the lookup-table used to render the image. To do this, we need the image histogram that mViewer (or whatever renderer) would use when displaying the data.</p> <p>The easiest way to do this is to 1) use mHistogram to generate the stretchl 2) use mPad to add the pixel array (usually in a pad added around the outside of the image(; and 3) use mViewer with the same pre-build histogram to render the image.</p>   </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd> <p>Original FITS image.</p>  </dd> 
<dt>out.fits</dt> 
<dd> <p>Padded FITS image.</p>  </dd> 
<dt>left right top bottom</dt> 
<dd> <p>Number of pixels with which to pad the four sides of the image.</p>   </dd>
</dl> <h2>RESULT</h2>
<p>If successful, the result is a new image almost identical to the original but padded around the edges and possibly containing an embedded color bar. When sent to mViewer, that tool can optionally add annotation to the bar.</p>

 <h2>MESSAGES</h2>
<dl> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd>Debug level value cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>Not enough information given to draw color bar</dd> 
<dt>ERROR</dt> 
<dd>Bar X min string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd>Bar X max string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd>Bar Y min string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd>Bar Y max string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd>Cannot open histogram file <i>badfile</i></dd> 
<dt>ERROR</dt> 
<dd>No value given for NaN conversion</dd> 
<dt>ERROR</dt> 
<dd>NaN conversion value string is invalid: '<i>badstring</i>'</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i></dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>(mHistogram -file SDSS_r.fits -2s max gaussian-log -out SDSS_r.hist)</dt> 
<dd> <p>mPad -bar -100 -50 50 -50 SDSS_r.hist SDSS_r.fits sdss.fits 50 250 50 50 [struct stat=&quot;OK&quot;]</p>  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
