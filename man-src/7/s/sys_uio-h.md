---
title: "sys_uio.h(7)"
name: "sys_uio-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_uio-h/"
description: "sys/uio.h – definitions for vector I/O operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/uio.h – definitions for vector I/O operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/uio.h&gt;</i> header shall define the <b>iovec</b> structure, which shall include at least the following members:</p>
 <pre>void   *iov_base  Base address of a memory region for input or output.
size_t  iov_len   The size of the memory pointed to by <i>iov_base.</i></pre> <p>The <i>&lt;sys/uio.h&gt;</i> header uses the <b>iovec</b> structure for scatter/gather I/O.</p>
<p>The <i>&lt;sys/uio.h&gt;</i> header shall define the <b>ssize_t</b> and <b>size_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>ssize_t readv(int, const struct iovec *, int);
ssize_t writev(int, const struct iovec *, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The implementation can put a limit on the number of scatter/gather elements which can be processed in one call. The symbol {IOV_MAX} defined in <i>&lt;limits.h&gt;</i> should always be used to learn about the limits instead of assuming a fixed value.</p> <h2>RATIONALE</h2>
<p>Traditionally, the maximum number of scatter/gather elements the system can process in one call were described by the symbolic value {UIO_MAXIOV}. In IEEE Std 1003.1‐2001 this value is replaced by the constant {IOV_MAX} which can be found in <i>&lt;limits.h&gt;</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;limits.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>read</i>()</i>, <i><i>readv</i>()</i>, <i><i>write</i>()</i>, <i><i>writev</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
