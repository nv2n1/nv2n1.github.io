---
title: "shpsort(1)"
name: "shpsort"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpsort/"
description: "shpsort – rewrite a shapefile sorted by a field or by the geometry"
---

<p><b>shpsort</b> - rewrite a shapefile sorted by a field or by the geometry</p>
<p>##SYNOPSIS <b>shpsort</b> <i>infile</i> <i>outfile</i> <i>field[;...]</i> [&lt;(ASCENDING|DESCENDING)[;...]&gt;]</p>
<p>##DESCRIPTION Rewrite a shapefile sorted by a field or by the geometry. For polygons, sort by area, for lines sort by length and do nothing for all others.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>infile</i></dt> 
<dd>input shapefile</dd> 
<dt><i>outfile</i></dt> 
<dd>output shapefile</dd> 
<dt><i>field[;...]</i></dt> 
<dd>one or more fields to use for ordering</dd> 
<dt>[&lt;(ASCENDING|DESCENDING)[;...]&gt;]</dt> 
<dd>sort order</dd>
</dl>
<p>##AUTHOR <b>shpsort</b> is part of shapelib, maintained by Frank Warmerdam.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
