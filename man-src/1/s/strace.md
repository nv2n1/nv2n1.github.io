---

title: "strace(1)"
name: "strace"
section: "1"
letter: "s"
url: "/docs/linux/man/1-strace/"
description: "strace – trace system calls and signals"
---

<p>strace – trace system calls and signals</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>strace</code></td> <td>[<b>-ACdffhiqqrtttTvVwxxyyYzZ</b>] [<b>-a</b> <i>column</i>] [<b>-b</b> <i>execve</i>] [<b>-e</b><i> expr</i>]... [<b>-I</b> <i>n</i>] [<b>-o</b> <i>file</i>] [<b>-O</b> <i>overhead</i>] [<b>-p</b><i> pid</i>]... [<b>-P</b><i> path</i>]... [<b>-s</b> <i>strsize</i>] [<b>-S</b> <i>sortby</i>] [<b>-U</b> <i>columns</i>] [<b>-X</b> <i>format</i>] [<b>--seccomp-bpf</b>] [<b>--syscall-limit=<i>limit</i></b>] [<b>--tips[=<i>format</i>]</b>] <b></b>{ <b>-p</b><i> pid</i> <b></b>| [<b>-DDD</b>] [<b>-E</b><i> var[=<i>val</i>]</i>]... [<b>-u</b> <i>username</i>] <i>command</i> [<i>args</i>] <b></b>}</td> </tr>
</table><table> <tr> <td><code>strace</code></td> <td><b>-c</b> [<b>-dfwzZ</b>] [<b>-b</b> <i>execve</i>] [<b>-e</b><i> expr</i>]... [<b>-I</b> <i>n</i>] [<b>-O</b> <i>overhead</i>] [<b>-p</b><i> pid</i>]... [<b>-P</b><i> path</i>]... [<b>-S</b> <i>sortby</i>] [<b>-U</b> <i>columns</i>] [<b>--seccomp-bpf</b>] [<b>--syscall-limit=<i>limit</i></b>] [<b>--tips[=<i>format</i>]</b>] <b></b>{ <b>-p</b><i> pid</i> <b></b>| [<b>-DDD</b>] [<b>-E</b><i> var[=<i>val</i>]</i>]... [<b>-u</b> <i>username</i>] <i>command</i> [<i>args</i>] <b></b>}</td> </tr>
</table><table> <tr> <td><code>strace</code></td> <td><b>--tips[=<i>format</i>]</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>In its simplest use case, <b>strace</b> runs the specified <i>command</i> until it exits. It intercepts and records the system calls made by a process and the signals a process receives. The name of each system call, its arguments, and its return value are printed to standard error or to the file specified with the <b>-o</b> option.</p>
<p><b>strace</b> is a useful diagnostic, instructional, and debugging tool. System administrators, diagnosticians, and troubleshooters will find it invaluable for solving problems with programs for which source code is not readily available, as recompilation is not required for tracing. Students, hackers, and the overly-curious will discover that a great deal can be learned about a system and its system calls by tracing even ordinary programs. Programmers will find that since system calls and signals occur at the user/kernel interface, a close examination of this boundary is very useful for bug isolation, sanity checking, and attempting to capture race conditions.</p>
<p>Each line in the trace contains the system call name, followed by its arguments in parentheses and its return value. An example from tracing the command &quot;cat /dev/null&quot; is:</p>

<pre>open(&quot;/dev/null&quot;, O_RDONLY) = 3
</pre><p>Errors, typically indicated by a return value of -1, have the <i>errno</i> symbol and error string appended.</p>

<pre>open(&quot;/foo/bar&quot;, O_RDONLY) = -1 ENOENT (No such file or directory)
</pre><p>Signals are printed as a signal symbol and a decoded <i>siginfo</i> structure. An excerpt from tracing and interrupting the command &quot;sleep 666&quot; is:</p>

<pre>sigsuspend([] &lt;unfinished ...&gt;
--- SIGINT {si_signo=SIGINT, si_code=SI_USER, si_pid=...} ---
+++ killed by SIGINT +++
</pre><p>If a system call is being executed while another is called from a different thread or process, <b>strace</b> will attempt to preserve the order of these events and mark the ongoing call as <i>unfinished</i>. When the call returns, it will be marked as <i>resumed</i>.</p>

<pre>[pid 28772] select(4, [3], NULL, NULL, NULL &lt;unfinished ...&gt;
[pid 28779] clock_gettime(CLOCK_REALTIME, {tv_sec=1130322148, tv_nsec=3977000}) = 0
[pid 28772] &lt;... select resumed&gt; )      = 1 (in [3])
</pre><p>The interruption of a (restartable) system call by a signal delivery is handled differently, as the kernel terminates the system call and arranges for its immediate re-execution after the signal handler completes.</p>

<pre>read(0, 0x7ffff72cf5cf, 1)              = ? ERESTARTSYS (To be restarted)
--- SIGALRM {si_signo=SIGALRM, si_code=SI_KERNEL} ---
rt_sigreturn({mask=[]})                 = 0
read(0, &quot;&quot;, 1)                          = 0
</pre><p>Arguments are printed in symbolic form with passion. This example shows the shell performing &quot;&gt;&gt;xyzzy&quot; output redirection:</p>

<pre>open(&quot;xyzzy&quot;, O_WRONLY|O_APPEND|O_CREAT, 0666) = 3
</pre><p>Here, the second and third arguments of <b><a href="/docs/linux/man/2-open/">open</a></b>(2) are decoded by breaking down the flag argument into its three bitwise-OR constituents and printing the mode value in octal, following tradition. Where traditional or native usage differs from ANSI or POSIX, the latter forms are preferred. In some cases, <b>strace</b> output has proven to be more readable than the source code itself.</p>
<p>Structure pointers are dereferenced, and their members are displayed as appropriate. In most cases, arguments are formatted in the most C-like fashion possible. For example, the essence of the command &quot;ls -l /dev/null&quot; is captured as:</p>

<pre>lstat(&quot;/dev/null&quot;, {st_mode=S_IFCHR|0666, st_rdev=makedev(0x1, 0x3), ...}) = 0
</pre><p>Notice how the <i>struct stat</i> argument is dereferenced and how each member is displayed symbolically. In particular, observe how the <i>st_mode</i> member is carefully decoded into a bitwise-OR of symbolic and numeric values. Also, note that in this example, the first argument to <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) is an input to the system call, and the second argument is an output. Since output arguments are not modified if the system call fails, arguments may not always be dereferenced. For example, retrying the &quot;ls -l&quot; example with a non-existent file produces the following line:</p>

<pre>lstat(&quot;/foo/bar&quot;, 0xb004) = -1 ENOENT (No such file or directory)
</pre><p>In this case, the porch light is on but nobody is home. The pointer's value is displayed because the structure it points to was not populated due to the error.</p>
<p>System calls unknown to <b>strace</b> are printed in a raw format, with the hexadecimal system call number prefixed with &quot;syscall_&quot;:</p>

<pre>syscall_0xbad(0x1, 0x2, 0x3, 0x4, 0x5, 0x6) = -1 ENOSYS (Function not implemented)
</pre>
<p>Character pointers are dereferenced and printed as C strings. Non-printing characters in strings are normally represented by standard C escape codes. Only the first <i>strsize</i> (32 by default) bytes of strings are printed; longer strings have an ellipsis appended following the closing quote. Here is a line from &quot;ls -l&quot; where the <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3) library routine is reading the password file:</p>

<pre>read(3, &quot;root::0:0:System Administrator:/&quot;..., 1024) = 422
</pre><p>While structures are annotated using curly braces, pointers to basic types and arrays are printed using square brackets with commas separating the elements. Here is an example from the command <b><a href="/docs/linux/man/1-id/">id</a></b>(1) on a system with supplementary group IDs:</p>

<pre>getgroups(32, [100, 0]) = 2
</pre><p>On the other hand, bit-sets are also shown using square brackets, but set elements are separated only by a space. Here is the shell, preparing to execute an external command:</p>

<pre>sigprocmask(SIG_BLOCK, [CHLD TTOU], []) = 0
</pre><p>Here, the second argument is a bit-set of two signals, <b>SIGCHLD</b> and <b>SIGTTOU</b>. In some cases, the bit-set is so full that it is more valuable to print the unset elements. In that case, the bit-set is prefixed by a tilde, like this:</p>

