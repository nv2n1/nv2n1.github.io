---

title: "kill(1)"
name: "kill"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kill/"
description: "kill – send a signal to one or more processes"
---

<p>kill – send a signal to one or more processes</p> <h2>SYNOPSIS</h2>
<p>kill [-q value|--queue value] pid ...</p><p>kill -signal [-q value|--queue value] pid-or-pgid ... kill -s signal [-q value|--queue value] pid-or-pgid ... kill --signal signal [-q value|--queue value] pid-or-pgid ...</p><p>kill -l [signal] kill --list [signal]</p><p>kill -L kill --table</p><h2>DESCRIPTION</h2>
<p><b>kill</b> sends a signal to one or more processes by <i>pid</i> or <i>pgid</i>, a process or process group identifier. <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) explains the varieties and behavior of signals. <b>kill</b>'s default signal is TERM. The <b>-l</b> and <b>-L</b> options list available signals. Particularly useful signals include HUP, INT, KILL, STOP, CONT, and 0. Specify signals by number, by name, or by name with a “SIG” prefix; for example, <b>-9</b>, <b>-SIGKILL</b>, and <b>-KILL</b> are equivalent. A negative operand selects a process group; see the PGID column in <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command output. A <i>pid</i> of <b>-1</b> is special; it indicates all processes except the <b>kill</b> process itself and <b><a href="/docs/linux/man/8-init/">init</a></b>(8).</p>
<p>The <b>-q</b> option uses an alternative signaling method to to additionally transmit an integral <i>value</i> to a receiving process. If that process has installed a handler for the signal and specified the SA_SIGINFO flag to <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), then it can obtain this datum via the <i>si_value</i> field of the <i>siginfo_t</i> structure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b><i>signal</i></dt> 
 
<dt><b>-s</b><i> signal</i></dt> 
 
<dt><b>--signal</b><i> signal</i></dt> 
<dd>Send <i>signal</i> by name or number as described above. If <i>signal</i> is 0 (zero), <b>kill</b> sends no signal, but still validates its operands; this behavior permits the caller to check whether the specified <i>pid</i>s and/or <i>pgid</i>s exist and it has permission to send them signals.</dd> 
<dt><b>-q</b><i> value</i></dt> 
 
<dt><b>--queue</b><i> value</i></dt> 
<dd>Use <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) rather than <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) to additionally send <i>value</i> to each <i>pid</i> or <i>pgid</i>.</dd> 
<dt><b>-l</b> [<i>signal</i>]</dt> 
 
<dt><b>--list</b> [<i>signal</i>]</dt> 
<dd>Without an argument, list signal names. The optional argument causes <b>kill</b> to convert the specified <i>signal</i> from name to numeric form, or vice versa as appropriate, and report the translation.</dd> 
<dt><b>-L</b></dt> 
 
<dt><b>--table</b></dt> 
<dd>List signal names in tabular format.</dd>
</dl> <h2>NOTES</h2>
<p>The shell (command-line interpreter) often has a built-in “kill” command. You may need to run the command described here as <i>/bin/kill</i> to override the shell built-in.</p>
<p>If you use a negative operand, specify a signal by name or number first so that <b>kill</b> can distinguish it from a process group. For example, the command “<b>kill 123 -9</b>” is ambiguous; it could mean to kill process 123 with signal 9, or to kill process 123 and process group 9 with the default signal.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>kill -HUP -1</b></dt> 
<dd>Send hangup signal to all the processes you can.</dd> 
<dt><b>kill -l 11</b></dt> 
<dd>Report name corresponding to signal number 11.</dd> 
<dt><b>kill 123 543</b></dt> 
<dd>Send the default signal, SIGTERM, to processes 123 and 543.</dd> 
<dt><b>kill -SIGTERM -123</b></dt> 
<dd>Send the signal SIGTERM to process group 123.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1), <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-pkill/">pkill</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/1-skill/">skill</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
