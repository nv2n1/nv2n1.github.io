---

title: "fold(1)"
name: "fold"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fold/"
description: "fold – wrap each input line to fit in specified width"
---

<p>fold – wrap each input line to fit in specified width</p> <h2>SYNOPSIS</h2>
<pre><code>fold [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Wrap input lines in each FILE, writing to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b, --bytes</b></dt> 
<dd>count bytes rather than columns</dd> 
<dt><b>-c, --characters</b></dt> 
<dd>count characters rather than columns</dd> 
<dt><b>-s, --spaces</b></dt> 
<dd>break after blanks, or in words greater than WIDTH</dd> 
<dt><b>-w, --width=WIDTH</b></dt> 
<dd>use WIDTH columns instead of 80</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/fold&gt; <br/> or available locally via: info '(coreutils) fold invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