<pre>sigprocmask(SIG_UNBLOCK, ~[], NULL) = 0
</pre><p>Here, the second argument represents the full set of all signals.</p> <h2>OPTIONS</h2> <h3>General</h3>
<dl> 
<dt><b>-e </b><i>expr</i></dt> 
<dd>Modifies which events to trace or how to trace them by specifying a qualifying expression. The format of the expression is:</dd>
<dd>[<i>qualifier</i><b>=</b>][<b>!</b>]<i>value</i>[<b>,</b><i>value</i>]...</dd><dd>where <i>qualifier</i> is one of <b>trace</b> (or <b>t</b>), <b>trace-fds</b> (or <b>trace-fd</b> or <b>fd</b> or <b>fds</b>), <b>abbrev</b> (or <b>a</b>), <b>verbose</b> (or <b>v</b>), <b>raw</b> (or <b>x</b>), <b>signal</b> (or <b>signals</b> or <b>s</b>), <b>read</b> (or <b>reads</b> or <b>r</b>), <b>write</b> (or <b>writes</b> or <b>w</b>), <b>fault</b>, <b>inject</b>, <b>status</b>, <b>quiet</b> (or <b>silent</b> or <b>silence</b> or <b>q</b>), <b>decode-fds</b> (or <b>decode-fd</b>), <b>decode-pids</b> (or <b>decode-pid</b>), or <b>kvm</b>, and <i>value</i> is a qualifier-dependent symbol or number. The default qualifier is <b>trace</b>. Using an exclamation mark negates the set of values. For example, <b>-e</b> <b>open</b> is equivalent to <b>-e</b> <b>trace</b>=<b>open</b>, which in turn means trace only the <b>open</b> system call. By contrast, <b>-e</b> <b>trace</b>=!<b>open</b> means to trace every system call except <b>open</b>. In addition, the special values <b>all</b> and <b>none</b> may be used to trace every event or no events, respectively.</dd> 
 
<dd>Note that some shells use the exclamation mark for history expansion even inside quoted arguments. In that case, the exclamation mark must be escaped with a backslash.</dd></dl> <h3>Startup</h3>
<dl> 
<dt><b>-E </b><i>var</i>=<i>val</i></dt> 
 
<dt><b>--env</b>=<b><i>var</i></b>=<b><i>val</i></b></dt> 
<dd>Runs the command with the environment variable <i>var</i>=<i>val</i> set for execution.</dd> 
<dt><b>-E </b><i>var</i></dt> 
 
<dt><b>--env</b>=<b><i>var</i></b></dt> 
<dd>Removes <i>var</i> from the inherited environment variables before executing the command.</dd> 
<dt><b>-p </b><i>pid</i></dt> 
 
<dt><b>--attach</b>=<b><i>pid</i></b></dt> 
<dd>Attaches to the process with the process <small>ID</small> <i>pid</i> and begin tracing. The trace may be terminated at any time by a keyboard interrupt signal (<b>CTRL-C</b>). <b>strace</b> will respond by detaching itself from the traced processes, leaving them to continue running.</dd>
<dd>Multiple <b>-p</b> options can be used to attach to several processes in addition to the command, which is optional if at least one <b>-p</b> option is given.</dd> 
 
<dd>A single <b>-p</b> option can accept multiple process IDs separated by a comma (“,”), space (“ ”), tab, or newline. Consequently, syntaxes like <b>-p</b> &quot;$(pidof PROG)&quot; and <b>-p</b> &quot;$(pgrep PROG)&quot; are supported.</dd></dl>
<dl> 
<dt><b>-u </b><i>username</i></dt> 
 
<dt><b>--user</b>=<b><i>username</i></b></dt> 
<dd>Runs command with the user ID, group ID, and supplementary groups of <i>username</i>. This option is only useful when running as root, as it enables the correct execution of setuid and/or setgid binaries. Unless this option is used, setuid and setgid programs are executed without their effective privileges.</dd> 
<dt><b>-u </b><i>UID:GID</i></dt> 
 
<dt><b>--user</b>=<b><i>UID:GID</i></b></dt> 
<dd>Alternative syntax where the program is started with exactly the given user and group IDs, and an empty list of supplementary groups. In this case, user and group name lookups are not performed.</dd> 
<dt><b>--argv0</b>=<b><i>name</i></b></dt> 
<dd>Sets the executed command's argv[0] to <i>name</i>. This is useful for tracing multi-call executables that interpret argv[0], such as busybox or kmod.</dd>
</dl> <h3>Tracing</h3>
<dl> 
<dt><b>-b </b><i>syscall</i></dt> 
 
<dt><b>--detach-on</b>=<b><i>syscall</i></b></dt> 
<dd>Detaches from the traced process if the specified system call is reached. Currently, only <b>execve</b> keyword is supported, which includes <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) and <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2) system calls. This option is useful for tracing a multi-threaded process with <b>-f</b> without also tracing its (potentially very complex) child processes.</dd> 
<dt><b>-D</b></dt> 
 
<dt><b>--daemonize</b></dt> 
 
<dt><b>--daemonize</b>=<b>grandchild</b></dt> 
<dd>Runs the tracer process as a grandchild of the tracee, not as its parent. This reduces the visible effect of <b>strace</b> by keeping the tracee a direct child of the calling process.</dd> 
<dt><b>-DD</b></dt> 
 
<dt><b>--daemonize</b>=<b>pgroup</b></dt> 
 
<dt><b>--daemonize</b>=<b>pgrp</b></dt> 
<dd>Runs tracer process as tracee's grandchild in a separate process group. In addition to reducing the visible effect of <b>strace</b>, this also prevents <b>strace</b> from being terminated by a <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) signal sent to the entire process group.</dd> 
<dt><b>-DDD</b></dt> 
 
<dt><b>--daemonize</b>=<b>session</b></dt> 
<dd>Runs the tracer process as the tracee's grandchild in a separate session (known as &quot;true daemonisation&quot;). In addition to reduction of the visible effect of <b>strace</b>, this also prevents <b>strace</b> from being terminated upon session termination.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--follow-forks</b></dt> 
<dd>Traces child processes as they are created by currently traced processes as a result of the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) system calls. Note that if process <i>PID</i> is multi-threaded, using <b>-f</b> <b>-p</b> <i>PID</i> attaches to all of its threads, not just the one with <i>thread_id</i> = <i>PID</i>.</dd> 
<dt><b>--output-separately</b></dt> 
<dd>If the <b>--output</b>=<b><i>filename</i></b> option is in effect, the trace for each process is written to a separate <i>filename</i>.<i>pid</i> file, where <i>pid</i> is the process ID.</dd> 
<dt><b>-ff</b></dt> 
 
<dt><b>--follow-forks --output-separately</b></dt> 
<dd>Combines the effects of <b>--follow-forks</b> and <b>--output-separately</b> options. This is incompatible with <b>-c</b>, since no per-process counts are kept.</dd>
<dd>Use <b><a href="/docs/linux/man/1-strace-log-merge/">strace-log-merge</a></b>(1) to get a combined view of the log files.</dd></dl>
<dl> 
<dt><b>-I </b><i>interruptible</i></dt> 
 
<dt><b>--interruptible</b>=<b><i>interruptible</i></b></dt> 
<dd>Controls when <b>strace</b> can be interrupted by signals (such as pressing <b>CTRL-C</b>).</dd>
</dl> <dl> 
<dt><b>1</b>, <b>anywhere</b></dt> 
<dd>no signals are blocked;</dd> 
<dt><b>2</b>, <b>waiting</b></dt> 
<dd>fatal signals are blocked while decoding system call (default);</dd> 
<dt><b>3</b>, <b>never</b></dt> 
<dd>fatal signals are always blocked (default if <b>-o</b> <b><i>FILE</i></b> <b><i>PROG</i></b>);</dd> 
<dt><b>4</b>, <b>never_tstp</b></dt> 
<dd>fatal signals and <b>SIGTSTP</b> (<b>CTRL-Z</b>) are always blocked (useful to make <b>strace -o </b><i>FILE PROG</i> not stop on <b>CTRL-Z</b>, default if <b>-D</b>).</dd>
</dl> <dl> 
<dt><b>--syscall-limit</b>=<b><i>limit</i></b></dt> 
<dd>Detaches all tracees after <i>limit</i> system calls have been captured. System calls filtered out via <b>--trace</b>, <b>--trace-path</b> or <b>--status</b> options are not considered when keeping track of the number of system calls that are captured.</dd> 
<dt><b>--kill-on-exit</b></dt> 
<dd>Applies the <b>PTRACE_O_EXITKILL</b> ptrace option to all tracees, which sends a SIGKILL signal to a tracee if the tracer exits. This prevents tracees from being left running after the tracer exits, as they will not be detached on cleanup. <b>--kill-on-exit</b> is not compatible with <b>-p</b>/<b>--attach</b> options.</dd>
</dl> <h3>Filtering</h3>
<dl> 
<dt><b>-e trace</b>=<i>syscall_set</i></dt> 
 
<dt><b>-e t</b>=<i>syscall_set</i></dt> 
 
