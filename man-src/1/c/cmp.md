---
title: "cmp(1)"
name: "cmp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmp/"
description: "cmp – compare two files byte by byte"
---

<p>cmp – compare two files byte by byte</p> <h2>SYNOPSIS</h2>
<pre><code>cmp [OPTION]... FILE1 [FILE2 [SKIP1
    [SKIP2]]]</code></pre><h2>DESCRIPTION</h2>
<p>Compare two files byte by byte.</p>
<p>The optional SKIP1 and SKIP2 specify the number of bytes to skip at the beginning of each file (zero by default).</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b</b>, <b>--print-bytes</b></dt> 
<dd>print differing bytes</dd> 
<dt><b>-i</b>, <b>--ignore-initial</b>=<i>SKIP</i></dt> 
<dd>skip first SKIP bytes of both inputs</dd> 
<dt><b>-i</b>, <b>--ignore-initial</b>=<i>SKIP1</i>:SKIP2</dt> 
<dd>skip first SKIP1 bytes of FILE1 and first SKIP2 bytes of FILE2</dd> 
<dt><b>-l</b>, <b>--verbose</b></dt> 
<dd>output byte numbers and differing byte values</dd> 
<dt><b>-n</b>, <b>--bytes</b>=<i>LIMIT</i></dt> 
<dd>compare at most LIMIT bytes</dd> 
<dt><b>-s</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>suppress all normal output</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>SKIP values may be followed by the following multiplicative suffixes: kB 1000, K 1024, MB 1,000,000, M 1,048,576, GB 1,000,000,000, G 1,073,741,824, and so on for T, P, E, Z, Y.</p>
<p>If a FILE is '-' or missing, read standard input. Exit status is 0 if inputs are the same, 1 if different, 2 if trouble.</p> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-diffutils@gnu.org <br/> GNU diffutils home page: &lt;https://www.gnu.org/software/diffutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-diff3/">diff3</a></b>(1), <b><a href="/docs/linux/man/1-sdiff/">sdiff</a></b>(1)</p>
<p>The full documentation for <b>cmp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>cmp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info cmp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
