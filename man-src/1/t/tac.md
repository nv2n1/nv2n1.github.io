---

title: "tac(1)"
name: "tac"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tac/"
description: "tac – concatenate and print files in reverse"
---

<p>tac – concatenate and print files in reverse</p> <h2>SYNOPSIS</h2>
<pre><code>tac [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Write each FILE to standard output, last line first.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b, --before</b></dt> 
<dd>attach the separator before instead of after</dd> 
<dt><b>-r, --regex</b></dt> 
<dd>interpret the separator as a regular expression</dd> 
<dt><b>-s, --separator=STRING</b></dt> 
<dd>use STRING as the separator instead of newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Non-seekable input is buffered to $TMPDIR, defaulting to <i>/tmp</i>.</p> <h2>AUTHOR</h2>
<p>Written by Jay Lepreau and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-rev/">rev</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/tac&gt; <br/> or available locally via: info '(coreutils) tac invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
