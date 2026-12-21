---

title: "getunwind(2)"
name: "getunwind"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getunwind/"
description: "getunwind – copy the unwind data to caller's buffer"
---

<p>getunwind – copy the unwind data to caller's buffer</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/unwind.h&gt;
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]] long syscall(size_t buf_size;
                            SYS_getunwind, void buf[buf_size],
                            size_t buf_size);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note: this system call is obsolete.</i></p>
<p>The IA-64-specific <b>getunwind</b>() system call copies the kernel's call frame unwind data into the buffer pointed to by <i>buf</i> and returns the size of the unwind data; this data describes the gate page (kernel code that is mapped into user space).</p>
<p>The size of the buffer <i>buf</i> is specified in <i>buf_size</i>. The data is copied only if <i>buf_size</i> is greater than or equal to the size of the unwind data and <i>buf</i> is not NULL; otherwise, no data is copied, and the call succeeds, returning the size that would be needed to store the unwind data.</p>
<p>The first part of the unwind data contains an unwind table. The rest contains the associated unwind information, in no particular order. The unwind table contains entries of the following form:</p>

<pre>u64 start;      (64-bit address of start of function)
u64 end;        (64-bit address of end of function)
u64 info;       (BUF-relative offset to unwind info)
</pre><p>An entry whose <i>start</i> value is zero indicates the end of the table. For more information about the format, see the <i>IA-64 Software Conventions and Runtime Architecture</i> manual.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>getunwind</b>() returns the size of the unwind data. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>getunwind</b>() fails with the error <b>EFAULT</b> if the unwind info can't be stored in the space specified by <i>buf</i>.</p> <h2>STANDARDS</h2>
<p>Linux on IA-64.</p> <h2>HISTORY</h2>
<p>Linux 2.4.</p>
<p>This system call has been deprecated. The modern way to obtain the kernel's unwind data is via the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3)</p>
