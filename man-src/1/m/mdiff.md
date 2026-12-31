---

title: "mdiff(1)"
name: "mdiff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdiff/"
description: "mDiff – Calculates the difference between a pair of overlapping images"
---

<p>mDiff – Calculates the difference between a pair of overlapping images</p>
 <h2>SYNOPSIS</h2>
<pre><code>mDiff [-d level] [-n(o-areas)] [-s statusfile] in1.fits in2.fits out.fits template.hdr</code></pre><h2>DESCRIPTION</h2>
<p><b>mDiff</b> calculates a simple difference between a single pair of overlapping images. This is meant for use on reprojected images where the pixels already line up exactly. <b>mDiff</b> analyzes an image metadata table to determine a list of overlapping images. Each image is compared with every other image to determine all overlapping image pairs. A pair of images are deemed to overlap if any pixel around the perimeter of one image falls within the boundary of the other image.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-4).</dd> 
<dt>-n</dt> 
<dd>No-area-images flag. Creates difference image without requiring pixel area FITS image</dd> 
<dt>-z <i>factor</i></dt> 
<dd>Scale second image by factor before subtracting.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are sent to <i>statusfile</i> instead of to stdout  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in1.fits</dt> 
<dd>First input FITS file. (Also needs area image <b>in1_area.fits</b>, or use -n flag)</dd> 
<dt>in2.fits</dt> 
<dd>Second input FITS file.(Also needs area image <b>in2_area.fits</b>, or use -n flag)</dd> 
<dt>out.fits</dt> 
<dd>Difference FITS image to be generated.</dd> 
<dt>template.hdr</dt> 
<dd>FITS header template used to generate output image.  </dd>
</dl> <h2>RESULT</h2>
<p>FITS image and area image representing the difference in the overlap region.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Images don't overlap</dd> 
<dt>ERROR</dt> 
<dd>All pixels are blank</dd> 
<dt>ERROR</dt> 
<dd>Template file not found</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i></dd> 
<dt>ERROR</dt> 
<dd><i>general error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mDiff proj/in1.fits proj/in2.fits output/diff.fits template.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
