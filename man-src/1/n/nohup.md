---

title: "nohup(1)"
name: "nohup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nohup/"
description: "nohup – run a command immune to hangups, with output to a non-tty"
---

<p>nohup – run a command immune to hangups, with output to a non-tty</p> <h2>SYNOPSIS</h2>
<pre><code>nohup COMMAND [ARG]...
  
  nohup OPTION</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND, ignoring hangup signals.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>If standard input is a terminal, redirect it from an unreadable file. If standard output is a terminal, append output to 'nohup.out' if possible, '$HOME/nohup.out' otherwise. If standard error is a terminal, redirect it to standard output. To save output to FILE, use 'nohup COMMAND &gt; FILE'.</p>
<p>Your shell may have its own version of nohup, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the nohup command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/nohup&gt; <br/> or available locally via: info '(coreutils) nohup invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
