---
title: "shptreedump(1)"
name: "shptreedump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shptreedump/"
description: "shptreedump – dump an ASCII representation of a quadtree"
---

<p><b>shptreedump</b> - dump an ASCII representation of a quadtree</p>
<p>##SYNOPSIS <b>shptreedump</b> [-maxdepth <i>n</i>] [-search <i>xmin</i> <i>ymin</i> <i>xmax</i> <i>ymax</i>] [-v] [-o <i>indexfilename</i>] [-i <i>indexfilename</i>] <i>shp_file</i></p>
<p>##DESCRIPTION Utility for creating and dumping an ASCII representation of a quadtree.</p>
<p>##OPTIONS</p>
<dl> 
<dt>-maxdepth <i>n</i></dt> 
<dd>max tree depth</dd> 
<dt>-search <i>xmin</i> <i>ymin</i> <i>xmax</i> <i>ymax</i></dt> 
<dd>limit search to box</dd> 
<dt>-v</dt> 
<dd>verbose output</dd> 
<dt>-o <i>indexfilename</i></dt> 
<dd>output index filename</dd> 
<dt>-i <i>indexfilename</i></dt> 
<dd>input index filename</dd> 
<dt><i>shp_file</i></dt> 
<dd>the name of an existing shapefile.</dd>
</dl>
<p>##AUTHOR <b>shptreedump</b> is part of shapelib, maintained by Frank Warmerdam.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
