---

title: "head(1)"
name: "head"
section: "1"
letter: "h"
url: "/docs/linux/man/1-head/"
description: "head – output the first part of files"
---

<p>head – output the first part of files</p> <h2>SYNOPSIS</h2>
<pre><code>head [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c, --bytes=[-]NUM</b></dt> 
<dd>print the first NUM bytes of each file; with the leading '-', print all but the last NUM bytes of each file</dd> 
<dt><b>-n, --lines=[-]NUM</b></dt> 
<dd>print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file</dd> 
<dt><b>-q, --quiet, --silent</b></dt> 
<dd>never print headers giving file names</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>always print headers giving file names</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>NUM may have a multiplier suffix: b 512, kB 1000, K 1024, MB 1000*1000, M 1024*1024, GB 1000*1000*1000, G 1024*1024*1024, and so on for T, P, E, Z, Y, R, Q. Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p> <h2>AUTHOR</h2>
<p>Written by David MacKenzie and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tail/">tail</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/head&gt; <br/> or available locally via: info '(coreutils) head invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
