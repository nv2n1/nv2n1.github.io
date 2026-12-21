---

title: "wc(1)"
name: "wc"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wc/"
description: "wc – print newline, word, and byte counts for each file"
---

<p>wc – print newline, word, and byte counts for each file</p> <h2>SYNOPSIS</h2>
<pre><code>wc [OPTION]... [FILE]...
  
  wc [OPTION]... --files0-from=F</code></pre><h2>DESCRIPTION</h2>
<p>Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. A word is a nonempty sequence of non white space delimited by white space characters or by start or end of input.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length.</p>
<dl> 
<dt><b>-c, --bytes</b></dt> 
<dd>print the byte counts</dd> 
<dt><b>-m, --chars</b></dt> 
<dd>print the character counts</dd> 
<dt><b>-l, --lines</b></dt> 
<dd>print the newline counts</dd> 
<dt><b>--debug</b></dt> 
<dd>indicate what line count acceleration is used</dd> 
<dt><b>--files0-from=F</b></dt> 
<dd>read input from the files specified by NUL-terminated names in file F; If F is -, read names from standard input</dd> 
<dt><b>-L, --max-line-length</b></dt> 
<dd>print the maximum display width</dd> 
<dt><b>-w, --words</b></dt> 
<dd>print the word counts</dd> 
<dt><b>--total=WHEN</b></dt> 
<dd>when to print a line with total counts; WHEN can be: auto, always, only, never</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Paul Rubin and David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/wc&gt; <br/> or available locally via: info '(coreutils) wc invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
