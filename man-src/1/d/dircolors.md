---

title: "dircolors(1)"
name: "dircolors"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dircolors/"
description: "dircolors – color setup for ls"
---

<p>dircolors – color setup for ls</p> <h2>SYNOPSIS</h2>
<pre><code>dircolors [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Output commands to set the LS_COLORS environment variable.</p> <h3>Determine format of output:</h3>
<dl> 
<dt><b>-b, --sh, --bourne-shell</b></dt> 
<dd>output Bourne shell code to set LS_COLORS</dd> 
<dt><b>-c, --csh, --c-shell</b></dt> 
<dd>output C shell code to set LS_COLORS</dd> 
<dt><b>-p, --print-database</b></dt> 
<dd>output defaults</dd> 
<dt><b>--print-ls-colors</b></dt> 
<dd>output fully escaped colors for display</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If FILE is specified, read it to determine which colors to use for which file types and extensions. Otherwise, a precompiled database is used. For details on the format of these files, run 'dircolors <b>--print-database</b>'.</p> <h2>AUTHOR</h2>
<p>Written by H. Peter Anvin.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/dircolors&gt; <br/> or available locally via: info '(coreutils) dircolors invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
