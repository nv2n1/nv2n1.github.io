---

title: "cat(1)"
name: "cat"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cat/"
description: "cat – concatenate files and print on the standard output"
---

<p>cat – concatenate files and print on the standard output</p> <h2>SYNOPSIS</h2>
<pre><code>cat [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Concatenate FILE(s) to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<dl> 
<dt><b>-A, --show-all</b></dt> 
<dd>equivalent to <b>-vET</b></dd> 
<dt><b>-b, --number-nonblank</b></dt> 
<dd>number nonempty output lines, overrides <b>-n</b></dd> 
<dt><b>-e</b></dt> 
<dd>equivalent to <b>-vE</b></dd> 
<dt><b>-E, --show-ends</b></dt> 
<dd>display $ or ^M$ at end of each line</dd> 
<dt><b>-n, --number</b></dt> 
<dd>number all output lines</dd> 
<dt><b>-s, --squeeze-blank</b></dt> 
<dd>suppress repeated empty output lines</dd> 
<dt><b>-t</b></dt> 
<dd>equivalent to <b>-vT</b></dd> 
<dt><b>-T, --show-tabs</b></dt> 
<dd>display TAB characters as ^I</dd> 
<dt><b>-u</b></dt> 
<dd>(ignored)</dd> 
<dt><b>-v, --show-nonprinting</b></dt> 
<dd>use ^ and M- notation, except for LFD and TAB</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>cat f - g</dt> 
<dd>Output f's contents, then standard input, then g's contents.</dd> 
<dt>cat</dt> 
<dd>Copy standard input to standard output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund and Richard M. Stallman.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tac/">tac</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/cat&gt; <br/> or available locally via: info '(coreutils) cat invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
