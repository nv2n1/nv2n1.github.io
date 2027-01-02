---
title: "pmemlog_appendv(3)"
name: "pmemlog_appendv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemlog_appendv/"
description: "pmemlog_append()(DEPRECATED), pmemlog_appendv()(DEPRECATED) – append bytes to the persistent memory resident log file"
---

<p><b>pmemlog_append</b>()(DEPRECATED), <b>pmemlog_appendv</b>()(DEPRECATED) - append bytes to the persistent memory resident log file</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemlog.h&gt;
int pmemlog_append(PMEMlogpool *plp, const void *buf, size_t count);
int pmemlog_appendv(PMEMlogpool *plp, const struct iovec *iov, int iovcnt);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemlog_append</b>() function appends <i>count</i> bytes from <i>buf</i> to the current write offset in the log memory pool <i>plp</i>. Calling this function is analogous to appending to a file. The append is atomic and cannot be torn by a program failure or system crash.</p>
<p>The <b>pmemlog_appendv</b>() function appends to the log memory pool <i>plp</i> from the scatter/gather list <i>iov</i> in a manner similar to <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2). The entire list of buffers is appended atomically, as if the buffers in <i>iov</i> were concatenated in order. The append is atomic and cannot be torn by a program failure or system crash.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemlog_append</b>() and <b>pmemlog_appendv</b>() return 0. On error, they return -1 and set <i>errno</i> appropriately.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b> The vector count <i>iovcnt</i> is less than zero.</p>
<p><b>ENOSPC</b> There is no room for the data in the log file.</p>
<p><b>EROFS</b> The log file is open in read-only mode.</p> <h2>NOTES</h2>
<p>Since <b>libpmemlog</b>(7) is designed as a low-latency code path, many of the checks routinely done by the operating system for <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2) are not practical in the library’s implementation of <b>pmemlog_appendv</b>(). No attempt is made to detect NULL or incorrect pointers, for example.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-writev/">writev</a></b>(2), <b>libpmemlog</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
