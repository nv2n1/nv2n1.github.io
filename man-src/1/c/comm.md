---
title: "comm(1)"
name: "comm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comm/"
description: "comm – compare two sorted files line by line"
---

<p>comm – compare two sorted files line by line</p> <h2>SYNOPSIS</h2>
<pre><code>comm [OPTION]... FILE1 FILE2</code></pre><h2>DESCRIPTION</h2>
<p>Compare sorted files FILE1 and FILE2 line by line.</p>
<p>When FILE1 or FILE2 (not both) is -, read standard input.</p>
<p>With no options, produce three-column output. Column one contains lines unique to FILE1, column two contains lines unique to FILE2, and column three contains lines common to both files.</p>
<dl> 
<dt><b>-1</b></dt> 
<dd>suppress column 1 (lines unique to FILE1)</dd> 
<dt><b>-2</b></dt> 
<dd>suppress column 2 (lines unique to FILE2)</dd> 
<dt><b>-3</b></dt> 
<dd>suppress column 3 (lines that appear in both files)</dd> 
<dt><b>--check-order</b></dt> 
<dd>check that the input is correctly sorted, even if all input lines are pairable</dd> 
<dt><b>--nocheck-order</b></dt> 
<dd>do not check that the input is correctly sorted</dd> 
<dt><b>--output-delimiter=STR</b></dt> 
<dd>separate columns with STR</dd> 
<dt><b>--total</b></dt> 
<dd>output a summary</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Comparisons honor the rules specified by 'LC_COLLATE'.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>comm -12 file1 file2</dt> 
<dd>Print only lines present in both file1 and file2.</dd> 
<dt>comm -3 file1 file2</dt> 
<dd>Print lines in file1 not in file2, and vice versa.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Richard M. Stallman and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-join/">join</a></b>(1), <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/comm&gt; <br/> or available locally via: info '(coreutils) comm invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
