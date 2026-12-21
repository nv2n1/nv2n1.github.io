---

title: "timeout(1)"
name: "timeout"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timeout/"
description: "timeout – run a command with a time limit"
---

<p>timeout – run a command with a time limit</p> <h2>SYNOPSIS</h2>
<pre><code>timeout [OPTION]... DURATION COMMAND
    [ARG]...</code></pre><h2>DESCRIPTION</h2>
<p>Start COMMAND, and kill it if still running after DURATION.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-f, --foreground</b></dt> 
<dd>when not running timeout directly from a shell prompt, allow COMMAND to read from the TTY and get TTY signals; in this mode, children of COMMAND will not be timed out</dd> 
<dt><b>-k, --kill-after=DURATION</b></dt> 
<dd>also send a KILL signal if COMMAND is still running this long after the initial signal was sent</dd> 
<dt><b>-p, --preserve-status</b></dt> 
<dd>exit with the same status as COMMAND, even when the command times out</dd> 
<dt><b>-s, --signal=SIGNAL</b></dt> 
<dd>specify the signal to be sent on timeout; SIGNAL may be a name like 'HUP' or a number; see 'kill <b>-l</b>' for a list of signals</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>diagnose to standard error any signal sent upon timeout</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>DURATION is a floating point number with an optional suffix: 's' for seconds (the default), 'm' for minutes, 'h' for hours or 'd' for days. A duration of 0 disables the associated timeout.</p>
<p>Upon timeout, send the TERM signal to COMMAND, if no other SIGNAL specified. The TERM signal kills any process that does not block or catch that signal. It may be necessary to use the KILL signal, since this signal can't be caught.</p> <h3>Exit status:</h3>
<dl> 
<dt>124</dt> 
<dd>if COMMAND times out, and <b>--preserve-status</b> is not specified</dd> 
<dt>125</dt> 
<dd>if the timeout command itself fails</dd> 
<dt>126</dt> 
<dd>if COMMAND is found but cannot be invoked</dd> 
<dt>127</dt> 
<dd>if COMMAND cannot be found</dd> 
<dt>137</dt> 
<dd>if COMMAND (or timeout itself) is sent the KILL (9) signal (128+9)</dd> 
<dt>-</dt> 
<dd>the exit status of COMMAND otherwise</dd>
</dl> <h2>BUGS</h2>
<p>Some platforms don't currently support timeouts beyond the year 2038.</p> <h2>AUTHOR</h2>
<p>Written by Padraig Brady.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/timeout&gt; <br/> or available locally via: info '(coreutils) timeout invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
