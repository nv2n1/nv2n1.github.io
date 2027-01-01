---
title: "thr_set_name(2)"
name: "thr_set_name"
section: "2"
letter: "t"
url: "/docs/linux/man/2-thr_set_name/"
description: "thr_set_name – set user-visible thread name"
---

<p><code>thr_set_name</code> – set user-visible thread name</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/thr.h&gt;
int
thr_set_name(long id, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>thr_set_name</code>() system call sets the user-visible name for the thread with the identifier <var>id</var> in the current process to the NUL-terminated string <var>name</var>. The name will be silently truncated to fit into a buffer of <code>MAXCOMLEN + 1</code> bytes. The thread name can be seen in the output of the <a href="/docs/linux/man/1-ps/">ps</a>(1) and <a href="/docs/linux/man/1-top/">top</a>(1) commands, in the kernel debuggers and kernel tracing facility outputs, and in userland debuggers and program core files, as notes.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>thr_set_name</code>() returns zero; otherwise, -1 is returned, and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>thr_set_name</code>() system call may return the following errors:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The memory pointed to by the <var>name</var> argument is not valid.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The thread with the identifier <var>id</var> does not exist in the current process.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), thr_exit(2), thr_kill(2), thr_kill2(2), thr_new(2), thr_self(2), _umtx_op(2), pthread_set_name_np(3), ddb(4), ktr(9)</p> <h2>STANDARDS</h2>
<p>The <code>thr_set_name</code>() system call is non-standard and is used by the 1:1 Threading Library (libthr, -lthr).</p>
