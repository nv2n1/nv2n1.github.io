---

title: "join(1)"
name: "join"
section: "1"
letter: "j"
url: "/docs/linux/man/1-join/"
description: "join – join lines of two files on a common field"
---

<p>join – join lines of two files on a common field</p> <h2>SYNOPSIS</h2>
<pre><code>join [OPTION]... FILE1 FILE2</code></pre><h2>DESCRIPTION</h2>
<p>For each pair of input lines with identical join fields, write a line to standard output. The default join field is the first, delimited by blanks.</p>
<p>When FILE1 or FILE2 (not both) is -, read standard input.</p>
<dl> 
<dt><b>-a FILENUM</b></dt> 
<dd>also print unpairable lines from file FILENUM, where FILENUM is 1 or 2, corresponding to FILE1 or FILE2</dd> 
<dt><b>-e STRING</b></dt> 
<dd>replace missing (empty) input fields with STRING; I.e., missing fields specified with '-12jo' options</dd> 
<dt><b>-i, --ignore-case</b></dt> 
<dd>ignore differences in case when comparing fields</dd> 
<dt><b>-j FIELD</b></dt> 
<dd>equivalent to '-1 FIELD <b>-2</b> FIELD'</dd> 
<dt><b>-o FORMAT</b></dt> 
<dd>obey FORMAT while constructing output line</dd> 
<dt><b>-t CHAR</b></dt> 
<dd>use CHAR as input and output field separator</dd> 
<dt><b>-v FILENUM</b></dt> 
<dd>like <b>-a</b> FILENUM, but suppress joined output lines</dd> 
<dt><b>-1 FIELD</b></dt> 
<dd>join on this FIELD of file 1</dd> 
<dt><b>-2 FIELD</b></dt> 
<dd>join on this FIELD of file 2</dd> 
<dt><b>--check-order</b></dt> 
<dd>check that the input is correctly sorted, even if all input lines are pairable</dd> 
<dt><b>--nocheck-order</b></dt> 
<dd>do not check that the input is correctly sorted</dd> 
<dt><b>--header</b></dt> 
<dd>treat the first line in each file as field headers, print them without trying to pair them</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Unless <b>-t</b> CHAR is given, leading blanks separate fields and are ignored, else fields are separated by CHAR. Any FIELD is a field number counted from 1. FORMAT is one or more comma or blank separated specifications, each being 'FILENUM.FIELD' or '0'. Default FORMAT outputs the join field, the remaining fields from FILE1, the remaining fields from FILE2, all separated by CHAR. If FORMAT is the keyword 'auto', then the first line of each file determines the number of fields output for each line.</p>
<p>Important: FILE1 and FILE2 must be sorted on the join fields. E.g., use &quot;sort <b>-k</b> 1b,1&quot; if 'join' has no options, or use &quot;join <b>-t</b> ''&quot; if 'sort' has no options. Comparisons honor the rules specified by 'LC_COLLATE'. If the input is not sorted and some lines cannot be joined, a warning message will be given.</p> <h2>AUTHOR</h2>
<p>Written by Mike Haertel.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-comm/">comm</a></b>(1), <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/join&gt; <br/> or available locally via: info '(coreutils) join invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
