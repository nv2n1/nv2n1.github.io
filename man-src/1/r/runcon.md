---

title: "runcon(1)"
name: "runcon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runcon/"
description: "runcon – run command with specified security context"
---

<p>runcon – run command with specified security context</p> <h2>SYNOPSIS</h2>
<pre><code>runcon [CONTEXT COMMAND [ARG]...]
  
  runcon [-c] [-u USER] [-r ROLE] [-t TYPE]
    [-l RANGE] COMMAND [ARG]...</code></pre><h2>DESCRIPTION</h2>
<p>Run COMMAND with completely-specified CONTEXT, or with current or transitioned security context modified by one or more of LEVEL, ROLE, TYPE, and USER.</p>
<p>If none of <i>-c</i>, <i>-t</i>, <i>-u</i>, <i>-r</i>, or <i>-l</i>, is specified, the first argument is used as the complete context. Any additional arguments after <i>COMMAND</i> are interpreted as arguments to the command.</p>
<p>Only carefully-chosen contexts are likely to run successfully.</p>
<p>Run a program in a different SELinux security context. With neither CONTEXT nor COMMAND, print the current security context.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt>CONTEXT</dt> 
<dd>Complete security context</dd> 
<dt><b>-c, --compute</b></dt> 
<dd>compute process transition context before modifying</dd> 
<dt><b>-t, --type=TYPE</b></dt> 
<dd>type (for same role as parent)</dd> 
<dt><b>-u, --user=USER</b></dt> 
<dd>user identity</dd> 
<dt><b>-r, --role=ROLE</b></dt> 
<dd>role</dd> 
<dt><b>-l, --range=RANGE</b></dt> 
<dd>levelrange</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the runcon command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Russell Coker.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/runcon&gt; <br/> or available locally via: info '(coreutils) runcon invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
