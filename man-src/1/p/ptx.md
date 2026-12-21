---

title: "ptx(1)"
name: "ptx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptx/"
description: "ptx – produce a permuted index of file contents"
---

<p>ptx – produce a permuted index of file contents</p> <h2>SYNOPSIS</h2>
<pre><code>ptx [OPTION]... [INPUT]... (without
    -G)
  
  ptx -G [OPTION]... [INPUT [OUTPUT]]</code></pre><h2>DESCRIPTION</h2>
<p>Output a permuted index, including context, of the words in the input files.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-A, --auto-reference</b></dt> 
<dd>output automatically generated references</dd> 
<dt><b>-G, --traditional</b></dt> 
<dd>behave more like System V 'ptx'</dd> 
<dt><b>-F, --flag-truncation=STRING</b></dt> 
<dd>use STRING for flagging line truncations. The default is '/'</dd> 
<dt><b>-M, --macro-name=STRING</b></dt> 
<dd>macro name to use instead of 'xx'</dd> 
<dt><b>-O, --format=roff</b></dt> 
<dd>generate output as roff directives</dd> 
<dt><b>-R, --right-side-refs</b></dt> 
<dd>put references at right, not counted in <b>-w</b></dd> 
<dt><b>-S, --sentence-regexp=REGEXP</b></dt> 
<dd>for end of lines or end of sentences</dd> 
<dt><b>-T, --format=tex</b></dt> 
<dd>generate output as TeX directives</dd> 
<dt><b>-W, --word-regexp=REGEXP</b></dt> 
<dd>use REGEXP to match each keyword</dd> 
<dt><b>-b, --break-file=FILE</b></dt> 
<dd>word break characters in this FILE</dd> 
<dt><b>-f, --ignore-case</b></dt> 
<dd>fold lower case to upper case for sorting</dd> 
<dt><b>-g, --gap-size=NUMBER</b></dt> 
<dd>gap size in columns between output fields</dd> 
<dt><b>-i, --ignore-file=FILE</b></dt> 
<dd>read ignore word list from FILE</dd> 
<dt><b>-o, --only-file=FILE</b></dt> 
<dd>read only word list from this FILE</dd> 
<dt><b>-r, --references</b></dt> 
<dd>first field of each line is a reference</dd> 
<dt><b>-t, --typeset-mode</b></dt> 
<dd>change the default width from 72 to 100</dd> 
<dt><b>-w, --width=NUMBER</b></dt> 
<dd>output width in columns, reference excluded</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by F. Pinard.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/ptx&gt; <br/> or available locally via: info '(coreutils) ptx invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