<dt><b>--trace</b>=<i>syscall_set</i></dt> 
<dd>Traces only the specified set of system calls. <i>syscall_set</i> is defined as [<b>!</b>]<i>value</i>[<b>,</b><i>value</i>], and <i>value</i> can be one of the following:</dd>
</dl> <dl> 
<dt><i>syscall</i></dt> 
<dd>Traces specific system call, specified by its name (see <b><a href="/docs/linux/man/2-syscalls/">syscalls</a></b>(2) for a reference, but also see <b>NOTES</b>).</dd> 
<dt><b>?</b><i>value</i></dt> 
<dd>A question mark preceding the qualification suppresses errors if no matching system calls are found.</dd> 
<dt><i>value</i><b>@64</b></dt> 
<dd>Limits the system call specification described by <i>value</i> to the 64-bit personality.</dd> 
<dt><i>value</i><b>@32</b></dt> 
<dd>Limits the system call specification described by <i>value</i> to the 32-bit personality.</dd> 
<dt><i>value</i><b>@x32</b></dt> 
<dd>Limits the system call specification described by <i>value</i> to the x32 personality.</dd> 
<dt><b>all</b></dt> 
<dd>Traces all system calls.</dd> 
<dt><b>/</b><i>regex</i></dt> 
<dd>Traces only those system calls that match the <i>regex</i>. You can use <b>POSIX</b> Extended Regular Expression syntax (see <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)).</dd> 
<dt><b>%file</b></dt> 
 
<dt><b>file</b></dt> 
<dd>Traces all system calls that take a file name as an argument. You can think of this as an abbreviation for <b>--trace</b>=<b>open</b>,<b>stat</b>,<b>chmod</b>,<b>unlink</b>,... which is useful to seeing what files the process is referencing. Furthermore, using the abbreviation will ensure that you don't accidentally forget to include a call like <b><a href="/docs/linux/man/2-newfstatat/">newfstatat</a></b>(2) in the list. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>file</b>&quot;) is deprecated.</dd> 
<dt><b>%process</b></dt> 
 
<dt><b>process</b></dt> 
<dd>Traces system calls associated with process lifecycle (creation, exec, termination). The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>process</b>&quot;) is deprecated.</dd> 
<dt><b>%net</b></dt> 
 
<dt><b>%network</b></dt> 
 
<dt><b>network</b></dt> 
<dd>Traces all the network related system calls. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>network</b>&quot;) is deprecated.</dd> 
<dt><b>%signal</b></dt> 
 
<dt><b>signal</b></dt> 
<dd>Traces all signal related system calls. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>signal</b>&quot;) is deprecated.</dd> 
<dt><b>%ipc</b></dt> 
 
<dt><b>ipc</b></dt> 
<dd>Traces all IPC related system calls. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>ipc</b>&quot;) is deprecated.</dd> 
<dt><b>%desc</b></dt> 
 
<dt><b>desc</b></dt> 
<dd>Traces all file descriptor related system calls. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>desc</b>&quot;) is deprecated.</dd> 
<dt><b>%memory</b></dt> 
 
<dt><b>memory</b></dt> 
<dd>Traces all memory mapping related system calls. The syntax without a preceding percent sign (&quot;<b>--trace</b>=<b>memory</b>&quot;) is deprecated.</dd> 
<dt><b>%creds</b></dt> 
<dd>Traces system calls that read or modify user and group identifiers or capability sets.</dd> 
<dt><b>%stat</b></dt> 
<dd>Traces stat system call variants.</dd> 
<dt><b>%lstat</b></dt> 
<dd>Traces lstat system call variants.</dd> 
<dt><b>%fstat</b></dt> 
<dd>Traces fstat, fstatat, and statx system call variants.</dd> 
<dt><b>%%stat</b></dt> 
<dd>Traces system calls used for requesting file status (stat, lstat, fstat, fstatat, statx, and their variants).</dd> 
<dt><b>%statfs</b></dt> 
<dd>Traces statfs, statfs64, statvfs, osf_statfs, and osf_statfs64 system calls. The same effect can be achieved with <b>--trace</b>=<b>/^(.*_)?statv?fs</b> regular expression.</dd> 
<dt><b>%fstatfs</b></dt> 
<dd>Traces fstatfs, fstatfs64, fstatvfs, osf_fstatfs, and osf_fstatfs64 system calls. The same effect can be achieved with <b>--trace</b>=<b>/fstatv?fs</b> regular expression.</dd> 
<dt><b>%%statfs</b></dt> 
<dd>Traces system calls related to file system statistics (statfs-like, fstatfs-like, and ustat). The same effect can be achieved with <b>--trace</b>=<b>/statv?fs|fsstat|ustat</b> regular expression.</dd> 
<dt><b>%clock</b></dt> 
<dd>Traces system calls that read or modify system clocks.</dd> 
<dt><b>%pure</b></dt> 
<dd>Traces system calls that always succeed and have no arguments. Currently, this list includes <b>arc_gettls</b>(2), <b><a href="/docs/linux/man/2-getdtablesize/">getdtablesize</a></b>(2), <b><a href="/docs/linux/man/2-getegid/">getegid</a></b>(2), <b><a href="/docs/linux/man/2-getegid32/">getegid32</a></b>(2), <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2), <b><a href="/docs/linux/man/2-geteuid32/">geteuid32</a></b>(2), <b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-getgid32/">getgid32</a></b>(2), <b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2), <b><a href="/docs/linux/man/2-getpgrp/">getpgrp</a></b>(2), <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/2-getppid/">getppid</a></b>(2), <b><a href="/docs/linux/man/2-get_thread_area/">get_thread_area</a></b>(2) (on architectures other than x86), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2), <b>get_tls</b>(2), <b><a href="/docs/linux/man/2-getuid/">getuid</a></b>(2), <b><a href="/docs/linux/man/2-getuid32/">getuid32</a></b>(2), <b>getxgid</b>(2), <b>getxpid</b>(2), <b>getxuid</b>(2), <b>kern_features</b>(2), and <b>metag_get_tls</b>(2) system calls.</dd>
<dd>The <b>-c</b> option is useful for determining which system calls might be useful to trace. For example, <b>--trace</b>=<b>open,close,read,write</b> means to only trace those four system calls. Be careful when making inferences about the user/kernel boundary if only a subset of system calls are being monitored. The default is <b>--trace</b>=<b>all</b>.</dd></dl>
<dl> 
<dt><b>-e trace-fd</b>=<i>set</i></dt> 
 
<dt><b>-e trace-fds</b>=<i>set</i></dt> 
 
<dt><b>-e fd</b>=<i>set</i></dt> 
 
<dt><b>-e fds</b>=<i>set</i></dt> 
 
<dt><b>--trace-fds</b>=<i>set</i></dt> 
<dd>Traces only the system calls that operate on the specified subset of (non-negative) file descriptors. Note that usage of this option also filters out all the system calls that do not operate on file descriptors at all.</dd>
<dd>This filter is combined with the <b>--trace-path</b> filter; a system call is traced if it matches either of them.</dd></dl>
<dl> 
<dt><b>-e signal</b>=<i>set</i></dt> 
 
<dt><b>-e signals</b>=<i>set</i></dt> 
 
<dt><b>-e s</b>=<i>set</i></dt> 
 
<dt><b>--signal</b>=<i>set</i></dt> 
<dd>Traces only the specified subset of signals. The default is <b>--signal</b>=<b>all</b>. For example, <b>--signal</b>=!<b>SIGIO</b> (or <b>--signal</b>=!<b>io</b>) causes <b>SIGIO</b> signals not to be traced.</dd> 
<dt><b>-e status</b>=<i>set</i></dt> 
 
<dt><b>--status</b>=<i>set</i></dt> 
<dd>Prints only system calls with the specified return status. The default is <b>--status</b>=<b>all</b>. When using the <b>status</b> qualifier, the chronological order of events may not be preserved. This is because <b>strace</b> must wait for a system call to complete before deciding whether to print it. If two system calls are executed by concurrent threads, <b>strace</b> will first print both the entry and exit of the first system call to exit, regardless of their respective entry time. The entry and exit of the second system call to exit will be printed afterwards. Here is an example when <b><a href="/docs/linux/man/2-select/">select</a></b>(2) is called, but a different thread calls <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) before <b><a href="/docs/linux/man/2-select/">select</a></b>(2) finishes:  <pre>[pid 28779] 1130322148.939977 clock_gettime(CLOCK_REALTIME, {1130322148, 939977000}) = 0
[pid 28772] 1130322148.438139 select(4, [3], NULL, NULL, NULL) = 1 (in [3])
    </pre> <p><i>set</i> can include the following elements:</p> </dd>
