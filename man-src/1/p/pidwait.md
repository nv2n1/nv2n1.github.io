---

title: "pidwait(1)"
name: "pidwait"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pidwait/"
description: "pgrep, pkill, pidwait – look up, signal, or wait for processes based on name and other attributes"
---

<p> pgrep, pkill, pidwait &#8211; look up, signal, or wait for processes based on name and other attributes </p>
<h2>SYNOPSIS</h2>
<p> <code>pgrep</code> [options] pattern<br/>
 <code>pkill</code> [options] pattern<br/>
 <code>pidwait</code> [options] pattern</p>
<h2>DESCRIPTION</h2>
<p> <code>pgrep</code> looks through the currently running processes and lists the process IDs which match the selection criteria to stdout. All the criteria have to match. For example,</p>
<dl>
<dd> $ pgrep -u root sshd</dd></dl>
<p> will only list the processes called <code>sshd</code> AND owned by <code>root</code>. On the other hand,</p>
<dl>
<dd> $ pgrep -u root,daemon</dd></dl>
<p> will list the processes owned by <code>root</code> OR <code>daemon</code>. </p>
<p> <code>pkill</code> will send the specified signal (by default <code>SIGTERM</code>) to each process instead of listing them on stdout. </p>
<p> <code>pidwait</code> will wait for each process instead of listing them on stdout.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--</code><i>signal</i></dt>
<dd> <code>--signal</code> <i>signal</i> Defines the signal to send to each matched process. Either the numeric or the symbolic signal name can be used. (<code>pkill</code> only.)</dd>
<dt><code>-c</code>, <code>--count</code></dt>
<dd> Suppress normal output; instead print a count of matching processes. When count does not match anything, e.g. returns zero, the command will return non-zero value. Note that for pkill and pidwait, the count is the number of matching processes, not the processes that were successfully signaled or waited for.</dd>
<dt><code>-d</code>, <code>--delimiter</code> <i>delimiter</i></dt>
<dd> Sets the string used to delimit each process ID in the output (by default a newline). (<code>pgrep</code> only.)</dd>
<dt><code>-e</code>, <code>--echo</code></dt>
<dd> Display name and PID of the process being killed. (<code>pkill</code> only.)</dd>
<dt><code>-f</code>, <code>--full</code></dt>
<dd> The <i>pattern</i> is normally only matched against the process name. When <code>-f</code> is set, the full command line is used.</dd>
<dt><code>-g</code>, <code>--pgroup</code> <i>pgrp</i>,&#8230;</dt>
<dd> Only match processes in the process group IDs listed. Process group 0 is translated into <code>pgrep</code>&#8216;s, <code>pkill</code>&#8216;s, or <code>pidwait</code>&#8216;s own process group.</dd>
<dt><code>-G</code>, <code>--group</code> <i>gid</i>,&#8230;</dt>
<dd> Only match processes whose real group ID is listed. Either the numerical or symbolical value may be used.</dd>
<dt><code>-i</code>, <code>--ignore-case</code></dt>
<dd> Match processes case-insensitively.</dd>
<dt><code>-l</code>, <code>--list-name</code></dt>
<dd> List the process name as well as the process ID. (<code>pgrep</code> only.)</dd>
<dt><code>-a</code>, <code>--list-full</code></dt>
<dd> List the full command line as well as the process ID. (<code>pgrep</code> only.)</dd>
<dt><code>-n</code>, <code>--newest</code></dt>
<dd> Select only the newest (most recently started) of the matching processes.</dd>
<dt><code>-o</code>, <code>--oldest</code></dt>
<dd> Select only the oldest (least recently started) of the matching processes.</dd>
<dt><code>-O</code>, <code>--older</code> <i>secs</i></dt>
<dd> Select processes older than secs.</dd>
<dt><code>-P</code>, <code>--parent</code> <i>ppid</i>,&#8230;</dt>
<dd> Only match processes whose parent process ID is listed.</dd>
<dt><code>-s</code>, <code>--session</code> <i>sid</i>,&#8230;</dt>
<dd> Only match processes whose process session ID is listed. Session ID 0 is translated into <code>pgrep</code>&#8216;s, <code>pkill</code>&#8216;s, or <code>pidwait</code>&#8216;s own session ID.</dd>
<dt><code>-t</code>, <code>--terminal</code> <i>term</i>,&#8230;</dt>
<dd> Only match processes whose controlling terminal is listed. The terminal name should be specified without the &quot;/dev/&quot; prefix.</dd>
<dt><code>-u</code>, <code>--euid</code> <i>euid</i>,&#8230;</dt>
<dd> Only match processes whose effective user ID is listed. Either the numerical or symbolical value may be used.</dd>
<dt><code>-U</code>, <code>--uid</code> <i>uid</i>,&#8230;</dt>
<dd> Only match processes whose real user ID is listed. Either the numerical or symbolical value may be used.</dd>
<dt><code>-v</code>, <code>--inverse</code></dt>
<dd> Negates the matching. This option is usually used in <code>pgrep</code>&#8216;s or <code>pidwait</code>&#8216;s context. In <code>pkill</code>&#8216;s context the short option is disabled to avoid accidental usage of the option.</dd>
<dt><code>-w</code>, <code>--lightweight</code></dt>
<dd> Shows all thread ids instead of pids in <code>pgrep</code>&#8216;s or <code>pidwait</code>&#8216;s context. In <code>pkill</code>&#8216;s context this option is disabled.</dd>
<dt><code>-x</code>, <code>--exact</code></dt>
<dd> Only match processes whose names (or command lines if <code>-f</code> is specified) <code>exactly</code> match the <i>pattern</i>.</dd>
<dt><code>-F</code>, <code>--pidfile</code> <i>file</i></dt>
<dd> Read <i>PID</i>s from <i>file</i>. This option is more useful for <code>pkill</code>or<code>pidwait</code> than <code>pgrep</code>.</dd>
<dt><code>-L</code>, <code>--logpidfile</code></dt>
<dd> Fail if pidfile (see <code>-F</code>) not locked.</dd>
<dt><code>-r</code>, <code>--runstates</code> <i>D,R,S,Z,</i>&#8230;</dt>
<dd> Match only processes which match the process state.</dd>
<dt><code>--ns </code><i>pid</i></dt>
<dd> Match processes that belong to the same namespaces. Required to run as root to match processes from other users. See <code>--nslist</code> for how to limit which namespaces to match.</dd>
<dt><code>--nslist </code><i>name</i>,&#8230;</dt>
<dd> Match only the provided namespaces. Available namespaces: ipc, mnt, net, pid, user,uts.</dd>
<dt><code>-q</code>, <code>--queue </code><i>value</i></dt>
<dd> Use <code><a href="/docs/linux/man/3-sigqueue/">sigqueue</a>(3)</code> rather than <code><a href="/docs/linux/man/2-kill/">kill</a>(2)</code> and the value argument is used to specify an integer to be sent with the signal. If the receiving process has installed a handler for this signal using the SA_SIGINFO flag to <code><a href="/docs/linux/man/2-sigaction/">sigaction</a>(2)</code> , then it can obtain this data via the si_value field of the siginfo_t structure.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Display version information and exit.</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Display help and exit.</dd></dl>
<h2>OPERANDS</h2>
<dl>
<dt><i>pattern</i></dt>
<dd> Specifies an Extended Regular Expression for matching against the process names or command lines.</dd></dl>
<h2>EXAMPLES</h2>
<p> Example 1: Find the process ID of the <code>named</code> daemon:</p>
<dl>
<dd> $ pgrep -u root named</dd></dl>
<p> Example 2: Make <code>syslog</code> reread its configuration file:</p>
<dl>
<dd> $ pkill -HUP syslogd</dd></dl>
<p> Example 3: Give detailed information on all <code>xterm</code> processes:</p>
<dl>
<dd> $ ps -fp $(pgrep -d, -x xterm)</dd></dl>
<p> Example 4: Make all <code>chrome</code> processes run nicer:</p>
<dl>
<dd> $ renice +4 $(pgrep chrome)</dd></dl>
<h2>EXIT STATUS</h2>
<dl>
<dt>0</dt>
<dd> One or more processes matched the criteria. For pkill and pidwait, one or more processes must also have been successfully signalled or waited for.</dd>
<dt>1</dt>
<dd> No processes matched or none of them could be signalled.</dd>
<dt>2</dt>
<dd> Syntax error in the command line.</dd>
<dt>3</dt>
<dd> Fatal error: out of memory etc.</dd></dl>
<h2>NOTES</h2>
<p> The process name used for matching is limited to the 15 characters present in the output of /proc/<i>pid</i>/stat. Use the <code>-f</code> option to match against the complete command line, /proc/<i>pid</i>/cmdline. </p>
<p> The running <code>pgrep</code>, <code>pkill</code>, or <code>pidwait</code> process will never report itself as a match.</p>
<h2>BUGS</h2>
<p> The options <code>-n</code> and <code>-o</code> and <code>-v</code> can not be combined. Let me know if you need to do this. </p>
<p> Defunct processes are reported. </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-ps/">ps</a></code>(1), <code><a href="/docs/linux/man/7-regex/">regex</a></code>(7), <code><a href="/docs/linux/man/7-signal/">signal</a></code>(7), <code><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></code>(3), <code><a href="/docs/linux/man/1-killall/">killall</a></code>(1), <code><a href="/docs/linux/man/1-skill/">skill</a></code>(1), <code><a href="/docs/linux/man/1-kill/">kill</a></code>(1), <code><a href="/docs/linux/man/2-kill/">kill</a></code>(2)</p>
<h2>AUTHOR</h2>
<p> Kjetil Torgrim Homme</p>
<h2>REPORTING BUGS</h2>
<p> Please send bug reports to </p>
