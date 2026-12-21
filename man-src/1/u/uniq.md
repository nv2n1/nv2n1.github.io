---

title: "uniq(1)"
name: "uniq"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uniq/"
description: "uniq – report or omit repeated lines"
---

<p>uniq – report or omit repeated lines</p> <h2>SYNOPSIS</h2>
<pre><code>uniq [OPTION]... [INPUT [OUTPUT]]</code></pre><h2>DESCRIPTION</h2>
<p>Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output).</p>
<p>With no options, matching lines are merged to the first occurrence.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c, --count</b></dt> 
<dd>prefix lines by the number of occurrences</dd> 
<dt><b>-d, --repeated</b></dt> 
<dd>only print duplicate lines, one for each group</dd> 
<dt><b>-D</b></dt> 
<dd>print all duplicate lines</dd> 
<dt><b>--all-repeated[=METHOD]</b></dt> 
<dd>like <b>-D</b>, but allow separating groups with an empty line; METHOD={none(default),prepend,separate}</dd> 
<dt><b>-f, --skip-fields=N</b></dt> 
<dd>avoid comparing the first N fields</dd> 
<dt><b>--group[=METHOD]</b></dt> 
<dd>show all items, separating groups with an empty line; METHOD={separate(default),prepend,append,both}</dd> 
<dt><b>-i, --ignore-case</b></dt> 
<dd>ignore differences in case when comparing</dd> 
<dt><b>-s, --skip-chars=N</b></dt> 
<dd>avoid comparing the first N characters</dd> 
<dt><b>-u, --unique</b></dt> 
<dd>only print unique lines</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>-w, --check-chars=N</b></dt> 
<dd>compare no more than N characters in lines</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>A field is a run of blanks (usually spaces and/or TABs), then non-blank characters. Fields are skipped before chars.</p>
<p>'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort <b>-u</b>' without 'uniq'.</p> <h2>AUTHOR</h2>
<p>Written by Richard M. Stallman and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-comm/">comm</a></b>(1), <b><a href="/docs/linux/man/1-join/">join</a></b>(1), <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/uniq&gt; <br/> or available locally via: info '(coreutils) uniq invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
