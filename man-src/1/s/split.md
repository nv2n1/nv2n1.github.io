---

title: "split(1)"
name: "split"
section: "1"
letter: "s"
url: "/docs/linux/man/1-split/"
description: "split – split a file into pieces"
---

<p>split – split a file into pieces</p> <h2>SYNOPSIS</h2>
<pre><code>split [OPTION]... [FILE [PREFIX]]</code></pre><h2>DESCRIPTION</h2>
<p>Output pieces of FILE to PREFIXaa, PREFIXab, ...; default size is 1000 lines, and default PREFIX is 'x'.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --suffix-length=N</b></dt> 
<dd>generate suffixes of length N (default 2)</dd> 
<dt><b>--additional-suffix=SUFFIX</b></dt> 
<dd>append an additional SUFFIX to file names</dd> 
<dt><b>-b, --bytes=SIZE</b></dt> 
<dd>put SIZE bytes per output file</dd> 
<dt><b>-C, --line-bytes=SIZE</b></dt> 
<dd>put at most SIZE bytes of records per output file</dd> 
<dt><b>-d</b></dt> 
<dd>use numeric suffixes starting at 0, not alphabetic</dd> 
<dt><b>--numeric-suffixes[=FROM]</b></dt> 
<dd>same as <b>-d</b>, but allow setting the start value</dd> 
<dt><b>-x</b></dt> 
<dd>use hex suffixes starting at 0, not alphabetic</dd> 
<dt><b>--hex-suffixes[=FROM]</b></dt> 
<dd>same as <b>-x</b>, but allow setting the start value</dd> 
<dt><b>-e, --elide-empty-files</b></dt> 
<dd>do not generate empty output files with '-n'</dd> 
<dt><b>--filter=COMMAND</b></dt> 
<dd>write to shell COMMAND; file name is $FILE</dd> 
<dt><b>-l, --lines=NUMBER</b></dt> 
<dd>put NUMBER lines/records per output file</dd> 
<dt><b>-n, --number=CHUNKS</b></dt> 
<dd>generate CHUNKS output files; see explanation below</dd> 
<dt><b>-t, --separator=SEP</b></dt> 
<dd>use SEP instead of newline as the record separator; '\0' (zero) specifies the NUL character</dd> 
<dt><b>-u, --unbuffered</b></dt> 
<dd>immediately copy input to output with '-n r/...'</dd> 
<dt><b>--verbose</b></dt> 
<dd>print a diagnostic just before each output file is opened</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The SIZE argument is an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T,P,E,Z,Y,R,Q (powers of 1024) or KB,MB,... (powers of 1000). Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p> <h3>CHUNKS may be:</h3>
<dl> 
<dt>N</dt> 
<dd>split into N files based on size of input</dd> 
<dt>K/N</dt> 
<dd>output Kth of N to standard output</dd> 
<dt>l/N</dt> 
<dd>split into N files without splitting lines/records</dd> 
<dt>l/K/N</dt> 
<dd>output Kth of N to standard output without splitting lines/records</dd> 
<dt>r/N</dt> 
<dd>like 'l' but use round robin distribution</dd> 
<dt>r/K/N</dt> 
<dd>likewise but only output Kth of N to standard output</dd>
</dl>
<p><b>-n</b> (except <b>-nr</b>) will buffer to $TMPDIR, defaulting to <i>/tmp</i>, if the input size cannot easily be determined.</p> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund and Richard M. Stallman.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/split&gt; <br/> or available locally via: info '(coreutils) split invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
