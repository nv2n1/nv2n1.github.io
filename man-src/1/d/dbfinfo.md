---
title: "dbfinfo(1)"
name: "dbfinfo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfinfo/"
description: "dbfinfo – Displays basic information for a given xBase file"
---

<p><b>dbfinfo</b> - Displays basic information for a given xBase file</p>
<p>##SYNOPSIS <b>dbfinfo</b> <i>xbase_file</i></p>
<p>##DESCRIPTION Displays basic information for a given xBase file, like number of columns, number of records and type of each column.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>xbase_file</i></dt> 
<dd>The name of an existing xBase file.</dd>
</dl>
<p>##EXAMPLE <b>dbfinfo</b> <i>testbase</i></p>
<dl> 
 
<dd> <pre>Info for testbase.dbf
3 Columns,  1 Records in file
           NAME          string  (20,0)
           AREA           float  (9,3)
          VALUE           float  (9,2)</pre> </dd> 
 

</dl>
<p>##AUTHOR <b>dbfinfo</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
