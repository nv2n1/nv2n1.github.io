---
title: "shpcat(1)"
name: "shpcat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpcat/"
description: "shpcat – appends the records of a source shapefile"
---

<p><b>shpcat</b> - appends the records of a source shapefile</p>
<p>##SYNOPSIS <b>shpcat</b> [<b>-v</b>] [<b>-f</b>] <i>from_shpfile</i> <i>to_shpfile</i></p>
<p>##DESCRIPTION Appends the content of a source shapefile into a destination shapefile. Both files must be the same shapefile type.</p>
<p>##OPTIONS</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose mode.</dd> 
<dt><b>-f</b></dt> 
<dd>forces data conversion if data field types is not the same at both files or if is there any null value into from_DBFfile.</dd> 
<dt><i>from_shpfile</i></dt> 
<dd>source shapefile.</dd> 
<dt><i>to_shpfile</i></dt> 
<dd>destination shapefile.</dd>
</dl>
<p>##EXAMPLE <b>shpcat</b> <b>-v</b> <i>shapefile1</i> <i>shapefile2</i></p>
<p>##AUTHOR <b>shpcat</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
