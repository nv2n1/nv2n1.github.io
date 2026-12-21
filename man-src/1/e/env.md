---

title: "env(1)"
name: "env"
section: "1"
letter: "e"
url: "/docs/linux/man/1-env/"
description: "env – run a program in a modified environment"
---

<p>env – run a program in a modified environment</p> <h2>SYNOPSIS</h2>
<pre><code>env [OPTION]... [-] [NAME=VALUE]...
    [COMMAND [ARG]...]</code></pre><h2>DESCRIPTION</h2>
<p>Set each NAME to VALUE in the environment and run COMMAND.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --argv0=ARG</b></dt> 
<dd>pass ARG as the zeroth argument of COMMAND</dd> 
<dt><b>-i, --ignore-environment</b></dt> 
<dd>start with an empty environment</dd> 
<dt><b>-0, --null</b></dt> 
<dd>end each output line with NUL, not newline</dd> 
<dt><b>-u, --unset=NAME</b></dt> 
<dd>remove variable from the environment</dd> 
<dt><b>-C, --chdir=DIR</b></dt> 
<dd>change working directory to DIR</dd> 
<dt><b>-S, --split-string=S</b></dt> 
<dd>process and split S into separate arguments; used to pass multiple arguments on shebang lines</dd> 
<dt><b>--block-signal[=SIG]</b></dt> 
<dd>block delivery of SIG signal(s) to COMMAND</dd> 
<dt><b>--default-signal[=SIG]</b></dt> 
<dd>reset handling of SIG signal(s) to the default</dd> 
<dt><b>--ignore-signal[=SIG]</b></dt> 
<dd>set handling of SIG signal(s) to do nothing</dd> 
<dt><b>--list-signal-handling</b></dt> 
<dd>list non default signal handling to standard error</dd> 
<dt><b>-v, --debug</b></dt> 
<dd>print verbose information for each processing step</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>A mere - implies <b>-i</b>. If no COMMAND, print the resulting environment.</p>
<p>SIG may be a signal name like 'PIPE', or a signal number like '13'. Without SIG, all known signals are included. Multiple signals can be comma-separated. An empty SIG argument is a no-op.</p> <h3>Exit status:</h3>
<dl> 
<dt>125</dt> 
<dd>if the env command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>SCRIPT OPTION HANDLING</h2>
<p>The <b>-S</b> option allows specifying multiple arguments in a script. Running a script named <b>1.pl</b> containing the following first line:</p>
 <pre>#!/usr/bin/env -S perl -w -T
...</pre> <p>Will execute <b>perl -w -T 1.pl</b></p>
<p>Without the <b>'-S'</b> parameter the script will likely fail with:</p>
 <pre>/usr/bin/env: 'perl -w -T': No such file or directory</pre> <p>See the full documentation for more details.</p> <h2>NOTES</h2>
<p>POSIX's <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3p) pages says:</p>
<p>&quot;many existing applications wrongly assume that they start with certain signals set to the default action and/or unblocked.... Therefore, it is best not to block or ignore signals across execs without explicit reason to do so, and especially not to block signals across execs of arbitrary (not closely cooperating) programs.&quot;</p> <h2>AUTHOR</h2>
<p>Written by Richard Mlynarik, David MacKenzie, and Assaf Gordon.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/env&gt; <br/> or available locally via: info '(coreutils) env invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
