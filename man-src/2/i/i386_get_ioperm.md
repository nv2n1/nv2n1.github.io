---
title: "i386_get_ioperm(2)"
name: "i386_get_ioperm"
section: "2"
letter: "i"
url: "/docs/linux/man/2-i386_get_ioperm/"
description: "i386_get_ioperm, i386_set_ioperm – manage per-process access to the i386 I/O port space"
---

<p><code>i386_get_ioperm</code>, <code>i386_set_ioperm</code> – manage per-process access to the i386 I/O port space</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;machine/sysarch.h&gt;
int
i386_get_ioperm(unsigned int start, unsigned int *length, int *enable);
int
i386_set_ioperm(unsigned int start, unsigned int length, int enable);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>i386_get_ioperm</code>() system call will return the permission for the process' I/O port space in the <var>*enable</var> argument. The port range starts at <var>start</var> and the number of contiguous entries will be returned in <var>*length</var>.</p>
<p>The <code>i386_set_ioperm</code>() system call will set access to a range of I/O ports described by the <var>start</var> and <var>length</var> arguments to the state specified by the <var>enable</var> argument.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>i386_get_ioperm</code>() and <code>i386_set_ioperm</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid range was specified by the <var>start</var> or <var>length</var> arguments.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller of i386_set_ioperm was not the superuser.</dd>
</dl> <h2>SEE ALSO</h2>
<p>io(4)</p> <h2>AUTHORS</h2>
<p>This man page was written by Jonathan Lemon.</p>
