---
title: "mTblSort(1)"
name: "mtblsort"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtblsort/"
description: "mTblSort – Sorts a table on numeric values"
---

<p>mTblSort – Sorts a table on numeric values</p>
 <h2>SYNOPSIS</h2>
<pre><code>mTblSort [-d] in.tbl colname out.tbl</code></pre><h2>DESCRIPTION</h2>
<p>Sorts a table on numeric values.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Turns on debugging  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.tbl</dt> 
<dd>Path to input table</dd> 
<dt>colname</dt> 
<dd>Name of column to sort on (column must contain numeric values)</dd> 
<dt>out.tbl</dt> 
<dd>Path to output table  </dd>
</dl> <h2>RESULT</h2>
<p>[struct stat=&quot;OK&quot;, count=<i>nrows</i>]</p>
<p>where <i>nrows</i> is the number of rows in the table.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=<i>nrows</i>]</dd> 
<dt>ERROR</dt> 
<dd>Cannot allocate memory for data</dd> 
<dt>ERROR</dt> 
<dd>Cannot open input file</dd> 
<dt>ERROR</dt> 
<dd>Cannot open output file</dd> 
<dt>ERROR</dt> 
<dd>Table file open failed for [<i>in.tbl</i>]</dd> 
<dt>ERROR</dt> 
<dd>Table file does not have fixed-length records</dd> 
<dt>ERROR</dt> 
<dd>Table does not contain column [<i>colname</i>]  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mTblSort images.tbl ra ra_sorted.tbl</dt> 
<dd>[struct stat=&quot;OK&quot;, count=5, nmatches=3]</dd>
</dl>
<p>ra_sorted.tbl is now sorted on the column &quot;ra&quot;.</p>
 <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