</dl> <dl> 
<dt><b>successful</b></dt> 
<dd>Traces system calls that returned without an error code. The <b>-z</b> option has the effect of <b>--status</b>=<b>successful</b>.</dd> 
<dt><b>failed</b></dt> 
<dd>Traces system calls that returned with an error code. The <b>-Z</b> option has the effect of <b>--status</b>=<b>failed</b>.</dd> 
<dt><b>unfinished</b></dt> 
<dd>Traces system calls that did not return. This might happen, for example, due to an execve call in a different thread from the same thread group.</dd> 
<dt><b>unavailable</b></dt> 
<dd>Traces system calls that returned but strace failed to fetch the error status.</dd> 
<dt><b>detached</b></dt> 
<dd>Traces system calls for which strace detached before the return.</dd>
</dl> <dl> 
<dt><b>-P </b><i>path</i></dt> 
 
<dt><b>--trace-path</b>=<b><i>path</i></b></dt> 
<dd>Traces only system calls accessing <i>path</i>. Multiple <b>-P</b> options can be used to specify several paths. This filter is combined with the <b>--trace-fds</b> filter; a system call is traced if it matches either option.</dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--successful-only</b></dt> 
<dd>Prints only system calls that returned without an error code.</dd> 
<dt><b>-Z</b></dt> 
 
<dt><b>--failed-only</b></dt> 
<dd>Prints only system calls that returned with an error code.</dd>
</dl> <h3>Output format</h3>
<dl> 
<dt><b>-a </b><i>column</i></dt> 
 
<dt><b>--columns</b>=<b><i>column</i></b></dt> 
<dd>Aligns return values in a specific column (default column 40).</dd> 
<dt><b>-e abbrev</b>=<i>syscall_set</i></dt> 
 
<dt><b>-e a</b>=<i>syscall_set</i></dt> 
 
<dt><b>--abbrev</b>=<i>syscall_set</i></dt> 
<dd>Abbreviates the output from printing each member of large structures. The syntax of the <i>syscall_set</i> specification is the same as in the <b>--trace</b> option. The default is <b>--abbrev</b>=<b>all</b>. The <b>-v</b> option has the effect of <b>--abbrev</b>=<b>none</b>.</dd> 
<dt><b>-e verbose</b>=<i>syscall_set</i></dt> 
 
<dt><b>-e v</b>=<i>syscall_set</i></dt> 
 
<dt><b>--verbose</b>=<i>syscall_set</i></dt> 
<dd>Dereferences structures for the specified set of system calls. The syntax of the <i>syscall_set</i> specification is the same as in the <b>--trace</b> option. The default is <b>--verbose</b>=<b>all</b>.</dd> 
<dt><b>-e raw</b>=<i>syscall_set</i></dt> 
 
<dt><b>-e x</b>=<i>syscall_set</i></dt> 
 
<dt><b>--raw</b>=<i>syscall_set</i></dt> 
<dd>Prints raw, undecoded arguments for the specified set of system calls. The syntax of the <i>syscall_set</i> specification is the same as in the <b>--trace</b> option. This option has the effect of causing all arguments to be printed in hexadecimal. This option is useful if the decoding is not trusted, or if the actual numeric value of an argument is needed. See also <b>-X raw</b> option.</dd> 
<dt><b>-e read</b>=<i>set</i></dt> 
 
<dt><b>-e reads</b>=<i>set</i></dt> 
 
<dt><b>-e r</b>=<i>set</i></dt> 
 
<dt><b>--read</b>=<i>set</i></dt> 
<dd>Performs a full hexadecimal and ASCII dump of all the data read from file descriptors listed in the specified set. For example, to see all input activity on file descriptors <i>3</i> and <i>5</i> use <b>--read</b>=<i>3</i>,<i>5</i>. Note that this is independent from the normal tracing of the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) system call that is controlled by the option <b>--trace</b>=<b>read</b>.</dd> 
<dt><b>-e write</b>=<i>set</i></dt> 
 
<dt><b>-e writes</b>=<i>set</i></dt> 
 
<dt><b>-e w</b>=<i>set</i></dt> 
 
<dt><b>--write</b>=<i>set</i></dt> 
<dd>Performs a full hexadecimal and ASCII dump of all the data written to file descriptors listed in the specified set. For example, to see all output activity on file descriptors <i>3</i> and <i>5</i> use <b>--write</b>=<i>3</i>,<i>5</i>. Note that this is independent from the normal tracing of the <b><a href="/docs/linux/man/2-write/">write</a></b>(2) system call that is controlled by the option <b>--trace</b>=<b>write</b>.</dd> 
<dt><b>-e quiet</b>=<i>set</i></dt> 
 
<dt><b>-e silent</b>=<i>set</i></dt> 
 
<dt><b>-e silence</b>=<i>set</i></dt> 
 
<dt><b>-e q</b>=<i>set</i></dt> 
 
<dt><b>--quiet</b>=<i>set</i></dt> 
 
<dt><b>--silent</b>=<i>set</i></dt> 
 
<dt><b>--silence</b>=<i>set</i></dt> 
<dd>Suppresses various information messages. The default is <b>--quiet</b>=<b>none</b>. <i>set</i> can include the following elements:</dd>
</dl> <dl> 
<dt><b>attach</b></dt> 
<dd>Suppresses messages about attaching and detaching (&quot;<b>[ Process NNNN attached ]</b>&quot;, &quot;<b>[ Process NNNN detached ]</b>&quot;).</dd> 
<dt><b>exit</b></dt> 
<dd>Suppress messages about process exits (&quot;<b>+++ exited with SSS +++</b>&quot;).</dd> 
<dt><b>path-resolution</b></dt> 
<dd>Suppress messages about resolution of paths provided via the <b>-P</b> option (&quot;<b>Requested path &quot;...&quot; resolved into &quot;...&quot;</b>&quot;).</dd> 
<dt><b>personality</b></dt> 
<dd>Suppress messages about process personality changes (&quot;<b>[ Process PID=NNNN runs in PPP mode. ]</b>&quot;).</dd> 
<dt><b>thread-execve</b></dt> 
 
<dt><b>superseded</b></dt> 
<dd>Suppress messages about process being superseded by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) in another thread (&quot;<b>+++ superseded by execve in pid NNNN +++</b>&quot;).</dd>
</dl> <dl> 
<dt><b>-e decode-fds</b>=<i>set</i></dt> 
 
<dt><b>--decode-fds</b>=<i>set</i></dt> 
<dd>Decodes various information associated with file descriptors. The default is <b>--decode-fds</b>=<b>none</b>. <i>set</i> can include the following elements:</dd>
</dl> <dl> 
<dt><b>path</b></dt> 
<dd>Prints file paths. Also enables printing of tracee's current working directory when <b>AT_FDCWD</b> constant is used.</dd> 
<dt><b>socket</b></dt> 
<dd>Prints socket protocol-specific information.</dd> 
<dt><b>dev</b></dt> 
<dd>Prints character/block device numbers.</dd> 
<dt><b>eventfd</b></dt> 
<dd>Prints eventfd object details associated with eventfd file descriptors.</dd> 
<dt><b>pidfd</b></dt> 
<dd>Prints PIDs associated with pidfd file descriptors.</dd> 
<dt><b>signalfd</b></dt> 
<dd>Prints signal masks associated with signalfd file descriptors.</dd>
</dl> <dl> 
<dt><b>-e decode-pids</b>=<i>set</i></dt> 
 
<dt><b>--decode-pids</b>=<i>set</i></dt> 
<dd>Decodes various information associated with process IDs (and also thread IDs, process group IDs, and session IDs). The default is <b>--decode-pids</b>=<b>none</b>. <i>set</i> can include the following elements:</dd>
</dl> <dl> 
<dt><b>comm</b></dt> 
<dd>Prints command names associated with thread or process IDs.</dd> 
<dt><b>pidns</b></dt> 
<dd>Prints thread, process, process group, and session IDs in strace's PID namespace if the tracee is in a different PID namespace.</dd>
</dl> <dl> 
<dt><b>-e kvm</b>=<b>vcpu|vcpu+</b></dt> 
 
<dt><b>--kvm</b>=<b>vcpu|vcpu+</b></dt> 
<dd>Prints the exit reason of kvm vcpu (=<b>vcpu</b>), or prints the whole kvm_run struct including the reason (=<b>vcpu+</b>). Requires Linux kernel version 4.16.0 or higher.</dd>
<dd>The <b>vcpu+</b> output uses prefixes <b>VCPU:</b><i>CPU#</i><b>&lt;</b> and <b>VCPU:</b><i>CPU#</i><b>&gt;</b>. Lines starting with the former indicate the state of the structure before calling KVM_RUN, and those starting with the latter show the state after calling KVM_RUN.</dd></dl>
<dl> 
<dt><b>-e namespace</b>=<b>new</b></dt> 
 
