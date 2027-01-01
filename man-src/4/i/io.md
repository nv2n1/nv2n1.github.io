---
title: "io(4)"
name: "io"
section: "4"
letter: "i"
url: "/docs/linux/man/4-io/"
description: "io – I/O privilege file"
---

<p><code>io</code> – I/O privilege file</p> <h2>SYNOPSIS</h2>
<p>device io</p><pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;dev/io/iodev.h&gt;
#include &lt;machine/iodev.h&gt;
struct iodev_pio_req {
	u_int access;
	u_int port;
	u_int width;
	u_int val;
};</code></pre><h2>DESCRIPTION</h2>
<p>The special file /dev/io is a controlled security hole that allows a process to gain I/O privileges (which are normally reserved for kernel-internal code). This can be useful in order to write userland programs that handle some hardware directly.</p>
<p>The usual operations on the device are to open it via the <a href="/docs/linux/man/2-open/">open</a>(2) interface and to send I/O requests to the file descriptor using the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) syscall.</p>
<p>The <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests available for /dev/io are mostly platform dependent, but there are also some in common between all of them. The <code>IODEV_PIO</code> is used by all the architectures in order to request that an I/O operation be performed. It takes a 'struct iodev_pio_req' argument that must be previously setup.</p>
<p>The <var>access</var> member specifies the type of operation requested. It may be:</p>
<dl> 
<dt><code>IODEV_PIO_READ</code></dt> 
<dd>The operation is an &quot;in&quot; type. A value will be read from the specified port (retrieved from the <var>port</var> member) and the result will be stored in the <var>val</var> member.</dd> 
<dt><code>IODEV_PIO_WRITE</code></dt> 
<dd>The operation is a &quot;out&quot; type. The value will be fetched from the <var>val</var> member and will be written out to the specified port (defined as the <var>port</var> member).</dd>
</dl>
<p>Finally, the <var>width</var> member specifies the size of the operand to be read/written, expressed in bytes.</p>
<p>In addition to any file access permissions on /dev/io, the kernel enforces that only the super-user may open this device.</p> <h2>LEGACY</h2>
<p>The /dev/io interface used to be very i386 specific and worked differently. The initial implementation simply raised the <i>IOPL</i> of the current thread when <a href="/docs/linux/man/2-open/">open</a>(2) was called on the device. This behaviour is retained in the current implementation as legacy support for both i386 and amd64 architectures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2), <a href="/docs/linux/man/2-i386_get_ioperm/">i386_get_ioperm</a>(2), <a href="/docs/linux/man/2-i386_set_ioperm/">i386_set_ioperm</a>(2), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/4-mem/">mem</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>io</code> file appeared in FreeBSD 1.0.</p>
