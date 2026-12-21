---

title: "shuf(1)"
name: "shuf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shuf/"
description: "shuf – generate random permutations"
---

<p>shuf – generate random permutations</p> <h2>SYNOPSIS</h2>
<pre><code>shuf [OPTION]... [FILE]
  
  shuf -e [OPTION]... [ARG]...
  
  shuf -i LO-HI [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Write a random permutation of the input lines to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-e, --echo</b></dt> 
<dd>treat each ARG as an input line</dd> 
<dt><b>-i, --input-range=LO-HI</b></dt> 
<dd>treat each number LO through HI as an input line</dd> 
<dt><b>-n, --head-count=COUNT</b></dt> 
<dd>output at most COUNT lines</dd> 
<dt><b>-o, --output=FILE</b></dt> 
<dd>write result to FILE instead of standard output</dd> 
<dt><b>--random-source=FILE</b></dt> 
<dd>get random bytes from FILE</dd> 
<dt><b>-r, --repeat</b></dt> 
<dd>output lines can be repeated</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/shuf&gt; <br/> or available locally via: info '(coreutils) shuf invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