<dt><b>--namespace</b>=<b>new</b></dt> 
<dd>Prints the new namespaces entered by the tracee. The following system calls are supported: <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), and <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2).</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--instruction-pointer</b></dt> 
<dd>Prints the instruction pointer at the time of the system call.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--syscall-number</b></dt> 
<dd>Prints the system call number.</dd> 
<dt><b>-N</b></dt> 
 
<dt><b>--arg-names</b></dt> 
<dd>Prints the system call argument names.</dd> 
<dt><b>-o </b><i>filename</i></dt> 
 
<dt><b>--output</b>=<b><i>filename</i></b></dt> 
<dd>Writes the trace output to the file <i>filename</i> rather than to stderr. <i>filename</i>.<i>pid</i> form is used if <b>-ff</b> option is supplied. If the argument begins with '|' or '!', the rest of the argument is treated as a command and all output is piped to it. This is convenient for piping the debugging output to a program without affecting the redirections of executed programs. Piping output to a command is not currently compatible with the <b>-ff</b> option.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--output-append-mode</b></dt> 
<dd>Opens the file provided in the <b>-o</b> option in append mode.</dd> 
<dt><b>--color</b>=<b><i>when</i></b></dt> 
<dd>Colorize the trace output. The default is <b>--color</b>=<b>auto</b>, which enables color only when the trace output stream is a terminal (by default stderr; see <b>-o</b>) that supports at least 8 colors. If the <b>NO_COLOR</b> environment variable is set, color is disabled unless <b>--color</b>=<b>always</b> is specified. The <i>when</i> parameter can be one of <b>auto</b>, <b>always</b>, or <b>never</b>. Custom color schemes can be specified with the <b>STRACE_COLORS</b> environment variable, for example:</dd>
</dl>
<p>STRACE_COLORS=&quot;syscall=1;33:argname=39:argval=35:const=1;36:comment=36:punct=0:retval=32:error=31&quot;</p>
<dl> 
 
<dd>The format of this value is <b>key</b>=<b><i>value</i></b> pairs separated by <b>:</b> with semicolon-separated SGR codes as values.</dd> 
 
<dd>The default palette uses standard ANSI colors (SGR 30–37) and bold attributes rather than bright colors (SGR 90–97), so that terminal color themes can adapt them for both dark and light backgrounds.</dd> 
 
<dd>Recognized color keys are: <b>syscall</b>, <b>argname</b>, <b>argval</b>, <b>const</b>, <b>comment</b>, <b>punct</b>, <b>retval</b>, <b>error</b>.</dd>
</dl>
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
 
<dt><b>--quiet</b>=<b>attach</b>,<b>personality</b></dt> 
<dd>Suppresses messages about attaching, detaching, and personality changes. This happens automatically when output is redirected to a file and the command is run directly instead of attaching.</dd> 
<dt><b>-qq</b></dt> 
 
<dt><b>--quiet</b>=<b>attach</b>,<b>personality</b>,<b>exit</b></dt> 
<dd>Suppresses messages about attaching, detaching, personality changes, and process exit status.</dd> 
<dt><b>-qqq</b></dt> 
 
<dt><b>--quiet</b>=<b>all</b></dt> 
<dd>Suppresses all suppressible messages (please refer to the <b>--quiet</b> option description for the full list of suppressible messages).</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--relative-timestamps</b>[=<b><i>precision</i></b>]</dt> 
<dd>Prints a relative timestamp upon entry to each system call. This records the time difference between the beginning of successive system calls. <i>precision</i> can be one of <b>s</b> (for seconds), <b>ms</b> (milliseconds), <b>us</b> (microseconds), or <b>ns</b> (nanoseconds), and allows setting the precision of time value being printed. Default is <b>us</b> (microseconds). Note that because the <b>-r</b> option uses the monotonic clock, its measurements may differ from the time differences reported by the <b>-t</b> option, which uses the wall clock.</dd> 
<dt><b>-s </b><i>strsize</i></dt> 
 
<dt><b>--string-limit</b>=<b><i>strsize</i></b></dt> 
<dd>Specifies the maximum string size to print (the default is 32). Note that filenames are not considered strings and are always printed in full.</dd> 
<dt><b>--absolute-timestamps</b>[=[[<b>format:</b>]<b><i>format</i></b>],[[<b>precision:</b>]<b><i>precision</i></b><i>]]</i></dt> 
 
<dt><b>--timestamps</b>[=[[<b>format:</b>]<b><i>format</i></b>],[[<b>precision:</b>]<b><i>precision</i></b><i>]]</i></dt> 
<dd>Prefixes each line of the trace with the wall clock time in the specified <i>format</i> with the specified <i>precision</i>. <i>format</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No time stamp is printed. Can be used to override the previous setting.</dd> 
<dt><b>time</b></dt> 
<dd>Wall clock time (<b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string is <b>%T</b>).</dd> 
<dt><b>unix</b></dt> 
<dd>Number of seconds since the epoch (<b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format string is <b>%s</b>).</dd>
<dd><i>precision</i> can be one of <b>s</b> (for seconds), <b>ms</b> (milliseconds), <b>us</b> (microseconds), or <b>ns</b> (nanoseconds). Default arguments for the option are <b>format:time</b>,<b>precision:s</b>.</dd></dl>
<dl> 
<dt><b>-t</b></dt> 
 
<dt><b>--absolute-timestamps</b></dt> 
<dd>Prefixes each line of the trace with the wall clock time.</dd> 
<dt><b>-tt</b></dt> 
 
<dt><b>--absolute-timestamps</b>=<b>precision:us</b></dt> 
<dd>Prints the wall clock time with microsecond precision.</dd> 
<dt><b>-ttt</b></dt> 
 
<dt><b>--absolute-timestamps</b>=<b>format:unix</b>,<b>precision:us</b></dt> 
<dd>Prints the wall clock time as seconds since the epoch, with microsecond precision.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--syscall-times</b>[=<b><i>precision</i></b>]</dt> 
<dd>Shows the time spent in system calls. This records the time difference between the beginning and the end of each system call. <i>precision</i> can be one of <b>s</b> (for seconds), <b>ms</b> (milliseconds), <b>us</b> (microseconds), or <b>ns</b> (nanoseconds), and allows setting the precision of time value being printed. Default is <b>us</b> (microseconds).</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--no-abbrev</b></dt> 
<dd>Prints unabbreviated versions of environment, stat, termios, etc. calls. These structures are very common, so the default behavior is to display a reasonable subset of their members. Use this option to see all members in full detail.</dd> 
<dt><b>--strings-in-hex</b>[=<b><i>option</i></b>]</dt> 
<dd>Controls the use of hexadecimal escape sequences when printing strings. This option alters the default escaping behavior.</dd>
<dd>Normally (when neither this option nor -x is used), <b>strace</b> introduces escape sequences in two situations: to represent non-printable and non-ASCII characters (i.e., those with character codes less than 32 or greater than 127), or to disambiguate output, for example, by escaping the quotation marks that enclose a string or the angle brackets used in file descriptor paths. When a character must be escaped, <b>strace</b> prioritizes symbolic C-standard sequences if one exists: “<b>\t</b>” (tab), “<b>\n</b>” (newline), “<b>\v</b>” (vertical tab), “<b>\f</b>” (form feed), and “<b>\r</b>” (carriage return). For all other characters that require escaping, <b>strace</b> defaults to using an octal representation of the character's byte value. This option allows you to override this default behavior and use hexadecimal escapes instead of octal ones.</dd> 
 
<dd><i>option</i> can be one of the following:</dd></dl> <dl> 
<dt><b>none</b></dt> 
<dd>Hexadecimal numbers are not used in the output at all. When there is a need to emit an escape sequence, octal numbers are used.</dd> 
<dt><b>non-ascii-chars</b></dt> 
<dd>Hexadecimal numbers are used instead of octal in the escape sequences.</dd> 
<dt><b>non-ascii</b></dt> 
<dd>Strings that contain non-ASCII characters are printed using escape sequences with hexadecimal numbers.</dd> 
<dt><b>all</b></dt> 
<dd>All strings are printed using escape sequences with hexadecimal numbers.</dd>
<dd>When the option is supplied without an argument, <b>all</b> is assumed.</dd></dl>
<dl> 
<dt><b>-x</b></dt> 
 
<dt><b>--strings-in-hex</b>=<b>non-ascii</b></dt> 
<dd>Prints all non-ASCII strings in hexadecimal string format.</dd> 
<dt><b>-xx</b></dt> 
 
<dt><b>--strings-in-hex</b>[=<b>all</b>]</dt> 
<dd>Prints all strings in hexadecimal string format.</dd> 
<dt><b>-X </b><i>format</i></dt> 
 
