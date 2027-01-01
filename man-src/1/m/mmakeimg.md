---
title: "mMakeImg(1)"
name: "mmakeimg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmakeimg/"
description: "mMakeImg – Generate synthetic FITS images"
---

<p>mMakeImg – Generate synthetic FITS images</p>
 <h2>SYNOPSIS</h2>
<pre><code>mMakeImg [-d level] [-n noise_level] [-b bg1 bg2 bg3 bg4] [-t tbl col width epoch mag] template.hdr out.fits</code></pre><h2>DESCRIPTION</h2>
<p>Generates synthetic FITS images, with varying levels of noise, from a table of provided point sources. Each source is treated independently and its flux is distributed on a source-specific point-spread function.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-4).</dd> 
<dt>-n <i>noise_level</i></dt> 
<dd>Specified random noise equal to <i>noise_level</i> will be added to image background.</dd> 
<dt>-b <i>bg1 bg2 bg3 bg4</i></dt> 
<dd>Specifies the four corners for a 'tilted' background for the image. Each value is a floating point number specifying the background height at the corner.</dd> 
<dt>-f</dt> 
<dd>Use uniform flat disk for sources rather than gaussians.</dd> 
<dt>-r</dt> 
<dd>Replace pixel values rather than adding to them.</dd> 
<dt>-t <i>tbl col width epoch mag</i></dt> 
<dd>Specifies a table of sources to be added to the raw image. <i>tbl</i> is the table filename, <i>col</i> is the column name which contains the source fluxes, <i>width</i> is a floating point number determining the point spread of each source, <i>epoch</i> is the coordinate system reference year, and <i>mag</i> is the reference magnitude of the source list. In addition, the source table should have <i>ra</i> and <i>dec</i> columns for the image positions. <p>Several input tables can be specified if desired through repeated use of the -t flag and arguments.</p>  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>template.hdr</dt> 
<dd>FITS header template, used to indicate the desired parameters of the output image</dd> 
<dt>out.fits</dt> 
<dd>Path of FITS image to be generated.  </dd>
</dl> <h2>RESULT</h2>
<p>Synthetic FITS output image; sources in image will represent the values from the input table(s).</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Can't open table table <i>tbl</i></dd> 
<dt>ERROR</dt> 
<dd>Can't find lon, lat columns</dd> 
<dt>ERROR</dt> 
<dd>Can't find flux/magnitude column '<i>col</i>'</dd> 
<dt>ERROR</dt> 
<dd>Template file [<i>template.hdr</i>] not found</dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed. Exiting.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mMakeImg -n 0.01 -b 0 1.0 1.0 0 -t sources.tbl J_MAG 5.0 2000 10.0 template.hdr out.fits</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
