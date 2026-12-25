---
title: "F_GETPIPE_SZ(2)"
name: "f_getpipe_sz"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_getpipe_sz/"
description: "F_GETPIPE_SZ, F_SETPIPE_SZ – get/set the capacity of a pipe"
---

<p>F_GETPIPE_SZ, F_SETPIPE_SZ – get/set the capacity of a pipe</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;fcntl.h&gt;
int fcntl(int fd, F_SETPIPE_SZ, int arg);
int fcntl(int fd, F_GETPIPE_SZ);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>F_SETPIPE_SZ</b></dt> 
<dd>Change the capacity of the pipe referred to by <i>fd</i> to be at least <i>arg</i> bytes. An unprivileged process can adjust the pipe capacity to any value between the system page size and the limit defined in <i>/proc/sys/fs/pipe-max-size</i> (see <b><a href="/docs/linux/man/5-proc_sys_fs/">proc_sys_fs</a></b>(5)). Attempts to set the pipe capacity below the page size are silently rounded up to the page size. Attempts by an unprivileged process to set the pipe capacity above the limit in <i>/proc/sys/fs/pipe-max-size</i> yield the error <b>EPERM</b>; a privileged process (<b>CAP_SYS_RESOURCE</b>) can override the limit.</dd>
<dd>When allocating the buffer for the pipe, the kernel may use a capacity larger than <i>arg</i>, if that is convenient for the implementation. (In the current implementation, the allocation is the next higher power-of-two page-size multiple of the requested size.) The actual capacity (in bytes) that is set is returned as the function result.</dd> 
 
<dd>Attempting to set the pipe capacity smaller than the amount of buffer space currently used to store data produces the error <b>EBUSY</b>.</dd> 
 
<dd>Note that because of the way the pages of the pipe buffer are employed when data is written to the pipe, the number of bytes that can be written may be less than the nominal size, depending on the size of the writes.</dd></dl>
<dl> 
<dt><b>F_GETPIPE_SZ</b></dt> 
<dd>Return (as the function result) the capacity of the pipe referred to by <i>fd</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The pipe capacity.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd><i>op</i> is <b>F_SETPIPE_SZ</b> and the new pipe capacity specified in <i>arg</i> is smaller than the amount of buffer space currently used to store data in the pipe.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>op</i> is <b>F_SETPIPE_SZ</b> and the soft or hard user pipe limit has been reached; see <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.35.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
