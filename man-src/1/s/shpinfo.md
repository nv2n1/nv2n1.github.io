---
title: "shpinfo(1)"
name: "shpinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpinfo/"
description: "shpinfo – Displays basic information for a given shapefile"
---

<p><b>shpinfo</b> - Displays basic information for a given shapefile</p>
<p>##SYNOPSIS <b>shpinfo</b> <i>shapefile</i></p>
<p>##DESCRIPTION Displays basic information for a given shapefile, like shapefile type, number of objects and its extents.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>shapefile</i></dt> 
<dd>The name of an existing shapefile.</dd>
</dl>
<p>##EXAMPLE <b>shpinfo</b> <i>testpolygon</i></p>
<dl> 
 
<dd> <pre>Info for testpolygon
Polygon(5), 1 Records in file
File Bounds: (         100000,        6000000)
        (         250000,        7000000)</pre> </dd> 
 

</dl>
<p>##AUTHOR <b>shpinfo</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
