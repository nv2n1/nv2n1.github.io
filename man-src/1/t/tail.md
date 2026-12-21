---

title: "tail(1)"
name: "tail"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tail/"
description: "tail – output the last part of files"
---

<p>tail – output the last part of files</p> <h2>SYNOPSIS</h2>
<pre><code>tail [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c, --bytes=[+]NUM</b></dt> 
<dd>output the last NUM bytes; or use <b>-c</b> +NUM to output starting with byte NUM of each file</dd> 
<dt><b>--debug</b></dt> 
<dd>indicate which <b>--follow</b> implementation is used</dd> 
<dt><b>-f, --follow[={name|descriptor}]</b></dt> 
<dd>output appended data as the file grows; an absent option argument means 'descriptor'</dd> 
<dt><b>-F</b></dt> 
<dd>same as <b>--follow</b>=<i>name</i> <b>--retry</b></dd> 
<dt><b>-n, --lines=[+]NUM</b></dt> 
<dd>output the last NUM lines, instead of the last 10; or use <b>-n</b> +NUM to skip NUM-1 lines at the start</dd> 
<dt><b>--max-unchanged-stats=N</b></dt> 
<dd>with <b>--follow</b>=<i>name</i>, reopen a FILE which has not changed size after N (default 5) iterations to see if it has been unlinked or renamed (this is the usual case of rotated log files); with inotify, this option is rarely useful</dd> 
<dt><b>--pid=PID</b></dt> 
<dd>with <b>-f</b>, exit after PID no longer exists; can be repeated to watch multiple processes</dd> 
<dt><b>-q, --quiet, --silent</b></dt> 
<dd>never output headers giving file names</dd> 
<dt><b>--retry</b></dt> 
<dd>keep trying to open a file if it is inaccessible</dd> 
<dt><b>-s, --sleep-interval=N</b></dt> 
<dd>with <b>-f</b>, sleep for approximately N seconds (default 1.0) between iterations; with inotify and <b>--pid</b>=<i>P</i>, check process P at least once every N seconds</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>always output headers giving file names</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>NUM may have a multiplier suffix: b 512, kB 1000, K 1024, MB 1000*1000, M 1024*1024, GB 1000*1000*1000, G 1024*1024*1024, and so on for T, P, E, Z, Y, R, Q. Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p>
<p>With <b>--follow</b> (<b>-f</b>), tail defaults to following the file descriptor, which means that even if a tail'ed file is renamed, tail will continue to track its end. This default behavior is not desirable when you really want to track the actual name of the file, not the file descriptor (e.g., log rotation). Use <b>--follow</b>=<i>name</i> in that case. That causes tail to track the named file in a way that accommodates renaming, removal and creation.</p> <h2>AUTHOR</h2>
<p>Written by Paul Rubin, David MacKenzie, Ian Lance Taylor, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-head/">head</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/tail&gt; <br/> or available locally via: info '(coreutils) tail invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
