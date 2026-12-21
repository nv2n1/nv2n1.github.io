---

title: "skill(1)"
name: "skill"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skill/"
description: "skill, snice – send a signal or report process status"
---

<p>skill, snice – send a signal or report process status</p> <h2>SYNOPSIS</h2>
<p>skill [signal-option] [other-option ...] expression</p><p>snice [new-priority] [option ...] expression</p><h2>DESCRIPTION</h2>
<p>These tools are obsolete and unportable. The command syntax is poorly defined. Consider using the <b>killall</b>, <b>pkill</b>, and <b>pgrep</b> commands instead.</p>
<p>The default signal for <b>skill</b> is TERM. Use <b>-l</b> or <b>-L</b> to list available signals. Particularly useful signals include HUP, INT, KILL, STOP, CONT, and 0. Alternate signals may be specified in three ways: <b>-9</b> <b>-SIGKILL</b> <b>-KILL</b>.</p>
<p>The default priority for <b>snice</b> is +4. Priority numbers range from +20 (slowest) to -20 (fastest). Negative priority numbers are restricted to administrative users.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>,<b> --fast</b></dt> 
<dd>Fast mode. This option has not been implemented.</dd> 
<dt><b>-i</b>,<b> --interactive</b></dt> 
<dd>Interactive use. You will be asked to approve each action.</dd> 
<dt><b>-l</b>,<b> --list</b></dt> 
<dd>List all signal names.</dd> 
<dt><b>-L</b>,<b> --table</b></dt> 
<dd>List all signal names in a nice table.</dd> 
<dt><b>-n</b>,<b> --no-action</b></dt> 
<dd>No action; perform a simulation of events that would occur but do not actually change the system.</dd> 
<dt><b>-v</b>,<b> --verbose</b></dt> 
<dd>Verbose; explain what is being done.</dd> 
<dt><b>-w</b>,<b> --warnings</b></dt> 
<dd>Enable warnings. This option has not been implemented.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-V</b>,<b> --version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>PROCESS SELECTION OPTIONS</h2>
<p>Selection criteria can be: terminal, user, pid, command. The options below may be used to ensure correct interpretation.</p>
<dl> 
<dt><b>-t</b><i> tty, </i><b>--tty</b><i> tty</i></dt> 
<dd>The next expression is a terminal (tty or pty).</dd> 
<dt><b>-u</b><i> user, </i><b>--user</b><i> user</i></dt> 
<dd>The next expression is a username.</dd> 
<dt><b>-p</b><i> pid, </i><b>--pid</b><i> pid</i></dt> 
<dd>The next expression is a process ID number.</dd> 
<dt><b>-c</b><i> command, </i><b>--command</b><i> command</i></dt> 
<dd>The next expression is a command name.</dd> 
<dt><b>--ns</b><i> pid</i></dt> 
<dd>Match the processes that belong to the same namespace as pid.</dd> 
<dt><b>--nslist</b><i><b> ns</b></i><b>,</b><i><b>...</b></i></dt> 
<dd>list which namespaces will be considered for the <b>--ns</b> option. Available namespaces: ipc, mnt, net, pid, user, uts.</dd>
</dl> <h2>SIGNALS</h2>
<p>The behavior of signals is explained in <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) manual page.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>snice -c seti -c crack +7</b></dt> 
<dd>Slow down <b>seti</b> and <b>crack</b> commands.</dd> 
<dt><b>skill -KILL -t /dev/pts/*</b></dt> 
<dd>Kill users on PTY devices.</dd> 
<dt><b>skill -STOP -u viro -u lm -u davem</b></dt> 
<dd>Stop three users.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1), <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-pkill/">pkill</a></b>(1), <b><a href="/docs/linux/man/1-renice/">renice</a></b>(1), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p> <h2>STANDARDS</h2>
<p>No standards apply.</p> <h2>AUTHOR</h2>
<p><a href="mailto:albert@users.sf.net">Albert Cahalan</a> wrote skill and snice in 1999 as a replacement for a non-free version.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
