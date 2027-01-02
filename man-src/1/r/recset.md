---
title: "recset(1)"
name: "recset"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recset/"
description: "recset – manipulate fields in a recfile"
---

<p>recset – manipulate fields in a recfile</p> <h2>SYNOPSIS</h2>
<pre><code>recset [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Alter or delete fields in records.</p>
<dl> 
<dt><b>--no-external</b></dt> 
<dd>don't use external descriptors.</dd> 
<dt><b>--force</b></dt> 
<dd>alter the records even if violating record restrictions.</dd> 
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
</dl> <h3>Field selection options:</h3>
<dl> 
<dt><b>-f</b>, <b>--fields</b>=<i>FIELDS</i></dt> 
<dd>comma-separated list of field names with optional subscripts.</dd>
</dl> <h3>Actions:</h3>
<dl> 
<dt><b>-s</b>, <b>--set</b>=<i>VALUE</i></dt> 
<dd>change the value of the selected fields.</dd> 
<dt><b>-a</b>, <b>--add</b>=<i>VALUE</i></dt> 
<dd>add the selected fields with the given value.</dd> 
<dt><b>-S</b>, <b>--set-add</b>=<i>VALUE</i></dt> 
<dd>change the value of the selected fields. If they don't exist then add a new field with that value.</dd> 
<dt><b>-r</b>, <b>--rename</b>=<i>NAME</i></dt> 
<dd>rename the selected fields to a given name. If an entire record set is selected then the field is renamed in the record descriptor as well.</dd> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>delete the selected fields.</dd> 
<dt><b>-c</b>, <b>--comment</b></dt> 
<dd>comment out the selected fields.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jose E. Marchesi.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-recutils@gnu.org <br/> GNU recutils home page: &lt;https://www.gnu.org/software/recutils/&gt; <br/> General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2020 Jose E. Marchesi. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>recset</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>recset</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info recutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
