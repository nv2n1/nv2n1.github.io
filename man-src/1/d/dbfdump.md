---
title: "dbfdump(1)"
name: "dbfdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfdump/"
description: "dbfdump – dumps the content of a xBase file to the terminal"
---

<p><b>dbfdump</b> - dumps the content of a xBase file to the terminal</p>
<p>##SYNOPSIS <b>dbfdump</b> [<b>-h</b>] [<b>-r</b>] [<b>-m</b>] <i>xbase_file</i></p>
<p>##DESCRIPTION Dumps the contents of <i>xbase_file</i> to standard output. The first line contains the field names appearing in <i>xbase_file</i>, and each of the following lines contains the field values of a record. Field names and values are padded by spaces to their field widths. Empty fields are printed as the string &quot;(NULL)&quot;.</p>
<p>##OPTIONS</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>output header info (field descriptions).</dd>
<dd>Prints the column field definitions before other output. Each field definition consists of a line of the form</dd> 
 
<dd>Field: <i>index</i>, Type=<i>type</i>, Title=`<i>name</i>', Width=<i>width</i>, Decimals=<i>precision</i></dd> 
 
<dd>where <i>index</i> is the zero offset column number of the field; the <i>type</i> indicates the datatype of the field value and is either &quot;Integer&quot;, &quot;Real&quot; or &quot;String&quot;; <i>name</i> is the field's name; <i>width</i> is the number of bytes reserved for the field's value; and <i>precision</i> is the number of decimal places of precision for &quot;Real&quot; type fields, and is zero for &quot;Integer&quot; and &quot;String&quot; type fields.</dd></dl>
<dl> 
<dt><b>-r</b></dt> 
<dd>output raw field info, numeric values not reformatted.</dd>
<dd>Prints the exact bytes occurring in <i>xbase_file</i> for field values and suppresses printing &quot;(NULL)&quot; for empty values.</dd></dl>
<dl> 
<dt><b>-m</b></dt> 
<dd>output one line per field.</dd>
<dd>Prints each record in multiline format separated by empty lines. The first line of a record gives the number of the record in the form</dd> 
 
<dd>Records: <i>record_index</i></dd> 
 
<dd>where <i>record_index</i> is the zero offset number of the record in the file, and then each field of the record appears on its own line in the format</dd> 
 
<dd><i>name</i>: <i>value</i></dd></dl>
<dl> 
<dt><i>xbase_file</i></dt> 
<dd>the name of an existing xBase file.</dd>
</dl>
<p>##EXAMPLE <b>dbfdump</b> <b>-h</b> <i>testbase.dbf</i></p>
<p>assuming that <i>testbase.dbf</i> has 1 record (inserted by other example using <b>dbfadd</b>), this command line will produce the following output:</p>
<dl> 
 
<dd> <pre>Field 0: Type=String, Title='NAME', Width=20, Decimals=0
Field 1: Type=Double, Title='AREA', Width=9, Decimals=3
Field 2: Type=Double, Title='VALUE', Width=9, Decimals=2
NAME AREA VALUE REGION1 25.656 150.22</pre> </dd> 
 

</dl>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>xbase_file</i> argument.</dd> 
<dt><b>2</b></dt> 
<dd>Failed to open <i>xbase_file</i>.</dd> 
<dt><b>3</b></dt> 
<dd>There are no fields in <i>xbase_file</i>.</dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>DBFOpen(<i>xbase_file</i>,&quot;r&quot;) failed.</p>
<p>There are no fields in this table!</p>
<p>##AUTHOR <b>dbfdump</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##BUGS Unless the <b>-r</b> option is given, values in numeric fields that overflow the <b>int</b> or <b>double</b> types of the <b>C</b> language are printed as plus or minus a huge number. For integer fields the huge value is <b>HUGE_VALL</b> from</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
