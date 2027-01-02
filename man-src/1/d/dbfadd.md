---
title: "dbfadd(1)"
name: "dbfadd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfadd/"
description: "dbfadd – add a row to an xBase DBF file"
---

<p><b>dbfadd</b> - add a row to an xBase DBF file</p>
<p>##SYNOPSIS <b>dbfadd</b> <i>xbase_file</i> <i>field_values...</i></p>
<p>##DESCRIPTION Adds a row to the DBF file named by <i>xbase_file</i> with column values given by the <i>field_values</i> options that follow. A NULL value is denoted by an empty argument.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>xbase_file</i></dt> 
<dd>the name of an existing xBase file</dd> 
<dt><i>field_values</i></dt> 
<dd>list of values to be inserted into the xBase file. You must specify a number of values equal to the number of fields the xBase file has. The order of values must also reflect the order of fields inside xBase file.</dd>
</dl>
<p>##EXAMPLE <b>dbfadd</b> <i>testbase.dbf</i> <i>REGION1</i> <i>25.656</i> <i>150.22</i></p>
<p>Assuming that <i>testbase.dbf</i> has 3 fields (<b>NAME</b>, <b>AREA</b> and <b>VALUE</b>), this command line will insert a new record into <i>testbase.dbf</i> with the value &quot;<i>REGION1</i>&quot; for <b>NAME</b>, '<i>25.656</i>' for <b>AREA</b> and '<i>150.22</i>' for <b>VALUE</b> field.</p>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>xbase_file</i> or <i>field_values</i> arguments.</dd> 
<dt><b>2</b></dt> 
<dd>Failed to open <i>xbase_file</i> for reading and appending.</dd> 
<dt><b>3</b></dt> 
<dd>Too few values in <i>field_values...</i></dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>DBFOpen(<i>xbase_file</i>,&quot;rb+&quot;) failed.</p>
<p>Got <i>count1</i> fields, but require <i>count2</i></p>
<p>##AUTHOR <b>dbfcreate</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##BUGS Field values that are too large to fit in a field are silently truncated from the right. Numeric field values that can't be parsed by <b><a href="/docs/linux/man/3-atof/">atof</a></b>(3) get undefined values.</p>
<p>##SEE ALSO <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
