---
title: "dbfcat(1)"
name: "dbfcat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfcat/"
description: "dbfcat – appends the records of a source xBase file"
---

<p><b>dbfcat</b> - appends the records of a source xBase file</p>
<p>##SYNOPSIS <b>dbfcat</b> [<b>-v</b>] [<b>-f</b>] <i>from_DBFfile</i> <i>to_DBFfile</i></p>
<p>##DESCRIPTION Appends the records of a source xBase file into a destiny xBase file. Both files must have the same number of fields.</p>
<p>##OPTIONS</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose mode.</dd> 
<dt><b>-f</b></dt> 
<dd>forces data conversion if data field types is not the same at both files or if is there any null value into <i>from_DBFfile</i>.</dd> 
<dt><i>from_DBFfile</i></dt> 
<dd>source xBase file.</dd> 
<dt><i>to_DBFfile</i></dt> 
<dd>destiny xBase file.</dd>
</dl>
<p>##EXAMPLE <b>dbfcat</b> <b>-v</b> <i>testbase1</i> <i>testbase2</i></p>
<p>##AUTHOR <b>dbfcat</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
