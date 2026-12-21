---

title: "sum(1)"
name: "sum"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sum/"
description: "sum – checksum and count the blocks in a file"
---

<p>sum – checksum and count the blocks in a file</p> <h2>SYNOPSIS</h2>
<pre><code>sum [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print or check BSD (16-bit) checksums. Legacy interface to the cksum utility.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>use BSD sum algorithm (the default), use 1K blocks</dd> 
<dt><b>-s, --sysv</b></dt> 
<dd>use System V sum algorithm, use 512 bytes blocks</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Kayvan Aghaiepour and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/sum&gt; <br/> or available locally via: info '(coreutils) sum invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
