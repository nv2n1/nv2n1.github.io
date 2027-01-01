---
title: "mExec(1)"
name: "mexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mexec/"
description: "mExec – Create a 2MASS, SDSS or DSS mosaic based on a size and location"
---

<p>mExec – Create a 2MASS, SDSS or DSS mosaic based on a size and location</p>
 <h2>SYNOPSIS</h2>
<pre><code>mExec [-q] [-r rawdir] [-n ntilex] [-m ntiley] [-l] [-k] [-c] [-o output.fits] [-d level] [-f region.hdr | -h header] survey band [workspace-dir]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mExec</b> module is a mosaicking executive for 2MASS, SDSS, and DSS data. It includes remote data and metadata access. Alternatively, users can mosaic a set of data already on disk.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-q</dt> 
<dd>Use mProjectQL for reprojections. Much faster but not quite flux-conserving.</dd> 
<dt>-r <i>rawdir</i></dt> 
<dd>Provide path to directory containing original (&quot;raw&quot;) data which will be reprojected and mosaicked. Not necessary if using <b>mExec</b> to retrieve remote data from the 2MASS, SDSS or DSS surveys.</dd> 
<dt>-n <i>ntilex</i></dt> 
<dd>Number of output tiles to create along the X-axis - default is 1 for a single mosaicked image.</dd> 
<dt>-m <i>ntiley</i></dt> 
<dd>Number of output tiles to create along the Y-axis - default is equal to <i>ntilex</i>.</dd> 
<dt>-l</dt> 
<dd>&quot;Level-only&quot; flag (see <b>mBgModel</b>)</dd> 
<dt>-k</dt> 
<dd>If retrieving data from a remote archive, the &quot;keep&quot; flag will leave the original data products on disk after generating a mosaic. Without this flag, raw data will be deleted (unless it was provided by the user with the &quot;-r&quot; flag).</dd> 
<dt>-c</dt> 
<dd>Remove all temporary files and intermediate data products. Note: if not using the '-o' flag to specify an output file, this will also remove mosaic.fits.</dd> 
<dt>-o <i>output.fits</i></dt> 
<dd>Provide your own filename for the output mosaic. Default filename is &quot;mosaic.fits.&quot;</dd> 
<dt>-d <i>level</i></dt> 
<dd>Print out additional debugging information (levels 1-4)  </dd>
</dl> <h2>ARGUMENTS</h2>
<p><b>mExec</b> must be provided with FITS header information. This can be in the form of a header template (&quot;-f&quot; flag), or the user can pass header text directly to the program (&quot;-h&quot; flag).</p>
<dl> 
<dt>-f <i>region.hdr</i></dt> 
<dd>Path to header template used to create mosaic.</dd> 
<dt>-h <i>header</i></dt> 
<dd> <p>Provide header template as text input rather than point to a file; see sample shell script that makes use of this option.</p> </dd> 
<dt>survey band</dt> 
<dd>If not mosaicking user-provided data (&quot;-r&quot; flag), must select one of the following combinations of survey and band: <p>2MASS [j, h, k] SDSS [u, g, r, i, z] DSS [DSS1, DSS1R, DSS1B, DSS2, DSS2B, DSS2R, DSS2IR]</p>  </dd> 
<dt>workspace-dir</dt> 
<dd>Directory where intermediate files will be created. If no workspace is given, a unique local subdirectory will be created (e.g.; ./MOSAIC_AAAaa17v)  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, workspace=&quot;</b><i>workspace-dir</i><b>&quot;]</b><i></i></p>
<p>The output mosaic(s), and any intermediate files (if the &quot;-c&quot; flag was not used) will be inside <i>workspace-dir</i>.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, workspace=&quot;<i>workdir</i>&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Must have either header file (-f) or header text (-h)</dd> 
<dt>ERROR</dt> 
<dd>Can't open original header template file: [<i>region.hdr</i>]</dd> 
<dt>ERROR</dt> 
<dd>Can't open workspace header template file: [<i>region.hdr</i>]</dd> 
<dt>ERROR</dt> 
<dd>Can't create proper subdirectories in workspace (may already exist)</dd> 
<dt>ERROR</dt> 
<dd>Can't open header template file</dd> 
<dt>ERROR</dt> 
<dd>Can't open expanded header file: [big_region.hdr]</dd> 
<dt>ERROR</dt> 
<dd><i>survey</i> has no data covering expanded area</dd> 
<dt>ERROR</dt> 
<dd><i>survey</i> has no data covering this area</dd> 
<dt>ERROR</dt> 
<dd>No data was available for the region specified at this time</dd> 
<dt>ERROR</dt> 
<dd>Bad WCS in input image</dd> 
<dt>ERROR</dt> 
<dd>Can't open mosaic file: [mosaic.fits]</dd> 
<dt>ERROR</dt> 
<dd>Can't open save file: [image.fits]</dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed</dd> 
<dt>ERROR</dt> 
<dd><i>Error from another Montage module</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a small mosaic of the area around m31, located at coordinates &quot;10.68469 41.26904&quot;:</p>
<dl> 
<dt>$ mHdr m31 0.3 m31.hdr</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;16&quot;]</dd> 
<dt>$ mExec -o m31.fits -f m31.hdr 2MASS J tempdir</dt> 
<dd>[struct stat=&quot;OK&quot;, workspace=&quot;/path/to/tempdir&quot;]</dd>
</dl>
<p>To mosaic your own collection of data, contained in the directory &quot;raw&quot;:</p>
<dl> 
<dt>$ mImgtbl raw raw.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=16, badfits=0]</dd> 
<dt>$ mMakeHdr raw.tbl raw.hdr</dt> 
<dd> <p>[struct stat=&quot;OK&quot;, count=16, clon=0.118289, clat=0.118288, lonsize=0.236660, latsize=0.236660, posang=359.999756, lon1=0.236618, lat1=-0.000042, lon2=359.999959, lat2=-0.000041, lon3=359.999959, lat3=0.236618, lon4=0.236620, lat4=0.236617]</p> </dd> 
<dt>$ mExec -o my_mosaic.fits raw.hdr workdir</dt> 
<dd>[struct stat=&quot;OK&quot;, workspace=&quot;/path/to/workdir&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
