---

title: "strace-log-merge(1)"
name: "strace-log-merge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strace-log-merge/"
description: "strace-log-merge – merge strace -ff -tt output"
---

<p>strace-log-merge – merge strace -ff -tt output</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>strace-log-merge</code></td> <td><i>STRACE_LOG</i></td> </tr>
</table><table> <tr> <td><code>strace-log-merge</code></td> <td><b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>strace-log-merge</b> merges log files produced by the <b>strace -ff -tt[t]</b> command. It prepends the Process ID (PID) to each line and sorts the combined output chronologically by timestamp.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show program usage and exit.</dd> 
<dt><i>STRACE_LOG</i></dt> 
<dd>Specifies the file name prefix for the log files produced by a <b>strace -ff -tt[t]</b> command. The utility will read all files matching the STRACE_LOG.* pattern.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>Non-zero</b></dt> 
<dd>An error occurred. This can be due to a missing argument (in which case usage information is printed) or a failure during the processing of the <i>STRACE_LOG</i>.* files.</dd>
</dl> <h2>USAGE EXAMPLE</h2>
<pre>$ strace -o sleepy -ff -tt -e trace=execve,nanosleep \
        sh -c 'sleep 0.1 &amp; sleep 0.2 &amp; sleep 0.3'
$ strace-log-merge sleepy | fold -w 72 -s
13475 21:13:52.040837 execve(&quot;/bin/sh&quot;, [&quot;sh&quot;, &quot;-c&quot;, &quot;sleep 0.1 &amp; sleep
0.2 &amp; sleep 0.&quot;...], 0x7ffde54b2450 /* 33 vars */) = 0
13478 21:13:52.044050 execve(&quot;/bin/sleep&quot;, [&quot;sleep&quot;, &quot;0.3&quot;],
0x5631be4f87a8 /* 33 vars */) = 0
13476 21:13:52.044269 execve(&quot;/bin/sleep&quot;, [&quot;sleep&quot;, &quot;0.1&quot;],
0x5631be4f87a8 /* 33 vars */) = 0
13477 21:13:52.044389 execve(&quot;/bin/sleep&quot;, [&quot;sleep&quot;, &quot;0.2&quot;],
0x5631be4f87a8 /* 33 vars */) = 0
13478 21:13:52.046207 nanosleep({tv_sec=0, tv_nsec=300000000}, NULL) = 0
13476 21:13:52.046303 nanosleep({tv_sec=0, tv_nsec=100000000}, NULL) = 0
13477 21:13:52.046318 nanosleep({tv_sec=0, tv_nsec=200000000}, NULL) = 0
13476 21:13:52.146852 +++ exited with 0 +++
13475 21:13:52.146942 --- SIGCHLD {si_signo=SIGCHLD,
si_code=CLD_EXITED, si_pid=13476, si_uid=1000, si_status=0, si_utime=0,
si_stime=0} ---
13477 21:13:52.247782 +++ exited with 0 +++
13475 21:13:52.247885 --- SIGCHLD {si_signo=SIGCHLD,
si_code=CLD_EXITED, si_pid=13477, si_uid=1000, si_status=0, si_utime=0,
si_stime=0} ---
13478 21:13:52.347680 +++ exited with 0 +++
13475 21:13:52.347786 --- SIGCHLD {si_signo=SIGCHLD,
si_code=CLD_EXITED, si_pid=13478, si_uid=1000, si_status=0, si_utime=0,
si_stime=0} ---
13475 21:13:52.348069 +++ exited with 0 +++
</pre>
 <h2>NOTES</h2>
<p><i>strace-log-merge</i> may fail to correctly sort logs that were generated with <b>-tt</b> and span across midnight. This is because the standard <b>-tt</b> timestamp lacks date information, which is required for proper sorting. Using the <b>-ttt</b> option with <b>strace</b> solves this problem, as its timestamp format includes the date.</p> <h2>BUGS</h2>
<p><i>strace-log-merge</i> does not validate the format of the input files. It assumes that all files matching the <i>STRACE_LOG</i>.* glob pattern are correctly formatted log files from a single <b>strace</b> session.</p> <h2>HISTORY</h2>
<p>The initial version of <i>strace-log-merge</i> was written by Denys Vlasenko in 2012.</p> <h2>REPORTING BUGS</h2>
<p>Problems with <b>strace-log-merge</b> should be reported to the <b>strace</b> mailing list at &lt;strace-devel@lists.strace.io&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-strace/">strace</a></b>(1)</p>
