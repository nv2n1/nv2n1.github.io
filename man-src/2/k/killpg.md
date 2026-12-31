---

title: "killpg(2)"
name: "killpg"
section: "2"
letter: "k"
url: "/docs/linux/man/2-killpg/"
description: "killpg – send signal to a process group"
---

<p><code>killpg</code> – send signal to a process group</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;signal.h&gt;
int
killpg(pid_t pgrp, int sig);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>killpg</code>() function sends the signal <var>sig</var> to the process group <var>pgrp</var>. See <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2) for a list of signals. If <var>pgrp</var> is 0, <code>killpg</code>() sends the signal to the sending process's process group.</p>
<p>The sending process must be able to <code>kill</code>() at least one process in the receiving process group.</p> <h2>RETURN VALUES</h2>
<p>The <code>killpg</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>killpg</code>() function will fail and no signal will be sent if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>sig</var> argument is not a valid signal number.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>No process can be found in the process group specified by <var>pgrp</var>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd><code>kill</code>() returns EPERM for all processes in the process group.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getpgrp/">getpgrp</a>(2), <a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>killpg</code>() function appeared in 4.0BSD.</p>
