---
title: "mCatMap(1)"
name: "mcatmap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcatmap/"
description: "mCatMap – Point-source imaging program"
---

<p>mCatMap – Point-source imaging program</p>
 <h2>SYNOPSIS</h2>
<pre><code>mCatMap [-c column] [-m refmag] [-d level] [-w size] in.tbl out.fits hdr.template</code></pre><h2>DESCRIPTION</h2>
<p><b>mCatMap</b> is a point-source imaging program. The user defines a general output FITS image, and its pixels are populated from a table of point sources. The source fluxes (or just source counts) from the table are added into the appropriate pixel to create an output image.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c <i>column</i></dt> 
<dd>Name of the table column that contains flux levels. If not specified, pixels will be populated with source counts rather than summed flux values.</dd> 
<dt>-m <i>refmag</i></dt> 
<dd>Set a reference magnitude to use when calculating fluxes.</dd> 
<dt>-d <i>level</i></dt> 
<dd>Turn on debugging to the specified level (1-3)</dd> 
<dt>-w <i>size</i></dt> 
<dd>Set a spread size for point sources (default is to use no spread). Allowed values are 3 or 5.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.tbl</dt> 
<dd>Input table of source metadata.</dd> 
<dt>out.fits</dt> 
<dd>Path of output FITS file.</dd> 
<dt>hdr.template</dt> 
<dd>ASCII header template defining output FITS file.  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, time=</b><i>seconds</i><b>]</b><i></i></p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, time=<i>seconds</i>]</dd> 
<dt>ERROR</dt> 
<dd>Can't open input table <i>in.tbl</i></dd> 
<dt>ERROR</dt> 
<dd>Can't find column 'ra'</dd> 
<dt>ERROR</dt> 
<dd>Can't find column 'dec'</dd> 
<dt>ERROR</dt> 
<dd>Can't find column '<i>column</i>'</dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed</dd> 
<dt>ERROR</dt> 
<dd>Template file not found  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create an image showing the 2MASS point source fluxes (<b>2mass_pt.tbl</b>) in a 2 square degree area defined by <b>2mass_pt.hdr</b>:</p>
<dl> 
<dt>mCatMap -c flux 2mass_pt.tbl 2mass_pt.fits 2mass_pt.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, time=4]</dd>
</dl>
<p>Output image:</p>

 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
