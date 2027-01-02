---
title: "mDAGTbls(1)"
name: "mdagtbls"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdagtbls/"
description: "mDAGTbls – Construct tables of projected and background corrected images"
---

<p>mDAGTbls – Construct tables of projected and background corrected images</p>
 <h2>SYNOPSIS</h2>
<pre><code>mDAGTbls images.tbl region.hdr rimages.tbl pimages.tbl cimages.tbl</code></pre><h2>DESCRIPTION</h2>
<p>mDAGTbls is primarily a utility for mDAG. In normal Montage processing, one can build support files as you go: retrieve a set of images from an archive, then make a list of the images retrieved; reproject the images, then make a list of the successfully reprojected images; <i>etc.</i></p>
<p>To support a workflow manager which plans processing using an up-front Directed Acyclic Graph (DAG) you need to have pre-determined all of this, plus which image will overlap (for background matching). You don't have to be completely right (some overlaps may end up empty or some images may have no real data in the region of interest) but you need to build a complete superset. mDAGTbls does part of this. Based on a raw image list, it determines as best it can the image lists (raw images in the region of interest from larger list of images we have, projected and corrected lists from that). mOverlaps can build the difference list from the raw list.</p>
<p>We document this here since the same analysis may be of use for planning other than in mDAG.</p>

 <h2>ARGUMENTS</h2>
<dl> 
<dt>images.tbl</dt> 
<dd> <p>The set of images we have. For instance, a set download via mArchiveList/mArchiveGet and often a superset of what we are interested in for a specific mosaic.</p>  </dd> 
<dt>region.hdr</dt> 
<dd> <p>A FITS header template file. This is used to determine the region of interest for this run.</p>  </dd> 
<dt>rimages.tbl</dt> 
<dd> <p>The &quot;raw&quot; (input) image we will use in this run.</p>  </dd> 
<dt>pimages.tbl</dt> 
<dd> <p>The corresponding projected image list.</p>  </dd> 
<dt>cimages.tbl</dt> 
<dd> <p>The corresponding background-corrected image list.</p>   </dd>
</dl> <h2>RESULT</h2>
<p>If successful, the three output image lists will be created. NOTE: It is assumed that the actual raw, reprojected and background-corrected images will be kept in separate directories, so the file names in these tables are identical.</p>

 <h2>MESSAGES</h2>
<dl> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>filename</i></dd> 
<dt>ERROR</dt> 
<dd>Invalid image metadata file: <i>tblfile</i></dd> 
<dt>ERROR</dt> 
<dd>Not enough information to determine coverages (CDELTs or CD matrix)</dd> 
<dt>ERROR</dt> 
<dd>Need columns: cntr ctype1 ctype2 nl ns crval1 crval2 crpix1 crpix2 cdelt1 cdelt2 crota2 fname (equinox optional)</dd> 
<dt>ERROR</dt> 
<dd>Invalid output metadata file: <i>tblfile</i></dd> 
<dt>ERROR</dt> 
<dd>Bad WCS for image <i>integer</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mDAGTbls images.tbl region.hdr rimages.tbl pimages.tbl cimages.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;48&quot;, total=&quot;48&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
