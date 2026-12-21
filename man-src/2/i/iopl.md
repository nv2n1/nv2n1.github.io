---

title: "iopl(2)"
name: "iopl"
section: "2"
letter: "i"
url: "/docs/linux/man/2-iopl/"
description: "iopl – change I/O privilege level"
---

<p>iopl – change I/O privilege level</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/io.h&gt;
[[deprecated]] int iopl(int level);</code></pre><h2>DESCRIPTION</h2>
<p><b>iopl</b>() changes the I/O privilege level of the calling thread, as specified by the two least significant bits in <i>level</i>.</p>
<p>The I/O privilege level for a normal thread is 0. Permissions are inherited from parents to children.</p>
<p>This call is deprecated, is significantly slower than <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2), and is only provided for older X servers which require access to all 65536 I/O ports. It is mostly for the i386 architecture. On many other architectures it does not exist or will always return an error.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>level</i> is greater than 3.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>This call is unimplemented.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling thread has insufficient privilege to call <b>iopl</b>(); the <b>CAP_SYS_RAWIO</b> capability is required to raise the I/O privilege level above its current value.</dd>
</dl> <h2>VERSIONS</h2>
<p>glibc2 has a prototype both in <i>&lt;sys/io.h&gt;</i> and in <i>&lt;sys/perm.h&gt;</i>. Avoid the latter, it is available on i386 only.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Prior to Linux 5.5 <b>iopl</b>() allowed the thread to disable interrupts while running at a higher I/O privilege level. This will probably crash the system, and is not recommended.</p>
<p>Prior to Linux 3.7, on some architectures (such as i386), permissions <i>were</i> inherited by the child produced by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and were preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). This behavior was inadvertently changed in Linux 3.7, and won't be reinstated.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2), <b><a href="/docs/linux/man/2-outb/">outb</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
