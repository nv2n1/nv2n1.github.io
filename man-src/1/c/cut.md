---
title: "cut(1)"
name: "cut"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cut/"
description: "cut – remove sections from each line of files"
---

<p>cut – remove sections from each line of files</p> <h2>SYNOPSIS</h2>
<pre><code>cut OPTION... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print selected parts of lines from each FILE to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-b, --bytes=LIST</b></dt> 
<dd>select only these bytes</dd> 
<dt><b>-c, --characters=LIST</b></dt> 
<dd>select only these characters</dd> 
<dt><b>-d, --delimiter=DELIM</b></dt> 
<dd>use DELIM instead of TAB for field delimiter</dd> 
<dt><b>-f, --fields=LIST</b></dt> 
<dd>select only these fields; also print any line that contains no delimiter character, unless the <b>-s</b> option is specified</dd> 
<dt><b>-n</b></dt> 
<dd>(ignored)</dd> 
<dt><b>--complement</b></dt> 
<dd>complement the set of selected bytes, characters or fields</dd> 
<dt><b>-s, --only-delimited</b></dt> 
<dd>do not print lines not containing delimiters</dd> 
<dt><b>--output-delimiter=STRING</b></dt> 
<dd>use STRING as the output delimiter; the default is to use the input delimiter</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Use one, and only one of <b>-b</b>, <b>-c</b> or <b>-f</b>. Each LIST is made up of one range, or many ranges separated by commas. Selected input is written in the same order that it is read, and is written exactly once. Each range is one of:</p>
<dl> 
<dt>N</dt> 
<dd>N'th byte, character or field, counted from 1</dd> 
<dt>N-</dt> 
<dd>from N'th byte, character or field, to end of line</dd> 
<dt>N-M</dt> 
<dd>from N'th to M'th (included) byte, character or field</dd> 
<dt><b>-M</b></dt> 
<dd>from first to M'th (included) byte, character or field</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David M. Ihnat, David MacKenzie, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/cut&gt; <br/> or available locally via: info '(coreutils) cut invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