<dt><b>--const-print-style</b>=<b><i>format</i></b></dt> 
<dd>Sets the format for printing of named constants and flags. Supported <i>format</i> values are:</dd>
</dl> <dl> 
<dt><b>raw</b></dt> 
<dd>Raw number output, without decoding.</dd> 
<dt><b>abbrev</b></dt> 
<dd>Outputs a named constant or a set of flags instead of the raw number if they are found. This is the default <b>strace</b> behaviour.</dd> 
<dt><b>verbose</b></dt> 
<dd>Outputs both the raw value and the decoded string (as a comment).</dd>
</dl> <dl> 
<dt><b>-y</b></dt> 
 
<dt><b>--decode-fds</b></dt> 
 
<dt><b>--decode-fds</b>=<b>path</b></dt> 
<dd>Prints paths associated with file descriptor arguments and with the <b>AT_FDCWD</b> constant.</dd> 
<dt><b>-yy</b></dt> 
 
<dt><b>--decode-fds</b>=<b>all</b></dt> 
<dd>Prints all available information associated with file descriptors: protocol-specific information associated with socket file descriptors, block/character device number associated with device file descriptors, and PIDs associated with pidfd file descriptors.</dd> 
<dt><b>--pidns-translation</b></dt> 
 
<dt><b>--decode-pids</b>=<b>pidns</b></dt> 
<dd>If strace and tracee are in different PID namespaces, print PIDs in strace's namespace, too.</dd> 
<dt><b>-Y</b></dt> 
 
<dt><b>--decode-pids</b>=<b>comm</b></dt> 
<dd>Prints command names for PIDs.</dd> 
<dt><b>--always-show-pid</b></dt> 
<dd>Shows PID prefix also for the process started by strace. Implied when -f and -o are both specified.</dd>
</dl> <h3>Statistics</h3>
<dl> 
<dt><b>-c</b></dt> 
 
<dt><b>--summary-only</b></dt> 
<dd>Counts time, calls, and errors for each system call and report a summary on program exit, suppressing the regular output. This shows system time (CPU time spent in the kernel), which is independent of wall clock time. If <b>-c</b> is used with <b>-f</b>, only aggregate totals for all traced processes are kept.</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--summary</b></dt> 
<dd>Like <b>-c</b>, but also prints the regular output while processes are running.</dd> 
<dt><b>-O </b><i>overhead</i></dt> 
 
<dt><b>--summary-syscall-overhead</b>=<b><i>overhead</i></b></dt> 
<dd>Sets the overhead for tracing system calls to <i>overhead</i>. This is useful for overriding the default heuristic, which estimates the time spent in the measurement process itself when timing system calls with the <b>-c</b> option. The accuracy of the heuristic can be gauged by timing a given program run without tracing (using <b><a href="/docs/linux/man/1-time/">time</a></b>(1)) and comparing the accumulated system call time to the total produced using <b>-c</b>.</dd>
<dd>The format of <i>overhead</i> specification is described in section <i>Time specification format description</i>.</dd></dl>
<dl> 
<dt><b>-S </b><i>sortby</i></dt> 
 
<dt><b>--summary-sort-by</b>=<b><i>sortby</i></b></dt> 
<dd>Sorts the output of the histogram printed by the <b>-c</b> option by the specified criterion. Valid values are <b>time</b> (or <b>time-percent</b> or <b>time-total</b> or <b>total-time</b>), <b>min-time</b> (or <b>shortest</b> or <b>time-min</b>), <b>max-time</b> (or <b>longest</b> or <b>time-max</b>), <b>avg-time</b> (or <b>time-avg</b>), <b>calls</b> (or <b>count</b>), <b>errors</b> (or <b>error</b>), <b>name</b> (or <b>syscall</b> or <b>syscall-name</b>), and <b>nothing</b> (or <b>none</b>); default is <b>time</b>.</dd> 
<dt><b>-U </b><i>columns</i></dt> 
 
<dt><b>--summary-columns</b>=<b><i>columns</i></b></dt> 
<dd>Configures the set and order of columns shown in the call summary. The <i>columns</i> argument is a comma-separated list containing one or more of the following values:</dd>
</dl> <dl> 
<dt><b>time-percent</b> (or <b>time</b>)</dt> 
<dd>Percentage of cumulative time consumed by a specific system call.</dd> 
<dt><b>total-time</b> (or <b>time-total</b>)</dt> 
<dd>Total system (or wall clock, if <b>-w</b> option is provided) time consumed by a specific system call.</dd> 
<dt><b>min-time</b> (or <b>shortest</b> or <b>time-min</b>)</dt> 
<dd>Minimum observed call duration.</dd> 
<dt><b>max-time</b> (or <b>longest</b> or <b>time-max</b>)</dt> 
<dd>Maximum observed call duration.</dd> 
<dt><b>avg-time</b> (or <b>time-avg</b>)</dt> 
<dd>Average call duration.</dd> 
<dt><b>calls</b> (or <b>count</b>)</dt> 
<dd>Call count.</dd> 
<dt><b>errors</b> (or <b>error</b>)</dt> 
<dd>Error count.</dd> 
<dt><b>name</b> (or <b>syscall</b> or <b>syscall-name</b>)</dt> 
<dd>System call name.</dd>
<dd>The default value is <b>time-percent</b>,<b>total-time</b>,<b>avg-time</b>,<b>calls</b>,<b>errors</b>,<b>name</b>. If the <b>name</b> field is not supplied explicitly, it is added as the last column.</dd></dl>
<dl> 
<dt><b>-w</b></dt> 
 
<dt><b>--summary-wall-clock</b></dt> 
<dd>Summarizes the wall clock time for each system call, measured from its beginning to its end. The default is to summarize the system time.</dd>
</dl> <h3>Tampering</h3>
<dl> 
<dt><b>--inject</b>=<i>syscall_set</i>[:<b>error</b>=<i>errno</i>|:<b>retval</b>=<i>value</i>][:<b>signal</b>=<i>sig</i>][:<b>syscall</b>=<i>syscall</i>][:<b>delay_enter</b>=<i>delay</i>][:<b>delay_exit</b>=<i>delay</i>][:<b>poke_enter</b>=<i>@argN=DATAN,@argM=DATAM...</i>][:<b>poke_exit</b>=<i>@argN=DATAN,@argM=DATAM...</i>][:<b>when</b>=<i>expr</i>] </dt> 
<dd>Performs system call tampering for the specified set of system calls.</dd>
<dd>The syntax of the <i>syscall_set</i> specification is the same as in the <b>--trace</b> option.</dd> 
 
<dd>At least one of <b>error</b>, <b>retval</b>, <b>signal</b>, <b>delay_enter</b>, <b>delay_exit</b>, <b>poke_enter</b>, or <b>poke_exit</b> action options must be specified. <b>error</b> and <b>retval</b> are mutually exclusive.</dd> 
 
<dd>If the <b>error</b>=<i>errno</i> option is specified, a fault is injected into the system call. This is achieved by replacing the system call number with -1 (representing an invalid system call) and setting the error code to the specified <i>errno</i>. This behavior of replacing the syscall number with -1 can be overridden using the <b>syscall</b>= option. The <i>errno</i> can be a symbolic name like <b>ENOSYS</b> or a numeric value in the range 1..4095.</dd> 
 
<dd>If the <b>retval</b>=<i>value</i> option is specified, a success value is injected. The system call number is replaced as with the <b>error</b>= option, but instead of an error, the specified success <i>value</i> is returned to the caller process.</dd> 
 
<dd>If the <b>signal</b>=<i>sig</i> option is specified with either a symbolic value like <b>SIGSEGV</b> or a numeric value within 1..<b>SIGRTMAX</b> range, that signal is delivered on entering every system call specified by the <i>syscall_set</i>.</dd> 
 
<dd>If the <b>delay_enter</b>=<i>delay</i> or <b>delay_exit</b>=<i>delay</i> options are specified, delay injection is performed: the tracee is delayed by time period specified by <i>delay</i> on entering or exiting the system call, respectively. The format of <i>delay</i> specification is described in section <i>Time specification format description</i>.</dd> 
 
<dd>If the <b>poke_enter</b>=<i>@argN=DATAN,@argM=DATAM...</i> or <b>poke_exit</b>=<i>@argN=DATAN,@argM=DATAM...</i> options are specified, tracee's memory at locations, pointed to by system call arguments <i>argN</i> and <i>argM</i> (going from <i>arg1</i> to <i>arg7</i>) is overwritten by data <i>DATAN</i> and <i>DATAM</i> (specified in hexadecimal format; for example <b>poke_enter</b>=<i>@arg1=0000DEAD0000BEEF</i>). The <b>poke_enter</b> option modifies memory on system call enter, while <b>poke_exit</b> does so on system call exit.</dd> 
 
