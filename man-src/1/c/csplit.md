---
title: "csplit(1)"
name: "csplit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csplit/"
description: "csplit – split a file into sections determined by context lines"
---

<p>csplit – split a file into sections determined by context lines</p> <h2>SYNOPSIS</h2>
<pre><code>csplit [OPTION]... FILE PATTERN...</code></pre><h2>DESCRIPTION</h2>
<p>Output pieces of FILE separated by PATTERN(s) to files 'xx00', 'xx01', ..., and output byte counts of each piece to standard output.</p>
<p>Read standard input if FILE is -</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b, --suffix-format=FORMAT</b></dt> 
<dd>use sprintf FORMAT instead of %02d</dd> 
<dt><b>-f, --prefix=PREFIX</b></dt> 
<dd>use PREFIX instead of 'xx'</dd> 
<dt><b>-k, --keep-files</b></dt> 
<dd>do not remove output files on errors</dd> 
<dt><b>--suppress-matched</b></dt> 
<dd>suppress the lines matching PATTERN</dd> 
<dt><b>-n, --digits=DIGITS</b></dt> 
<dd>use specified number of digits instead of 2</dd> 
<dt><b>-s, --quiet, --silent</b></dt> 
<dd>do not print counts of output file sizes</dd> 
<dt><b>-z, --elide-empty-files</b></dt> 
<dd>suppress empty output files</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Each PATTERN may be:</h3>
<dl> 
<dt>INTEGER</dt> 
<dd>copy up to but not including specified line number</dd> 
<dt>/REGEXP/[OFFSET]</dt> 
<dd>copy up to but not including a matching line</dd> 
<dt>%REGEXP%[OFFSET]</dt> 
<dd>skip to, but not including a matching line</dd> 
<dt>{INTEGER}</dt> 
<dd>repeat the previous pattern specified number of times</dd> 
<dt>{*}</dt> 
<dd>repeat the previous pattern as many times as possible</dd>
</dl>
<p>A line OFFSET is an integer optionally preceded by '+' or '-'</p> <h2>AUTHOR</h2>
<p>Written by Stuart Kemp and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/csplit&gt; <br/> or available locally via: info '(coreutils) csplit invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
