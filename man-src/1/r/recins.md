---
title: "recins(1)"
name: "recins"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recins/"
description: "recins – insert records in a recfile"
---

<p>recins – insert records in a recfile</p> <h2>SYNOPSIS</h2>
<pre><code>recins [OPTION]... [-t TYPE] [-n NUM | -e RECORD_EXPR | -q STR | -m NUM] [(-f NAME -v STR) | -r RECDATA]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Insert new records in a rec database.</p>
<dl> 
<dt><b>-f</b>, <b>--field</b>=<i>STR</i></dt> 
<dd>field name; should be followed by a <b>-v</b>.</dd> 
<dt><b>-v</b>, <b>--value</b>=<i>STR</i></dt> 
<dd>field value; should be preceded by an <b>-f</b>.</dd> 
<dt><b>-r</b>, <b>--record</b>=<i>STR</i></dt> 
<dd>record that will be inserted in the file.</dd> 
<dt><b>--force</b></dt> 
<dd>insert the record even if it is violating record restrictions.</dd> 
<dt><b>--no-external</b></dt> 
<dd>don't use external descriptors.</dd> 
<dt><b>--no-auto</b></dt> 
<dd>don't insert auto generated fields.</dd> 
<dt><b>--verbose</b></dt> 
<dd>give a detailed report if the integrity check fails.</dd> 
<dt><b>-s</b>, <b>--password</b>=<i>STR</i></dt> 
<dd>encrypt confidential fields with the given password.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>show version and exit.</dd>
</dl> <h3>Record selection options:</h3>
<dl> 
<dt><b>-i</b>, <b>--case-insensitive</b></dt> 
<dd>make strings case-insensitive in selection expressions.</dd> 
<dt><b>-t</b>, <b>--type</b>=<i>TYPE</i></dt> 
<dd>operate on records of the specified type only.</dd> 
<dt><b>-e</b>, <b>--expression</b>=<i>RECORD_EXPR</i></dt> 
<dd>selection expression.</dd> 
<dt><b>-q</b>, <b>--quick</b>=<i>STR</i></dt> 
<dd>select records with fields containing a string.</dd> 
<dt><b>-n</b>, <b>--number</b>=<i>NUM</i>,...</dt> 
<dd>select specific records by position, with ranges.</dd> 
<dt><b>-m</b>, <b>--random</b>=<i>NUM</i></dt> 
<dd>select a given number of random records.</dd>
</dl>
<p>If no FILE is specified then the command acts like a filter, getting the data from standard input and writing the result to standard output.</p> <h2>AUTHOR</h2>
<p>Written by Jose E. Marchesi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-recutils@gnu.org <br/> GNU recutils home page: &lt;https://www.gnu.org/software/recutils/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2020 Jose E. Marchesi. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recins</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recins</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
