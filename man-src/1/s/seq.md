---

title: "seq(1)"
name: "seq"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seq/"
description: "seq – print a sequence of numbers"
---

<p>seq – print a sequence of numbers</p> <h2>SYNOPSIS</h2>
<pre><code>seq [OPTION]... LAST
  
  seq [OPTION]... FIRST LAST
  
  seq [OPTION]... FIRST INCREMENT LAST</code></pre><h2>DESCRIPTION</h2>
<p>Print numbers from FIRST to LAST, in steps of INCREMENT.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-f, --format=FORMAT</b></dt> 
<dd>use printf style floating-point FORMAT</dd> 
<dt><b>-s, --separator=STRING</b></dt> 
<dd>use STRING to separate numbers (default: \n)</dd> 
<dt><b>-w, --equal-width</b></dt> 
<dd>equalize width by padding with leading zeroes</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If FIRST or INCREMENT is omitted, it defaults to 1. That is, an omitted INCREMENT defaults to 1 even when LAST is smaller than FIRST. The sequence of numbers ends when the sum of the current number and INCREMENT would become greater than LAST. FIRST, INCREMENT, and LAST are interpreted as floating point values. INCREMENT is usually positive if FIRST is smaller than LAST, and INCREMENT is usually negative if FIRST is greater than LAST. INCREMENT must not be 0; none of FIRST, INCREMENT and LAST may be NaN. FORMAT must be suitable for printing one argument of type 'double'; it defaults to %.PRECf if FIRST, INCREMENT, and LAST are all fixed point decimal numbers with maximum precision PREC, and to %g otherwise.</p> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/seq&gt; <br/> or available locally via: info '(coreutils) seq invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
