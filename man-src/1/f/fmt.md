---

title: "fmt(1)"
name: "fmt"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmt/"
description: "fmt – simple optimal text formatter"
---

<p>fmt – simple optimal text formatter</p> <h2>SYNOPSIS</h2>
<pre><code>fmt [-WIDTH] [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Reformat each paragraph in the FILE(s), writing to standard output. The option <b>-WIDTH</b> is an abbreviated form of <b>--width</b>=<i>DIGITS</i>.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-c, --crown-margin</b></dt> 
<dd>preserve indentation of first two lines</dd> 
<dt><b>-p, --prefix=STRING</b></dt> 
<dd>reformat only lines beginning with STRING, reattaching the prefix to reformatted lines</dd> 
<dt><b>-s, --split-only</b></dt> 
<dd>split long lines, but do not refill</dd> 
<dt><b>-t, --tagged-paragraph</b></dt> 
<dd>indentation of first line different from second</dd> 
<dt><b>-u, --uniform-spacing</b></dt> 
<dd>one space between words, two after sentences</dd> 
<dt><b>-w, --width=WIDTH</b></dt> 
<dd>maximum line width (default of 75 columns)</dd> 
<dt><b>-g, --goal=WIDTH</b></dt> 
<dd>goal width (default of 93% of width)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Ross Paterson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/fmt&gt; <br/> or available locally via: info '(coreutils) fmt invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
