---
title: "dbfcreate(1)"
name: "dbfcreate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfcreate/"
description: "dbfcreate – Create an empty xBase DBF file"
---

<p><b>dbfcreate</b> - Create an empty xBase DBF file</p>
<p>##SYNOPSIS <b>dbfcreate</b> <i>xbase_file</i> [[<b>-s</b> <i>field_name</i> <i>width</i>] | [<b>-n</b> <i>field_name</i> <i>width</i> <i>decimals</i>],...]</p>
<p>##DESCRIPTION Creates an empty DBF file called <i>xbase_file</i> with columns described by all the <b>-s</b> and <b>-n</b> options that follow.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>xbase_file</i></dt> 
<dd>the name of xBase file to be created. Doesn't need the extension.</dd> 
<dt><b>-s</b> <i>field_name</i> <i>width</i></dt> 
<dd>creates a string field with name <i>field_name</i> and size <i>width</i>.</dd> 
<dt><b>-n</b> <i>field_name</i> <i>width</i> <i>decimals</i></dt> 
<dd>creates a numeric field with name <i>field_name</i>, width of <i>width</i> and with <i>decimals</i> places sized by decimals.</dd>
</dl>
<p>##EXAMPLE <b>dbfcreate</b> <i>testbase</i> <b>-s</b> <b>NAME</b> <i>20</i>, <b>-n</b> <b>AREA</b> <i>9</i> <i>3</i>, <b>-n</b> <b>VALUE</b> <i>9</i> <i>2</i></p>
<p>this will create a file named <i>testbase</i><b>.dbf</b> with 3 fields: <b>NAME</b> (string (<i>20</i>)), <b>AREA</b> (float (<i>9</i>,<i>3</i>)) and <b>VALUE</b> (float (<i>9</i>,<i>2</i>))</p>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>xbase_file</i> argument.</dd> 
<dt><b>2</b></dt> 
<dd>Failed to create the file <i>xbase_file</i> for writing.</dd> 
<dt><b>3</b></dt> 
<dd>Missing <i>field_name</i>, <i>width</i>, or <i>decimals</i> argument for a <b>-s</b> or <b>-n</b> option.</dd> 
<dt><b>4</b></dt> 
<dd>Failed to add a column given by a <b>-s</b> or <b>-n</b> option.</dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>DBFCreate(<i>xbase_file</i>) failed.</p>
<p>DBFAddField(<i>field_name</i>,FTString,<i>width</i>,0) failed.</p>
<p>DBFAddField(<i>field_name</i>,FTDouble,<i>width</i>,<i>decimals</i>) failed.</p>
<p>Argument incomplete, or unrecognised: <i>arg</i></p>
<p>##AUTHOR <b>dbfcreate</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
