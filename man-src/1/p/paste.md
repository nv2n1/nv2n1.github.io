---

title: "paste(1)"
name: "paste"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paste/"
description: "paste – merge lines of files"
---

<p>paste – merge lines of files</p> <h2>SYNOPSIS</h2>
<pre><code>paste [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Write lines consisting of the sequentially corresponding lines from each FILE, separated by TABs, to standard output. The newline of every line except the line from the last file is replaced with a TAB.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-d, --delimiters=LIST</b></dt> 
<dd>reuse characters from LIST instead of TABs; backslash escapes are supported</dd> 
<dt><b>-s, --serial</b></dt> 
<dd>paste one file at a time instead of in parallel; the newline of every line except the last line in each file is replaced with a TAB</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David M. Ihnat and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/paste&gt; <br/> or available locally via: info '(coreutils) paste invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
