---
title: "gdbload(1)"
name: "gdbload"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbload/"
description: "gdbload – load ASCII formatted data into an HP 100LX database"
---

<p>gdbload – load ASCII formatted data into an HP 100LX database</p> <h2>SYNOPSIS</h2>
<pre><code>gdbload [-an] database [ input ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdbload</b> loads ASCII formatted data into an HP 100LX database. <i>database</i> is the name of the 100LX database to modify. <i>input</i> is the name of a file of ASCII data to load into the database. If no input file is specified, the standard input is used. The ASCII file format is one exported by many database packages as well as by <i>gdbdump</i>(1).</p> <h3>Options</h3>
<p><b>gdbload</b> recognizes the following options:</p> <dl> 
<dt><b>-a</b></dt> 
<dd>Add the records from the ASCII file to the database, keeping the records already present in the database. By default, the records in the ASCII file replace those already in the database.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not back up the database file. By default, the original, unmodified database file is left in a file with the same name and a .bak extension.</dd>
</dl> <h3>Input Format Description</h3>
<p>The input to this program is an ASCII text file which starts with a line containing field names. This line indicates the order in which fields appear on subsequent lines. Not all fields of the database need be specified; unspecified fields will be left blank in all added records. Field names are not case distinct and ampersands (&amp;) are ignored in comparing field names.</p>
<p>This first line is followed by one line for each record of the database. Note that any of these lines may be split into multiple lines if needed, by placing a backslash (\) at the ends of lines which are continued. Also note that string fields may span multiple lines provided they are quoted. Apart from line splitting according to these rules, each &quot;logical&quot; line contains all of the fields whose names were listed on the first line, in the same order as on the first line. The fields (and the field names, on the first line) are separated by commas.</p>
<p>Exactly how each field should appear depends on its type. Text fields, category fields, number fields, and note fields should have their text quoted if it contains commas or newlines. The following escape sequences are understood:</p> <dl> 
<dt><b>\r</b></dt> 
<dd>Carriage return (ASCII 13).</dd> 
<dt><b>\n</b></dt> 
<dd>Line feed (ASCII 10).</dd> 
<dt><b>\nnn</b></dt> 
<dd>nnn are octal digits representing a character.</dd> 
<dt><b>\xnn</b></dt> 
<dd>nn are hexadecimal digits representing a character.</dd>
</dl> <p>Any other character following a backslash is treated as a standard character with no special meaning, i.e., backslash and quote marks can be escaped by preceding them with a backslash.</p>
<p>Date fields should appear in the format YYYYMMDD; for example, August 15, 1993 should appear as 19930815. Time fields appear in the format HHMM, where HH is in the range 00-23. Date and time fields may also be left blank, i.e., nothing between the commas.</p>
<p>Radio buttons and check boxes are turned off if the field is empty or contains a 0; they are turned on otherwise.</p>
<p>No other field types, including application-defined types, are accepted by <b>gdbload.</b></p>
<p>The output from <i>gdbdump</i>(1) matches this input format, unless the <b>-n</b> flag is given to <i>gdbdump</i>(1).</p> <h2>WARNINGS</h2>
<p>When the newly constructed database is first opened by the 100LX, it will (erroneously) be reported as being empty. This is because <b>gdbload</b> does not construct database indexes, and the 100LX expects the index for the current &quot;subset&quot; to be valid. The situation is remedied by pressing F6 and selecting any &quot;subset&quot; (even the current one!) This will rebuild the index for that &quot;subset&quot;, causing records to display normally. The delay caused by the rebuild depends on the size of the database (among other things), and ranges from imperceptible for small databases up to several minutes. This delay will occur whenever a new &quot;subset&quot; is selected for the first time.</p>
<p><b>gdbload</b> will not attempt to modify HP 100LX Appointment Book and World Time databases.</p>
<p><b>gdbload</b> will not allow you to specify data for application-defined fields of a database.</p>
<p>This program cannot handle password-protected databases. Attempts to load data into password-protected databases will have unpredictable results.</p> <h2>AUTHOR</h2>
<p><b>gdbload</b> was written by Steven Roth, stever@cup.hp.com, and is being maintained by Arne Christensen, arc@pine.dk. Contact the latter for bug reports, enhancement requests, or to get a copy of the source code.</p> <h2>DISCLAIMER</h2>
<p>This program is released into the public domain and neither the author nor the maintainer place any restrictions on its use. We make no warranties or guarantees for this program and you use it at your own risk. This program is supplied by us personally and not by Hewlett-Packard Co. or Pine Tree Systems, which incur no obligations pertaining to it.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to Andy Gryc for publishing the details of the database file formats!</p> <h2>SEE ALSO</h2>
<p>gdbdump(1).</p>
