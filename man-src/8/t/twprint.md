---
title: "twprint(8)"
name: "twprint"
section: "8"
letter: "t"
url: "/docs/linux/man/8-twprint/"
description: "twprint – Tripwire database and report printer"
---

<p>twprint – Tripwire database and report printer</p> <h2>SYNOPSIS</h2>
<pre><code>twprint { -m r | --print-report } [ options... ]
[ object1 [ object2... ]]
twprint { -m d | --print-dbfile } [ options... ]
[ object1 [ object2... ]]</code></pre><h2>DESCRIPTION</h2>
<p>Prints <i>Tripwire</i> database and report files in clear text format.</p> <h3>Report Printing mode</h3>
<p>In Report Printing mode, <b>twprint</b> verifies and displays the contents of a <i>Tripwire</i> report file (<i>.twr</i>). If no report is specified on the command line, the report specified in the REPORTFILE variable in the configuration file will be used. By default, this value includes the date and time to the nearest second. Because this value is constantly changing, <b>twprint</b> may not be able to find the correct report file. For this reason, the (<b>-r</b> or <b>--twrfile</b>) flag should be used with the desired report name to print a specific report.</p> <h3>Database Printing mode</h3>
<p>This option is used to print a <i>Tripwire</i> database file in human-readable (clear text) form. In Database Printing mode, <b>twprint</b> verifies and prints the contents of a specified database to <i>stdout</i>. If no database file is specified on the command line, the default database specified by the DBFILE variable in the configuration file is used.</p> <h2>OPTIONS</h2> <h3>Report printing mode:</h3> <table> <tr> <td><b>-m r</b></td> <td><b>--print-report</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-h</b></td> <td><b>--hexadecimal</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-r </b><i>report</i><b></b></td> <td><b>--twrfile </b><i>report</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-t </b>{ 0|1|2|3|4 }<b></b></td> <td><b>--report-level </b>{ 0|1|2|3|4 }<b></b></td> </tr>
</table><p>[ <i>object1</i> [ <i>object2...</i> ]]</p>
<dl> 
<dt><b>‐m r</b>, <b>--print-report</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>‐v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>‐s</b>).</dd> 
<dt><b>‐s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>‐v</b>).</dd> 
<dt><b>‐h</b>, <b>--hexadecimal</b></dt> 
<dd>Display hash values as hexadecimal.</dd> 
<dt><b>‐c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>‐r</b><i> report, </i><b>--twrfile</b><i> report</i></dt> 
<dd>Print the specified report file.</dd> 
<dt><b>‐L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to perform verification with reports which are signed.</dd> 
<dt><b>‐t</b><i> level, </i><b>--report-level</b><i> level</i></dt> 
<dd>Specifies the detail level of the printed report, overriding the REPORTLEVEL variable in the configuration file. <i>level</i> must be a number from 0 to 4.</dd> 
<dt>[ <i>object1</i> [ <i>object2...</i> ]]</dt> 
<dd>List of filesystem objects in the report to print. If no objects are specified, every object in the report will be printed.</dd>
</dl> <h3>Database printing mode:</h3> <table> <tr> <td><b>-m d</b></td> <td><b>--print-dbfile</b></td> </tr> <tr> <td><b>-v</b></td> <td><b>--verbose</b></td> </tr> <tr> <td><b>-s</b></td> <td><b>--silent</b>,<b> --quiet</b></td> </tr> <tr> <td><b>-h</b></td> <td><b>--hexadecimal</b></td> </tr> <tr> <td><b>-c </b><i>cfgfile</i><b></b></td> <td><b>--cfgfile </b><i>cfgfile</i><b></b></td> </tr> <tr> <td><b>-d </b><i>database</i><b></b></td> <td><b>--dbfile </b><i>database</i><b></b></td> </tr> <tr> <td><b>-L </b><i>localkey</i><b></b></td> <td><b>--local-keyfile </b><i>localkey</i><b></b></td> </tr> <tr> <td><b>-t </b>{ 0|1|2 }<b></b></td> <td><b>--output-level </b>{ 0|1|2 }<b></b></td> </tr>
</table><p>[ <i>object1</i> [ <i>object2...</i> ]]</p>
<dl> 
<dt><b>‐m d</b>, <b>--print-dbfile</b></dt> 
<dd>Mode selector.</dd> 
<dt><b>‐v</b>, <b>--verbose</b></dt> 
<dd>Verbose output mode. Mutually exclusive with (<b>‐s</b>).</dd> 
<dt><b>‐s</b>, <b>--silent</b>, <b>--quiet</b></dt> 
<dd>Silent output mode. Mutually exclusive with (<b>‐v</b>).</dd> 
<dt><b>‐h</b>, <b>--hexadecimal</b></dt> 
<dd>Display hash values as hexadecimal.</dd> 
<dt><b>‐c</b><i> cfgfile, </i><b>--cfgfile</b><i> cfgfile</i></dt> 
<dd>Use the specified configuration file.</dd> 
<dt><b>‐d</b><i> database, </i><b>--dbfile</b><i> database</i></dt> 
<dd>Print the specified database file.</dd> 
<dt><b>‐L</b><i> localkey, </i><b>--local-keyfile</b><i> localkey</i></dt> 
<dd>Use the specified local key file to read the database.</dd> 
<dt><b>‐t</b><i> level, </i><b>--output-level</b><i> level</i></dt> 
<dd>Specifies the detail level of the printed database, overriding the DBPRINTLEVEL variable in the configuration file. <i>level</i> must be a number from 0 to 2.</dd> 
<dt>[ <i>object1</i> [ <i>object2...</i> ]]</dt> 
<dd>List of filesystem objects in the database to print. If no objects are specified, every object in the database will be printed. The format for a list of objects is: <i>section: objname objname... section: objname...</i></dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>twprint</b> exits 0 on success, 1 on error.</p> <h2>VERSION INFORMATION</h2>
<p>This man page describes <b>twprint</b> version 2.4.</p> <h2>AUTHORS</h2>
<p>Tripwire, Inc.</p> <h2>COPYING PERMISSIONS</h2>
<p>Permission is granted to make and distribute verbatim copies of this man page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this man page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this man page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by Tripwire, Inc.</p>
<p>Copyright 2000-2018 Tripwire, Inc. Tripwire is a registered trademark of Tripwire, Inc. in the United States and other countries. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-twintro/">twintro</a></b>(8), <b><a href="/docs/linux/man/8-tripwire/">tripwire</a></b>(8), <b><a href="/docs/linux/man/8-twadmin/">twadmin</a></b>(8), <b><a href="/docs/linux/man/8-siggen/">siggen</a></b>(8), <b><a href="/docs/linux/man/4-twconfig/">twconfig</a></b>(4), <b><a href="/docs/linux/man/4-twpolicy/">twpolicy</a></b>(4), <b><a href="/docs/linux/man/5-twfiles/">twfiles</a></b>(5)</p>
