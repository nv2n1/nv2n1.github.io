---
title: "mHdrtbl(1)"
name: "mhdrtbl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhdrtbl/"
description: "mHdrtbl – Generate metadata from a set of header files"
---

<p>mHdrtbl – Generate metadata from a set of header files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHdrtbl [-rcdb] [-s statusfile] [-t imglist] directory images.tbl</code></pre><h2>DESCRIPTION</h2>
<p><b>mHdrtbl</b> operates in a fashion similar to <b>mImgtbl</b>, but is used on a set of header template files instead of FITS images.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-r</dt> 
<dd><b>mHdrtbl</b> can also be used as a standalone program to gather image metadata for other purposes (to populate a database, as a basis for spatial coverage searches, etc.) In this case it is often desirable to collect information on all the files in a directory tree recursively. The &quot;-r&quot; (recursive) flag instructs <b>mHdrtbl</b> to search the given directory and all its subdirectories recursively.</dd> 
<dt>-c</dt> 
<dd>The &quot;-c&quot; (corners) option in mHdrtbl will cause eight extra columns to be added to the output metadata table containing the RA, Dec coordinates (ra1, dec1, ... ra4, dec4) of the image corners. The output is always Equatorial J2000, even if the input is some other system. This has been done to make the metadata uniform so that it can easily be used for coverage searches, etc. The &quot;-c&quot; option is not needed for normal Montage processing.</dd> 
<dt>-d</dt> 
<dd>Turn on debugging</dd> 
<dt>-b</dt> 
<dd>When this switch is set, <b>mHdrtbl</b> will explicitly output each header file it finds that does not appear to be valid, along with information on the error.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of being written to stdout.</dd> 
<dt>-t <i>imglist</i></dt> 
<dd><b>mHdrtbl</b> will only process files with names specified in table <i>imglist</i>, ignoring any other files in the directory. Example: example.imglist.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>directory</dt> 
<dd>Path to directory containing set of input header templates.  </dd> 
<dt>images.tbl</dt> 
<dd>Path of output metadata table.  </dd>
</dl> <h2>RESULT</h2>
<p>Output table contains metadata information from all readable header templates in the directory specified by <i>directory</i>. <i>count</i> is the number of records in the table, and <i>badhdrs</i> is the number of files for which FITS/WCS metadata could not be extracted.</p>
 <h2>OUTPUT COLUMNS</h2>
<dl> 
<dt>cntr</dt> 
<dd>A unique counter (row number)</dd> 
<dt>ra,dec</dt> 
<dd>Image position in decimal degree format</dd> 
<dt>cra,cdec</dt> 
<dd>Right ascension in HHMMSS.SS format. Declination in DDMMSS.S format</dd> 
<dt>naxis1, naxis2</dt> 
<dd>The size of the image in pixels for dimensions 1 and 2</dd> 
<dt>ctype1, ctype2</dt> 
<dd>The coordinate system (the first four characters) and WCS map projection (last three characters) for dimensions 1 and 2</dd> 
<dt>crpix1, crpix2</dt> 
<dd>The pixel coordinates of the reference location (can be fractional and can be off the image) for dimensions 1 and 2</dd> 
<dt>crval1, crval2</dt> 
<dd>The coordinates of a reference location on the sky (often at the center of the image) for dimensions 1 and 2</dd> 
<dt>cdelt1, cdelt2</dt> 
<dd>The pixel scale (in degrees on the sky per pixel) at the reference location for dimensions 1 and 2</dd> 
<dt>crota2</dt> 
<dd>The rotation angle from the &quot;up&quot; direction to the celestial pole</dd> 
<dt>equinox</dt> 
<dd>Precessional year associated with the coordinate system</dd> 
<dt>hdu</dt> 
<dd>Numerical identifier for the FITS extension that the image info is extracted from, for FITS files with multiple HDUs.</dd> 
<dt>size</dt> 
<dd>Filesize (in bytes) of the input FITS file</dd> 
<dt>fname</dt> 
<dd>The path to the input FITS file  </dd>
</dl> <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=<i>count</i>, badfits=<i>badfits</i>]</dd> 
<dt>ERROR</dt> 
<dd>Illegal argument: -<i>arg</i></dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Cannot open field list file: <i>fieldlistfile</i></dd> 
<dt>ERROR</dt> 
<dd>Cannot open image list file: <i>imgfile</i></dd> 
<dt>ERROR</dt> 
<dd>Image table needs column fname/file</dd> 
<dt>ERROR</dt> 
<dd>Illegal field name: <i>string</i>]</dd> 
<dt>ERROR</dt> 
<dd>Illegal field type: <i>string</i>]</dd> 
<dt>ERROR</dt> 
<dd>Cannot access <i>directory</i></dd> 
<dt>ERROR</dt> 
<dd><i>directory</i> is not a directory</dd> 
<dt>ERROR</dt> 
<dd>Can't open output table.</dd> 
<dt>ERROR</dt> 
<dd>Can't open copy table.</dd> 
<dt>ERROR</dt> 
<dd>Can't open tmp (in) table.</dd> 
<dt>ERROR</dt> 
<dd>Can't open tmp (out) table.</dd> 
<dt>ERROR</dt> 
<dd>Can't open final table.</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example runs <b>mHdrtbl</b> on a directory containing header templates stripped from 14 2MASS images:</p>
<dl> 
<dt>$ mHdrtbl input/2mass headers.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=14, badfits=0]</dd>
</dl>
<p>Output: <b>headers.tbl</b>.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