<dd>The injection actions are independent. For example, specifying only <b>signal</b>= delivers a signal without altering the system call's outcome or delaying it. Similarly, specifying only <b>error</b>= injects a system call fault without adding a signal or delay.</dd> 
 
<dd>If the <b>signal</b>=<i>sig</i> option is specified together with <b>error</b>=<i>errno</i> or <b>retval</b>=<i>value</i>, then both injection of a fault or success and signal delivery are performed.</dd> 
 
<dd>If the <b>syscall</b>=<i>syscall</i> option is specified, the given <i>syscall</i> is injected instead of the default -1. The specified <i>syscall</i> must have no side effects; currently, only system calls from the <b>%pure</b> set are supported.</dd> 
 
<dd>Unless the <b>when</b>=<i>expr</i> subexpression is specified, an injection is being made into every invocation of each system call from the <i>syscall_set</i>.</dd> 
 
<dd>The format of the subexpression is:</dd><dd><i>first</i>[<b>..</b><i>last</i>][<b>+</b>[<i>step</i>]]</dd>
<dd>Number <i>first</i> stands for the first invocation number in the range, number <i>last</i> stands for the last invocation number in the range, and <i>step</i> stands for the step between two consecutive invocations. The following combinations are useful:</dd></dl> <dl> 
<dt><i>first</i></dt> 
<dd>Injects into invocation number <i>first</i> only for each system call in the <i>syscall_set</i>.</dd> 
<dt><i>first</i><b>..</b><i>last</i></dt> 
<dd>Injects into invocations from <i>first</i> through <i>last</i> (inclusive) for each system call in the <i>syscall_set</i>.</dd> 
<dt><i>first</i><b>+</b></dt> 
<dd>Injects into every invocation, starting with number <i>first</i>, for each system call in the <i>syscall_set</i>.</dd> 
<dt><i>first</i><b>+</b><i>step</i></dt> 
<dd>Injects into invocations number <i>first</i>, <i>first</i>+<i>step</i>, <i>first</i>+<i>step</i>+<i>step</i>, and so on, for each system call in the <i>syscall_set</i>.</dd> 
<dt><i>first</i><b>..</b><i>last</i><b>+</b><i>step</i></dt> 
<dd>Same as the previous, but consider only invocations with numbers up to <i>last</i> (inclusive).</dd>
<dd>For example, to fail each third and subsequent chdir system calls with <b>ENOENT</b>, use <b>--inject</b>=<i>chdir</i>:<b>error</b>=<i>ENOENT</i>:<b>when</b>=<i>3</i><b>+</b>.</dd> 
 
<dd>The valid range for numbers <i>first</i> and <i>step</i> is 1..65535, and for number <i>last</i> is 1..65534.</dd> 
 
<dd>An injection expression can contain at most one fault or return value specification (i.e., either <b>error</b>= or <b>retval</b>=) and at most one <b>signal</b>= specification. If an injection expression contains multiple <b>when</b>= specifications, the last one takes precedence.</dd> 
 
<dd>Accounting of system calls that are subject to injection is done per system call and per tracee.</dd> 
 
<dd>Specification of system call injection can be combined with other system call filtering options, for example, <b>-P </b><i>/dev/urandom </i><b>--inject</b>=<i>file</i>:<b>error</b>=<i>ENOENT</i>.</dd></dl>
<dl> 
<dt><b>-e inject</b>=<i>args</i></dt> 
<dd>This is equivalent to <b>--inject</b>=<i>args</i>.</dd> 
<dt><b>--fault</b>=<i>syscall_set</i>[:<b>error</b>=<i>errno</i>][:<b>when</b>=<i>expr</i>]</dt> 
<dd>Performs system call fault injection for the specified set of system calls.</dd>
<dd>This is a shortcut for the more general <b>--inject</b>= option, using a default <i>errno</i> of <b>ENOSYS</b>.</dd></dl>
<dl> 
<dt><b>-e fault</b>=<i>args</i></dt> 
<dd>This is equivalent to <b>--fault</b>=<i>args</i>.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-d</b></dt> 
 
<dt><b>--debug</b></dt> 
<dd>Shows some debugging output of <b>strace</b> itself on the standard error.</dd> 
<dt><b>-F</b></dt> 
<dd>This option is deprecated. It is retained for backward compatibility only and may be removed in future releases. Using multiple <b>-F</b> options is equivalent to a single <b>-f</b>. This option is ignored entirely if used in conjunction with one or more <b>-f</b> options.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Prints the help summary.</dd> 
<dt><b>--seccomp-bpf</b></dt> 
<dd>Attempts to use seccomp-bpf (see <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)) to cause the kernel to stop the tracee only for the system calls that are being traced.</dd>
<dd>This option has no effect unless <b>-f</b>/<b>--follow-forks</b> is also specified. <b>--seccomp-bpf</b> is not compatible with <b>--syscall-limit</b> and <b>-b</b>/<b>--detach-on</b> options. It is also not applicable to processes attached using <b>-p</b>/<b>--attach</b> option.</dd> 
 
<dd>An attempt to enable system calls filtering using seccomp-bpf may fail for various reasons, e.g. there are too many system calls to filter, the seccomp API is not available, or <b>strace</b> itself is being traced. If the seccomp-bpf filter setup fails, <b>strace</b> proceeds as usual, stopping traced processes on every system call.</dd> 
 
<dd>When <b>--seccomp-bpf</b> is activated and <b>-p</b>/<b>--attach</b> option is not used, <b>--kill-on-exit</b> option is activated as well.</dd> 
 
