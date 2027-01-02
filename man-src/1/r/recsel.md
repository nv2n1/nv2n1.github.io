---
title: "recsel(1)"
name: "recsel"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recsel/"
description: "recsel – print records from a recfile"
---

<p>recsel – print records from a recfile</p> <h2>SYNOPSIS</h2>
<pre><code>recsel [OPTION]... [-t TYPE] [-j FIELD] [-n INDEXES | -e RECORD_EXPR | -q STR | -m NUM] [-c | (-p|-P) FIELD_EXPR] [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Select and print rec data.</p>
<dl> 
<dt><b>-d</b>, <b>--include-descriptors</b></dt> 
<dd>print record descriptors along with the matched records.</dd> 
<dt><b>-C</b>, <b>--collapse</b></dt> 
<dd>do not section the result in records with newlines.</dd> 
<dt><b>-S</b>, <b>--sort</b>=<i>FIELD</i>,...</dt> 
<dd>sort the output by the specified fields.</dd> 
<dt><b>-G</b>, <b>--group-by</b>=<i>FIELD</i>,...</dt> 
<dd>group records by the specified fields.</dd> 
<dt><b>-U</b>, <b>--uniq</b></dt> 
<dd>remove duplicated fields in the output records.</dd> 
<dt><b>-s</b>, <b>--password</b>=<i>STR</i></dt> 
<dd>decrypt confidential fields with the given password.</dd> 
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
<dt><b>-j</b>, <b>--join</b>=<i>FIELD</i></dt> 
<dd>perform an inner join using the specified field.</dd>
</dl> <h3>Output options:</h3>
<dl> 
<dt><b>-p</b>, <b>--print</b>=<i>FIELDS</i></dt> 
<dd>comma-separated list of fields to print for each matching record.</dd> 
<dt><b>-P</b>, <b>--print-values</b>=<i>FIELDS</i></dt> 
<dd>as <b>-p</b>, but print only the values of the selected fields.</dd> 
<dt><b>-R</b>, <b>--print-row</b>=<i>FIELDS</i></dt> 
<dd>as <b>-P</b>, but separate the values with spaces instead of newlines.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>print a count of the matching records instead of the records themselves.</dd>
</dl> <h3>Special options:</h3>
<dl> 
<dt><b>--print-sexps</b></dt> 
<dd>print the data in sexps instead of rec format.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jose E. Marchesi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-recutils@gnu.org <br/> GNU recutils home page: &lt;https://www.gnu.org/software/recutils/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2020 Jose E. Marchesi. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recsel</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recsel</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
