---

title: "ioperm(2)"
name: "ioperm"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioperm/"
description: "ioperm – set port input/output permissions"
---

<p>ioperm – set port input/output permissions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/io.h&gt;
int ioperm(unsigned long from, unsigned long num, int turn_on);</code></pre><h2>DESCRIPTION</h2>
<p><b>ioperm</b>() sets the port access permission bits for the calling thread for <i>num</i> bits starting from port address <i>from</i>. If <i>turn_on</i> is nonzero, then permission for the specified bits is enabled; otherwise it is disabled. If <i>turn_on</i> is nonzero, the calling thread must be privileged (<b>CAP_SYS_RAWIO</b>).</p>
<p>Before Linux 2.6.8, only the first 0x3ff I/O ports could be specified in this manner. For more ports, the <b><a href="/docs/linux/man/2-iopl/">iopl</a></b>(2) system call had to be used (with a <i>level</i> argument of 3). Since Linux 2.6.8, 65,536 I/O ports can be specified.</p>
<p>Permissions are inherited by the child created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) (but see HISTORY). Permissions are preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2); this is useful for giving port access permissions to unprivileged programs.</p>
<p>This call is mostly for the i386 architecture. On many other architectures it does not exist or will always return an error.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid values for <i>from</i> or <i>num</i>.</dd> 
<dt><b>EIO</b></dt> 
<dd>(on PowerPC) This call is not supported.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling thread has insufficient privilege.</dd>
</dl> <h2>VERSIONS</h2>
<p>glibc has an <b>ioperm</b>() prototype both in <i>&lt;sys/io.h&gt;</i> and in <i>&lt;sys/perm.h&gt;</i>. Avoid the latter, it is available on i386 only.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Before Linux 2.4, permissions were not inherited by a child created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p> <h2>NOTES</h2>
<p>The <i>/proc/ioports</i> file shows the I/O ports that are currently allocated on the system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-iopl/">iopl</a></b>(2), <b><a href="/docs/linux/man/2-outb/">outb</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
