---

title: "pgrep(1)"
name: "pgrep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgrep/"
description: "pgrep, pkill, pidwait – look up, signal, or wait for processes based on name and other attributes"
---

<p>pgrep, pkill, pidwait – look up, signal, or wait for processes based on name and other attributes</p> <h2>SYNOPSIS</h2>
<p>pgrep [option ...] pattern</p><p>pkill [option ...] pattern</p><p>pidwait [option ...] pattern</p><h2>DESCRIPTION</h2>
<p><b>pgrep</b> looks through the currently running processes and lists the process IDs which match the selection criteria to stdout. All the criteria have to match. For example,</p>
<dl> 
 
<dd>$ pgrep -u root sshd</dd>
</dl>
<p>will only list the processes whose name include <b>sshd</b> AND owned by <b>root</b>. On the other hand,</p>
<dl> 
 
<dd>$ pgrep -u root,daemon</dd>
</dl>
<p>will list the processes owned by <b>root</b> OR <b>daemon</b>.</p>
<p><b>pkill</b> will send the specified signal (by default <b>SIGTERM</b>) to each process instead of listing them on stdout.</p>
<p><b>pidwait</b> will wait for each process instead of listing them on stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b><i>signal</i></dt> 
 
<dt><b>--signal</b> <i>signal</i></dt> 
<dd>Defines the signal to send to each matched process. Either the numeric or the symbolic signal name can be used. In <b>pgrep</b> or <b>pidwait</b> mode only the long option can be used and has no effect unless used in conjunction with <b>--require-handler</b> to filter to processes with a userspace signal handler present for a particular signal.</dd> 
<dt><b>-a</b>, <b>--list-full</b></dt> 
<dd>List the full command line as well as the process ID. (<b>pgrep</b> only.)</dd> 
<dt><b>-A</b>, <b>--ignore-ancestors</b></dt> 
<dd>Ignore all ancestors of <b>pgrep</b>, <b>pkill</b>, or <b>pidwait</b>. For example, this can be useful when elevating with <b>sudo</b> or similar tools.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Suppress normal output; instead print a count of matching processes. When count does not match anything, e.g. returns zero, the command will return non-zero value. Note that for pkill and pidwait, the count is the number of matching processes, not the processes that were successfully signaled or waited for.</dd> 
<dt><b>-d</b>, <b>--delimiter</b> <i>delimiter</i></dt> 
<dd>Sets the string used to delimit each process ID in the output (by default a newline). (<b>pgrep</b> only.)</dd> 
<dt><b>-e</b>, <b>--echo</b></dt> 
<dd>Display name and PID of the process being killed. (<b>pkill</b> only.)</dd> 
<dt><b>-f</b>, <b>--full</b></dt> 
<dd>The <i>pattern</i> is normally only matched against the process name. When <b>-f</b> is set, the full command line is used.</dd> 
<dt><b>-F</b>, <b>--pidfile</b> <i>file</i></dt> 
<dd>Read <i>PID</i>s from <i>file</i>. This option is more useful for <b>pkill</b> or <b>pidwait</b> than <b>pgrep</b>. The filename &quot;-&quot; can be used to read from <i>STDIN</i>. Conflicts with the <b>--pid</b> option.</dd> 
<dt><b>-g</b>, <b>--pgroup</b> <i>pgrp</i>,...</dt> 
<dd>Only match processes in the process group IDs listed. Process group 0 is translated into <b>pgrep</b>'s, <b>pkill</b>'s, or <b>pidwait</b>'s own process group.</dd> 
<dt><b>-G</b>, <b>--group</b> <i>gid</i>,...</dt> 
<dd>Only match processes whose real group ID is listed. Either the numerical or symbolical value may be used.</dd> 
<dt><b>-H</b>, <b>--require-handler</b></dt> 
<dd>Only match processes with a userspace signal handler present for the signal to be sent.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Match processes case-insensitively.</dd> 
<dt><b>-l</b>, <b>--list-name</b></dt> 
<dd>List the process name as well as the process ID. (<b>pgrep</b> only.)</dd> 
<dt><b>-L</b>, <b>--logpidfile</b></dt> 
<dd>Fail if pidfile (see <b>-F</b>) not locked.</dd> 
<dt><b>-m</b>, <b>--mrelease</b></dt> 
<dd>After sending the signal, invoke the <b>process_mrelease</b>() system call to immediately free the target process's memory.</dd> 
<dt><b>-n</b>, <b>--newest</b></dt> 
<dd>Select only the newest (most recently started) of the matching processes.</dd> 
<dt><b>-o</b>, <b>--oldest</b></dt> 
<dd>Select only the oldest (least recently started) of the matching processes.</dd> 
<dt><b>-O</b>, <b>--older</b> <i>secs</i></dt> 
<dd>Select processes older than secs.</dd> 
<dt><b>-p</b>, <b>--pid</b> <i>pid</i>,...</dt> 
<dd>Only match processes whose process ID is listed. Conflicts with the <b>--pidfile</b> option.</dd> 
<dt><b>-P</b>, <b>--parent</b> <i>ppid</i>,...</dt> 
<dd>Only match processes whose parent process ID is listed.</dd> 
<dt><b>-q</b>, <b>--queue </b><i>value</i><b></b></dt> 
<dd>Send the integer <i>value</i> along with the signal. This option will either use <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2) with a value applied or <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) rather than <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2). If the receiving process has installed a handler for this signal using the SA_SIGINFO flag to <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), then it can obtain this data via the si_value field of the siginfo_t structure.</dd> 
<dt><b>-Q</b>, <b>--shell-quote</b></dt> 
<dd>Output the command line in shell-quoted form. (<b>pgrep</b> only.)</dd> 
<dt><b>-r</b>, <b>--runstates</b> <i>D,R,S,Z,</i>...</dt> 
<dd>Match only processes which match the process state.</dd> 
<dt><b>-s</b>, <b>--session</b> <i>sid</i>,...</dt> 
<dd>Only match processes whose process session ID is listed. Session ID 0 is translated into <b>pgrep</b>'s, <b>pkill</b>'s, or <b>pidwait</b>'s own session ID.</dd> 
<dt><b>-t</b>, <b>--terminal</b> <i>term</i>,...</dt> 
<dd>Only match processes whose controlling terminal is listed. The terminal name should be specified without the &quot;/dev/&quot; prefix.</dd> 
<dt><b>-u</b>, <b>--euid</b> <i>euid</i>,...</dt> 
<dd>Only match processes whose effective user ID is listed. Either the numerical or symbolical value may be used.</dd> 
<dt><b>-U</b>, <b>--uid</b> <i>uid</i>,...</dt> 
<dd>Only match processes whose real user ID is listed. Either the numerical or symbolical value may be used.</dd> 
<dt><b>-v</b>, <b>--inverse</b></dt> 
<dd>Negates the matching. This option is usually used in <b>pgrep</b>'s or <b>pidwait</b>'s context. In <b>pkill</b>'s context the short option is disabled to avoid accidental usage of the option.</dd> 
<dt><b>-w</b>, <b>--lightweight</b></dt> 
<dd>Shows all thread ids instead of pids in <b>pgrep</b>'s or <b>pidwait</b>'s context. In <b>pkill</b>'s context this option is disabled.</dd> 
<dt><b>-x</b>, <b>--exact</b></dt> 
<dd>Only match processes whose names (or command lines if <b>-f</b> is specified) <b>exactly</b> match the <i>pattern</i>.</dd> 
<dt><b>--cgroup </b><i>name</i><b>,...</b></dt> 
<dd>Match on provided control group (cgroup) v2 name. See <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7)</dd> 
<dt><b>--env </b><i>name</i>[<i>=value</i>],...</dt> 
<dd>Match on process that have these environment variables. If the <i>=value</i> parameter is not defined then only the variable name is matched.</dd> 
<dt><b>--ns </b><i>pid</i><b></b></dt> 
<dd>Match processes that belong to the same namespaces. Required to run as root to match processes from other users. See <b>--nslist</b> for how to limit which namespaces to match.</dd> 
<dt><b>--nslist </b><i>name</i><b>,...</b></dt> 
<dd>Match only the provided namespaces. Available namespaces: ipc, mnt, net, pid, user, uts.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not write anything to standard output (<b>pgrep</b> only).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>OPERANDS</h2>
<dl> 
<dt><i>pattern</i></dt> 
<dd>Specifies an Extended Regular Expression for matching against the process names or command lines.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example 1: Find the process ID of the <b>named</b> daemon:</p>
<dl> 
 
