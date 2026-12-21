---

title: "unexpand(1)"
name: "unexpand"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unexpand/"
description: "unexpand – convert spaces to tabs"
---

<p>unexpand – convert spaces to tabs</p> <h2>SYNOPSIS</h2>
<pre><code>unexpand [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Convert blanks in each FILE to tabs, writing to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>convert all blanks, instead of just initial blanks</dd> 
<dt><b>--first-only</b></dt> 
<dd>convert only leading sequences of blanks (overrides <b>-a</b>)</dd> 
<dt><b>-t, --tabs=N</b></dt> 
<dd>have tabs N characters apart instead of 8 (enables <b>-a</b>)</dd> 
<dt><b>-t, --tabs=LIST</b></dt> 
<dd>use comma separated list of tab positions. The last specified position can be prefixed with '/' to specify a tab size to use after the last explicitly specified tab stop. Also a prefix of '+' can be used to align remaining tab stops relative to the last specified tab stop instead of the first column</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-expand/">expand</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/unexpand&gt; <br/> or available locally via: info '(coreutils) unexpand invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
