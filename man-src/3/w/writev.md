---
title: "writev(3)"
name: "writev"
section: "3"
letter: "w"
url: "/docs/linux/man/3-writev/"
description: "writev – write a vector"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>writev – write a vector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt;
ssize_t writev(int fildes, const struct iovec *iov, int iovcnt);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>writev</i>() function shall be equivalent to <i>write</i>(), except as described below. The <i>writev</i>() function shall gather output data from the <i>iovcnt</i> buffers specified by the members of the <i>iov</i> array: <i>iov</i>[0], <i>iov</i>[1], ..., <i>iov</i>[<i>iovcnt</i>-1]. The <i>iovcnt</i> argument is valid if greater than 0 and less than or equal to {IOV_MAX}, as defined in <i>&lt;limits.h&gt;</i>.</p>
<p>Each <i>iovec</i> entry specifies the base address and length of an area in memory from which data should be written. The <i>writev</i>() function shall always write a complete area before proceeding to the next.</p>
<p>If <i>fildes</i> refers to a regular file and all of the <i>iov_len</i> members in the array pointed to by <i>iov</i> are 0, <i>writev</i>() shall return 0 and have no other effect. For other file types, the behavior is unspecified.</p>
<p>If the sum of the <i>iov_len</i> values is greater than {SSIZE_MAX}, the operation shall fail and no data shall be transferred.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>writev</i>() shall return the number of bytes actually written. Otherwise, it shall return a value of -1, the file-pointer shall remain unchanged, and <i>errno</i> shall be set to indicate an error.</p> <h2>ERRORS</h2>
<p>Refer to <i><i>write</i>()</i>.</p>
<p>In addition, the <i>writev</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The sum of the <i>iov_len</i> values in the <i>iov</i> array would overflow an <b>ssize_t</b>.</dd>
</dl>
<p>The <i>writev</i>() function may fail and set <i>errno</i> to:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>iovcnt</i> argument was less than or equal to 0, or greater than {IOV_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Writing Data from an Array</h3>
<p>The following example writes data from the buffers specified by members of the <i>iov</i> array to the file associated with the file descriptor <i>fd</i>.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/uio.h&gt;
#include &lt;unistd.h&gt;
...
ssize_t bytes_written;
int fd;
char *buf0 = &quot;short string\n&quot;;
char *buf1 = &quot;This is a longer string\n&quot;;
char *buf2 = &quot;This is the longest string in this example\n&quot;;
int iovcnt;
struct iovec iov[3];</pre>
<pre>iov[0].iov_base = buf0;
iov[0].iov_len = strlen(buf0);
iov[1].iov_base = buf1;
iov[1].iov_len = strlen(buf1);
iov[2].iov_base = buf2;
iov[2].iov_len = strlen(buf2);
...
iovcnt = sizeof(iov) / sizeof(struct iovec);</pre>
<pre>bytes_written = writev(fd, iov, iovcnt);
...</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Refer to <i><i>write</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>readv</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;limits.h&gt;</b></i>, <i><b>&lt;sys_uio.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
