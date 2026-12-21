---

title: "s390_runtime_instr(2)"
name: "s390_runtime_instr"
section: "2"
letter: "s"
url: "/docs/linux/man/2-s390_runtime_instr/"
description: "s390_runtime_instr – enable/disable s390 CPU run-time instrumentation"
---

<p>s390_runtime_instr – enable/disable s390 CPU run-time instrumentation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/runtime_instr.h&gt; /* Definition of S390_* constants */
#include &lt;sys/syscall.h&gt;       /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_s390_runtime_instr, int command, int signum);</code></pre><p>Note: glibc provides no wrapper for s390_runtime_instr(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>s390_runtime_instr</b>() system call starts or stops CPU run-time instrumentation for the calling thread.</p>
<p>The <i>command</i> argument controls whether run-time instrumentation is started (<b>S390_RUNTIME_INSTR_START</b>, 1) or stopped (<b>S390_RUNTIME_INSTR_STOP</b>, 2) for the calling thread.</p>
<p>The <i>signum</i> argument specifies the number of a real-time signal. This argument was used to specify a signal number that should be delivered to the thread if the run-time instrumentation buffer was full or if the run-time-instrumentation-halted interrupt had occurred. This feature was never used, and in Linux 4.4 support for this feature was removed; thus, in current kernels, this argument is ignored.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>s390_runtime_instr</b>() returns 0 and enables the thread for run-time instrumentation by assigning the thread a default run-time instrumentation control block. The caller can then read and modify the control block and start the run-time instrumentation. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>command</i> is not a valid command.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>signum</i> is not a real-time signal number. From Linux 4.4 onwards, the <i>signum</i> argument has no effect, so that an invalid signal number will not result in an error.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocating memory for the run-time instrumentation control block failed.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The run-time instrumentation facility is not available.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on s390.</p> <h2>HISTORY</h2>
<p>Linux 3.7. System z EC12.</p> <h2>NOTES</h2>
<p>The <i>asm/runtime_instr.h</i> header file is available since Linux 4.16.</p>
<p>Starting with Linux 4.4, support for signalling was removed, as was the check whether <i>signum</i> is a valid real-time signal. For backwards compatibility with older kernels, it is recommended to pass a valid real-time signal number in <i>signum</i> and install a handler for that signal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
