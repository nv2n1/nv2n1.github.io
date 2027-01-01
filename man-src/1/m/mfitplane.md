---
title: "mFitplane(1)"
name: "mfitplane"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfitplane/"
description: "mFitplane – Use least squares to fit a plane to an image"
---

<p>mFitplane – Use least squares to fit a plane to an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>mFitplane [-b border] [-d level] [-s statusfile] in.fits</code></pre><h2>DESCRIPTION</h2>
<p>Uses least squares to fit a plane (excluding outlier pixels) to an image. It is used on the difference images generated using <b>mDiff</b> or <b>mDiffExec</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-b <i>border</i></dt> 
<dd>Number of border pixels to ignore at edges of image.</dd> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-3).</dd> 
<dt>-l</dt> 
<dd>Level only: don't fit a slope; just get a zero level.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of stdout.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS file is a difference file between two other FITS files, as can be generated using <b>mDiff</b>.  </dd>
</dl> <h2>RESULT</h2>
<p>The plane fit to the image is of the form:</p>

<p><b></b> <b>fit = </b><i>A</i><b>*x + </b><i>B</i><b>*y + </b><i>C</i><b></b><i></i></p>
<p>where x is the &quot;horizontal&quot; pixel offset from CRPIX1 in the FITS header and y is the &quot;vertical&quot; offset from CRPIX2. Since all reprojected images use the same reference pixel, this is a uniform definition for x,y for the whole image set.</p>
<p>The fitting is a simple least squares, with an iterative loop to exclude points more than 2 sigma (sigma defined as the rms from the previous loop).</p>
<p>The <i>rms</i> output is the value computed above. The <i>xmin, ... ymax</i> output correspond to the range of x,y values found while fitting. The rms is for information only but the <i>xmin, ... ymax</i> are used in the background fitting (mBgModel). <i>crpix1</i> and <i>crpix2</i> are the reference pixels for each axis, as determined from the FITS header.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, a=<i>A</i>, b=<i>B</i>, c=<i>C</i>, crpix1=<i>crpix1</i>, crpix2=<i>crpix2</i>, xmin=<i>xmin</i>, xmax=<i>xmax</i>, ymin=<i>ymin</i>, ymax=<i>ymax</i>, xcenter=<i>xcenter</i>, ycenter=<i>ycenter</i>, npixel=<i>npixel</i>, rms=<i>rms</i>, boxx=<i>boxx</i>, boxy=<i>boxy</i>, boxwidth=<i>boxwidth</i>, boxheight=<i>boxheight</i>, boxang=<i>boxang</i>]</dd> 
<dt>ERROR</dt> 
<dd>Argument to -b (<i>string</i>) cannot be interpreted as an integer</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Image file <i>filename</i> missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i></dd> 
<dt>ERROR</dt> 
<dd><i>general error</i></dd> 
<dt>WARNING</dt> 
<dd>Too few pixels to fit</dd> 
<dt>WARNING</dt> 
<dd>Too few pixels for bounding box</dd> 
<dt>WARNING</dt> 
<dd>Singular Matrix-1</dd> 
<dt>WARNING</dt> 
<dd>Singular Matrix-2</dd> 
<dt>WARNING</dt> 
<dd>allocation failure in ivector()  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mFitplane 2mass-atlas-990322n-j0640266.fits</dt> 
<dd>[struct stat=&quot;OK&quot;, a=-8.9198e-11, b=-2.54173e-10, c=5.24277e-05, crpix1=808, crpix2=212.5, xmin=-808, xmax=167, ymin=-210.5, ymax=638.5, xcenter=-320.871, ycenter=213.014, npixel=314299, rms=0.393003, boxx=-320.92, boxy=212.424, boxwidth=835.421, boxheight=509.274, boxang=-29.5537]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
