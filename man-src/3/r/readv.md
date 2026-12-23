---
title: "readv(3)"
name: "readv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readv/"
description: "readv – read a vector"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>readv – read a vector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt;
ssize_t readv(int fildes, const struct iovec *iov, int iovcnt);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>readv</i>() function shall be equivalent to <i>read</i>(), except as described below. The <i>readv</i>() function shall place the input data into the <i>iovcnt</i> buffers specified by the members of the <i>iov</i> array: <i>iov</i>[0], <i>iov</i>[1], ..., <i>iov</i>[<i>iovcnt</i>-1]. The <i>iovcnt</i> argument is valid if greater than 0 and less than or equal to {IOV_MAX}.</p>
<p>Each <i>iovec</i> entry specifies the base address and length of an area in memory where data should be placed. The <i>readv</i>() function shall always fill an area completely before proceeding to the next.</p>
<p>Upon successful completion, <i>readv</i>() shall mark for update the last data access timestamp of the file.</p> <h2>RETURN VALUE</h2>
<p>Refer to <i><i>read</i>()</i>.</p> <h2>ERRORS</h2>
<p>Refer to <i><i>read</i>()</i>.</p>
<p>In addition, the <i>readv</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The sum of the <i>iov_len</i> values in the <i>iov</i> array overflowed an <b>ssize_t</b>.</dd>
</dl>
<p>The <i>readv</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>iovcnt</i> argument was less than or equal to 0, or greater than {IOV_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Reading Data into an Array</h3>
<p>The following example reads data from the file associated with the file descriptor <i>fd</i> into the buffers specified by members of the <i>iov</i> array.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/uio.h&gt;
#include &lt;unistd.h&gt;
...
ssize_t bytes_read;
int fd;
char buf0[20];
char buf1[30];
char buf2[40];
int iovcnt;
struct iovec iov[3];</pre>
<pre>iov[0].iov_base = buf0;
iov[0].iov_len = sizeof(buf0);
iov[1].iov_base = buf1;
iov[1].iov_len = sizeof(buf1);
iov[2].iov_base = buf2;
iov[2].iov_len = sizeof(buf2);
...
iovcnt = sizeof(iov) / sizeof(struct iovec);</pre>
<pre>bytes_read = readv(fd, iov, iovcnt);
...</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Refer to <i><i>read</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>read</i>()</i>, <i><i>writev</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_uio.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
