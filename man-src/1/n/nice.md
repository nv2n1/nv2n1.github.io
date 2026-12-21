---

title: "nice(1)"
name: "nice"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nice/"
description: "nice – run a program with modified scheduling priority"
---

<p>nice – run a program with modified scheduling priority</p> <h2>SYNOPSIS</h2>
<pre><code>nice [OPTION] [COMMAND [ARG]...]</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND with an adjusted niceness, which affects process scheduling. With no COMMAND, print the current niceness. Niceness values range from <b>-20</b> (most favorable to the process) to 19 (least favorable to the process).</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-n, --adjustment=N</b></dt> 
<dd>add integer N to the niceness (default 10)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Your shell may have its own version of nice, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.</p> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the nice command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-nice/">nice</a></b>(2), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/nice&gt; <br/> or available locally via: info '(coreutils) nice invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
