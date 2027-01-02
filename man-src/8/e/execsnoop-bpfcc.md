---
title: "execsnoop-bpfcc(8)"
name: "execsnoop-bpfcc"
section: "8"
letter: "e"
url: "/docs/linux/man/8-execsnoop-bpfcc/"
description: "execsnoop – Trace new processes via exec() syscalls. Uses Linux eBPF/bcc."
---

<p>execsnoop – Trace new processes via exec() syscalls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>execsnoop [-h] [-T] [-t] [-x] [--cgroupmap CGROUPMAP] [--mntnsmap MAPPATH] [-u USER] [-q] [-n NAME] [-l LINE] [-U] [--max-args MAX_ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>execsnoop traces new processes, showing the filename executed and argument list.</p>
<p>It works by traces the execve() system call (commonly used exec() variant). This catches new processes that follow the fork-&gt;exec sequence, as well as processes that re-exec() themselves. Some applications fork() but do not exec(), eg, for worker processes, which won't be included in the execsnoop output.</p>
<p>This works by tracing the kernel sys_execve() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a time column (HH:MM:SS).</dd> 
<dt>-U</dt> 
<dd>Include UID column.</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-u USER</dt> 
<dd>Filter by UID (or username)</dd> 
<dt>-x</dt> 
<dd>Include failed exec()s</dd> 
<dt>-q</dt> 
<dd>Add &quot;quotemarks&quot; around arguments. Escape quotemarks in arguments with a backslash. For tracing empty arguments or arguments that contain whitespace.</dd> 
<dt>-n NAME</dt> 
<dd>Only print command lines matching this name (regex)</dd> 
<dt>-l LINE</dt> 
<dd>Only print commands where arg contains this line (regex)</dd> 
<dt>--max-args MAXARGS</dt> 
<dd>Maximum number of arguments parsed and displayed, defaults to 20</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in this BPF map only (filtered in-kernel).</dd> 
<dt>-P PPID</dt> 
<dd>Trace this parent PID only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all exec() syscalls:</dt> 
<dd># <b>execsnoop</b></dd> 
<dt>Trace all exec() syscalls, and include timestamps:</dt> 
<dd># <b>execsnoop -t</b></dd> 
<dt>Display process UID:</dt> 
<dd># <b>execsnoop -U</b></dd> 
<dt>Trace only UID 1000:</dt> 
<dd># <b>execsnoop -u 1000</b></dd> 
<dt>Trace only processes launched by root and display UID column:</dt> 
<dd># <b>execsnoop -Uu root</b></dd> 
<dt>Include failed exec()s:</dt> 
<dd># <b>execsnoop -x</b></dd> 
<dt>Put quotemarks around arguments.</dt> 
<dd># <b>execsnoop -q</b></dd> 
<dt>Only trace exec()s where the filename contains &quot;mount&quot;:</dt> 
<dd># <b>execsnoop -n mount</b></dd> 
<dt>Only trace exec()s where argument's line contains &quot;testpkg&quot;:</dt> 
<dd># <b>execsnoop -l testpkg</b></dd> 
<dt>Trace a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>execsnoop --cgroupmap /sys/fs/bpf/test01</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of exec() return, in HH:MM:SS format.</dd> 
<dt>TIME(s)</dt> 
<dd>Time of exec() return, in seconds.</dd> 
<dt>UID</dt> 
<dd>User ID</dd> 
<dt>PCOMM</dt> 
<dd>Parent process/command name.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>PPID</dt> 
<dd>Parent process ID</dd> 
<dt>RET</dt> 
<dd>Return value of exec(). 0 == successs. Failures are only shown when using the -x option.</dd> 
<dt>ARGS</dt> 
<dd>Filename for the exec(), followed be up to 19 arguments. An ellipsis &quot;...&quot; is shown if the argument list is known to be truncated.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel execve function and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of exec()s, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>opensnoop(1)</p>