<dd>$ pgrep -u root named</dd>
</dl>
<p>Example 2: Make <b>syslog</b> reread its configuration file:</p>
<dl> 
 
<dd>$ pkill -HUP syslogd</dd>
</dl>
<p>Example 3: Give detailed information on all <b>bash</b> processes:</p>
<dl> 
 
<dd>$ ps -fp $(pgrep -d, -x bash)</dd>
</dl>
<p>Example 4: Make all <b>chrome</b> processes run nicer:</p>
<dl> 
 
<dd>$ renice +4 $(pgrep chrome)</dd>
</dl>
<p>Example 5: Wait for a process with a known PID to finish:</p>
<dl> 
 
<dd>$ echo ${PID} | pidwait -F -</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>One or more processes matched the criteria. For <b>pkill</b> and <b>pidwait</b>, one or more processes must also have been successfully signalled or waited for.</dd> 
<dt><b>1</b></dt> 
<dd>No processes matched or none of them could be signalled.</dd> 
<dt><b>2</b></dt> 
<dd>Syntax error in the command line.</dd> 
<dt><b>3</b></dt> 
<dd>Fatal error: out of memory etc.</dd>
</dl> <h2>NOTES</h2>
<p>The process name used for matching is limited to the 15 characters present in the output of /proc/<i>pid</i>/stat. Use the <b>-f</b> option to match against the complete command line, /proc/<i>pid</i>/cmdline. Threads may not have the same process name as the parent process but will have the same command line.</p>
<p>The running <b>pgrep</b>, <b>pkill</b>, or <b>pidwait</b> process will never report itself as a match.</p>
<p>The <b>-O --older</b> option will silently fail if <i>/proc</i> is mounted with the <i>subset=pid</i> option.</p>
<p><b>pkill</b> will attempt to use <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2) instead of <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) or <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) to send a signal to the target process if it is able to get the process file descriptor.</p> <h2>BUGS</h2>
<p>The options <b>-n</b> and <b>-o</b> and <b>-v</b> can not be combined. Let me know if you need to do this.</p>
<p>If processes start in the same clock tick (usually but not always a 100th of a second), the options <b>-n</b> and <b>-o</b> will not be able to distinguish which process started in the same clock tick and may give erroneous results.</p>
<p>Defunct processes are reported.</p>
<p><b>pidwait</b> requires the <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) system call which first appeared in Linux 5.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-killall/">killall</a></b>(1), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-skill/">skill</a></b>(1), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