<dd>Note that in cases when the tracee has another seccomp filter that returns an action value with a precedence greater than <b>SECCOMP_RET_TRACE</b>, <b>strace --seccomp-bpf</b> will not be notified. That is, if another seccomp filter, for example, disables the system call or kills the tracee, then <b>strace --seccomp-bpf</b> will not be aware of that system call invocation at all.</dd></dl>
<dl> 
<dt><b>--tips</b>[=[[<b>id:</b>]<b><i>id</i></b>],[[<b>format:</b>]<b><i>format</i></b>]]</dt> 
<dd>Shows strace tips, tricks, and tweaks before exit. The <i>id</i> can be a non-negative integer to print a specific tip (note: these IDs are not guaranteed to be stable). It can also be <b>random</b> (the default), in which case a random tip is printed. <i>format</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No tip is printed. Can be used to override the previous setting.</dd> 
<dt><b>compact</b></dt> 
<dd>Prints the tip just big enough to contain all the text.</dd> 
<dt><b>full</b></dt> 
<dd>Prints the tip in its full glory.</dd>
<dd>Default is <b>id:random,format:compact</b>.</dd></dl>
<dl> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Prints the version number of <b>strace</b> and the list of enabled optional features. Multiple instances of this option beyond specific threshold tend to increase der Strauss awareness.</dd>
</dl> <h3>Time specification format description</h3>
<p>Time values are specified as a decimal floating point number (in a format accepted by <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3)), optionally followed by a suffix to indicate the unit of time: <b>s</b> (seconds), <b>ms</b> (milliseconds), <b>us</b> (microseconds), or <b>ns</b> (nanoseconds). If no suffix is specified, the value defaults to microseconds.</p>
<p>The described format is used for <b>-O</b>, <b>--inject</b>=<b>delay_enter</b>, and <b>--inject</b>=<b>delay_exit</b> options.</p> <h2>DIAGNOSTICS</h2>
<p>When <i>command</i> exits, <b>strace</b> exits with the same exit status. If <i>command</i> is terminated by a signal, <b>strace</b> terminates itself with the same signal, so that <b>strace</b> can be used as a wrapper process transparent to the invoking parent process. Note that the parent-child relationship (signal stop notifications, the <b><a href="/docs/linux/man/2-getppid/">getppid</a></b>(2) value, etc) between the traced process and its parent is not preserved unless <b>-D</b> is used.</p>
<p>When using <b>-p</b> without a <i>command</i>, the exit status of <b>strace</b> is zero unless no processes have been attached or an unexpected error occurred during tracing.</p> <h2>SETUID INSTALLATION</h2>
<p>If <b>strace</b> is installed setuid to root, then the invoking user will be able to attach to and trace processes owned by any user. In addition, setuid and setgid programs will be executed and traced with the correct effective privileges. Since these capabilities should only be granted to users with full root privileges, installing <b>strace</b> as setuid to root is only appropriate when its use is restricted to such trusted users. For example, a special version of <b>strace</b> could be installed with mode 'rwsr-x---', user <b>root,</b> and group <b>trace</b>. In this configuration, only trusted users who are members of the <b>trace</b> group could execute it. If you use this feature, remember to also install a regular, non-setuid version of <b>strace</b> for ordinary users.</p> <h2>MULTIPLE PERSONALITIES SUPPORT</h2>
<p>On some architectures, <b>strace</b> can decode system calls for processes that use a different Application Binary Interface (ABI) from the one <b>strace</b> uses. Specifically, in addition to decoding native ABI, <b>strace</b> can decode the following ABIs on the following architectures:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Architecture</b></td> <td><b>ABIs supported</b></td> </tr> <tr> <td>x86_64</td> <td>i386, x32 [1]; i386 [2]</td> </tr> <tr> <td>AArch64</td> <td>ARM 32-bit EABI</td> </tr> <tr> <td>PowerPC 64-bit [3]</td> <td>PowerPC 32-bit</td> </tr> <tr> <td>s390x</td> <td>s390</td> </tr> <tr> <td>SPARC 64-bit</td> <td>SPARC 32-bit</td> </tr> <tr> <td>TILE 64-bit</td> <td>TILE 32-bit</td> </tr>
</table> <dl> 
<dt>[1]</dt> 
<dd>When <b>strace</b> is built as an x86_64 application</dd> 
<dt>[2]</dt> 
<dd>When <b>strace</b> is built as an x32 application</dd> 
<dt>[3]</dt> 
<dd>Big endian only</dd>
</dl> <p>This support is optional and depends on the ability to generate and parse structure definitions at build time. Refer to the output of the <b>strace -V</b> command to determine which ABIs are supported by your <b>strace</b> build. In this context, &quot;non-native&quot; refers to an ABI that differs from the one <b>strace</b> is using:</p>
<dl> 
<dt><b>m32-mpers</b></dt> 
<dd><b>strace</b> can trace and properly decode non-native 32-bit binaries.</dd> 
<dt><b>no-m32-mpers</b></dt> 
<dd><b>strace</b> can trace, but cannot properly decode non-native 32-bit binaries.</dd> 
<dt><b>mx32-mpers</b></dt> 
<dd><b>strace</b> can trace and properly decode non-native 32-on-64-bit binaries.</dd> 
<dt><b>no-mx32-mpers</b></dt> 
<dd><b>strace</b> can trace, but cannot properly decode non-native 32-on-64-bit binaries.</dd>
</dl>
<p>If the output contains neither <b>m32-mpers</b> nor <b>no-m32-mpers</b>, it means that support for decoding non-native 32-bit binaries is not applicable to the architecture.</p>
<p>Likewise, if the output contains neither <b>mx32-mpers</b> nor <b>no-mx32-mpers</b>, it means that support for decoding non-native 32-on-64-bit binaries is not applicable to the architecture.</p> <h2>NOTES</h2>
<p>Systems that use shared libraries often produce a large amount of tracing output when loading them.</p>
<p>It is instructive to think about system call inputs and outputs as data-flow across the user/kernel boundary. Because user-space and kernel-space are separate and address-protected, it is sometimes possible to make deductive inferences about process behavior using inputs and outputs as propositions.</p>
<p>In some cases, a system call will differ from the documented behavior or have a different name. For example, the underlying <b><a href="/docs/linux/man/2-faccessat/">faccessat</a></b>(2) system call does not have a <i>flags</i> argument, and the <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2) library function is implemented using <b><a href="/docs/linux/man/2-prlimit64/">prlimit64</a></b>(2) system call on modern (2.6.38+) kernels. These discrepancies are normal characteristics of the system call interface and are handled by C library wrapper functions.</p>
<p>Some system calls have different names in different architectures and personalities. In these cases, system call filtering and printing uses the names that match corresponding <b>__NR_</b>* kernel macros of the tracee's architecture and personality. There are two exceptions from this general rule: <b><a href="/docs/linux/man/2-arm_fadvise64_64/">arm_fadvise64_64</a></b>(2) ARM system call and <b>xtensa_fadvise64_64</b>(2) Xtensa system call are filtered and printed as <b><a href="/docs/linux/man/2-fadvise64_64/">fadvise64_64</a></b>(2).</p>
<p>On the x32 ABI, some system calls are intended for 64-bit processes but can be invoked from x32 by setting the <b>__X32_SYSCALL_BIT</b> flag. When this occurs, <b>strace</b> designates these calls with a <b>#64</b> suffix. An example is <b><a href="/docs/linux/man/2-readv/">readv</a></b>(2), which is syscall number 19 on x86_64, whereas its distinct x32 counterpart is syscall number 515.</p>
<p>On some platforms, a process attached with the <b>-p</b> option may receive a spurious <b>EINTR</b> error from a non-restartable system call. This can have an unpredictable effect on the process if it does not attempt to restart the call. Ideally, all system calls should be restarted on <b>strace</b> attach, making the attach invisible to the traced process, but a few system calls aren't. Arguably, every instance of such behavior is a kernel bug.</p>
<p>Since <b>strace</b> executes the specified <i>command</i> directly without a shell, scripts that lack a shebang line (e.g., #!/bin/sh) will fail with an <b>ENOEXEC</b> error, even if a shell could run them correctly. It is advisable to manually supply a shell as a <i>command</i> with the script as its argument.</p> <h2>BUGS</h2>
<p>Programs that use the <i>setuid</i> bit do not have effective user <small>ID</small> privileges while being traced.</p>
<p>A traced process runs more slowly than a non-traced one. The performance impact can be mitigated by using the <b>--seccomp-bpf</b> option.</p>
<p>When tracing a <i>command</i>, its descendant processes may be left running after <b>strace</b> is terminated by an interrupt signal (such as CTRL-C<b>).</b> This can be prevented by using the <b>--kill-on-exit</b> option, or by using <b>--seccomp-bpf</b> option in a way that implies <b>--kill-on-exit</b>.</p>
<p>A traced process can use the <b>CLONE_UNTRACED</b> flag with the <b>clone</b> system call to create a child process that is not traced by strace. This breaks a guarantee of the <b>--seccomp-bpf</b> option, as this untraced child may be left with an active seccomp filter after strace terminates.</p> <h2>HISTORY</h2>
<p>The original <b>strace</b> was written by Paul Kranenburg for SunOS and was inspired by its <b>trace</b> utility. The SunOS version of <b>strace</b> was ported to Linux and enhanced by Branko Lankester, who also wrote the Linux kernel support. Even though Paul released <b>strace</b> 2.5 in 1992, Branko's work was based on Paul's <b>strace</b> 1.5 release from 1991.</p>
<p>In 1993, Rick Sladkey took on the project. He merged <b>strace</b> 2.5 for SunOS with the second release of <b>strace</b> for Linux, added many features from SVR4's <b>truss</b>(1), and produced a version of <b>strace</b> that worked on both platforms. In 1994 Rick ported <b>strace</b> to SVR4 and Solaris and wrote the automatic configuration support. In 1995 he ported <b>strace</b> to Irix (and became tired of writing about himself in the third person).</p>
<p>Beginning with 1996, <b>strace</b> was maintained by Wichert Akkerman. During his tenure, <b>strace</b> development migrated to CVS; ports to FreeBSD and many architectures on Linux (including ARM, IA-64, MIPS, PA-RISC, PowerPC, s390, SPARC) were introduced.</p>
<p>In 2002, responsibility for <b>strace</b> maintenance was transferred to Roland McGrath. Since then, <b>strace</b> gained support for several new Linux architectures (AMD64, s390x, SuperH), bi-architecture support for some of them, and received numerous additions and improvements in system calls decoders on Linux; <b>strace</b> development migrated to <b>Git</b> during that period.</p>
<p>Since 2009, <b>strace</b> has been actively maintained by Dmitry Levin. During this period, <b>strace</b> has gained support for the AArch64, ARC, AVR32, Blackfin, C-SKY, LoongArch, Meta, Nios II, OpenRISC 1000, RISC-V, Tile/TileGx, and Xtensa architectures. In 2012, unmaintained and apparently broken support for non-Linux operating systems was removed. Also, in 2012 <b>strace</b> gained support for path tracing and file descriptor path decoding. In 2014, support for stack trace printing was added. In 2016, system call tampering was implemented.</p>
<p>For the additional information, please refer to the <b>NEWS</b> file and <b>strace</b> repository commit log.</p> <h2>REPORTING BUGS</h2>
<p>Problems with <b>strace</b> should be reported to the <a href="mailto:strace-devel@lists.strace.io"><b>strace</b> mailing list</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-strace-log-merge/">strace-log-merge</a></b>(1), <b><a href="/docs/linux/man/1-ltrace/">ltrace</a></b>(1), <b><a href="/docs/linux/man/1-perf-trace/">perf-trace</a></b>(1), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b><a href="/docs/linux/man/1-time/">time</a></b>(1), <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
<p><a href="https://strace.io/"><b>strace</b> Home Page</a></p> <h2>AUTHORS</h2>
<p>The complete list of <b>strace</b> contributors can be found in the <b>CREDITS</b> file.</p>
