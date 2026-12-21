---

title: "truncate(1)"
name: "truncate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-truncate/"
description: "truncate – shrink or extend the size of a file to the specified size"
---

<p>truncate – shrink or extend the size of a file to the specified size</p> <h2>SYNOPSIS</h2>
<pre><code>truncate OPTION... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Shrink or extend the size of each FILE to the specified size</p>
<p>A FILE argument that does not exist is created.</p>
<p>If a FILE is larger than the specified size, the extra data is lost. If a FILE is shorter, it is extended and the sparse extended part (hole) reads as zero bytes.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c, --no-create</b></dt> 
<dd>do not create any files</dd> 
<dt><b>-o, --io-blocks</b></dt> 
<dd>treat SIZE as number of IO blocks instead of bytes</dd> 
<dt><b>-r, --reference=RFILE</b></dt> 
<dd>base size on RFILE</dd> 
<dt><b>-s, --size=SIZE</b></dt> 
<dd>set or adjust the file size by SIZE bytes</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The SIZE argument is an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T,P,E,Z,Y,R,Q (powers of 1024) or KB,MB,... (powers of 1000). Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p>
<p>SIZE may also be prefixed by one of the following modifying characters: '+' extend by, '-' reduce by, '&lt;' at most, '&gt;' at least, '/' round down to multiple of, '%' round up to multiple of.</p> <h2>AUTHOR</h2>
<p>Written by Padraig Brady.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/truncate&gt; <br/> or available locally via: info '(coreutils) truncate invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
