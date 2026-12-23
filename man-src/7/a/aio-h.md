---
title: "aio.h(7)"
name: "aio-h"
section: "7"
letter: "a"
url: "/docs/linux/man/7-aio-h/"
description: "aio.h – asynchronous input and output"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>aio.h – asynchronous input and output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;aio.h&gt;</i> header shall define the <b>aiocb</b> structure, which shall include at least the following members:</p>
 <pre>int             aio_fildes     File descriptor.
off_t           aio_offset     File offset.
volatile void  *aio_buf        Location of buffer.
size_t          aio_nbytes     Length of transfer.
int             aio_reqprio    Request priority offset.
struct sigevent aio_sigevent   Signal number and value.
int             aio_lio_opcode Operation to be performed.</pre> <p>The <i>&lt;aio.h&gt;</i> header shall define the <b>off_t</b>, <b>pthread_attr_t</b>, <b>size_t</b>, and <b>ssize_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;aio.h&gt;</i> header shall define the <b>struct timespec</b> structure as described in <i>&lt;time.h&gt;</i>.</p>
<p>The <i>&lt;aio.h&gt;</i> header shall define the <b>sigevent</b> structure and <b>sigval</b> union as described in <i><b>&lt;signal.h&gt;</b></i>.</p>
<p>The <i>&lt;aio.h&gt;</i> header shall define the following symbolic constants:</p>
<dl> 
<dt>AIO_ALLDONE</dt> 
<dd>A return value indicating that none of the requested operations could be canceled since they are already complete.</dd> 
<dt>AIO_CANCELED</dt> 
<dd>A return value indicating that all requested operations have been canceled.</dd> 
<dt>AIO_NOTCANCELED</dt> 
<dd>A return value indicating that some of the requested operations could not be canceled since they are in progress.</dd> 
<dt>LIO_NOP</dt> 
<dd>A <i>lio_listio</i>() element operation option indicating that no transfer is requested.</dd> 
<dt>LIO_NOWAIT</dt> 
<dd>A <i>lio_listio</i>() synchronization operation indicating that the calling thread is to continue execution while the <i>lio_listio</i>() operation is being performed, and no notification is given when the operation is complete.</dd> 
<dt>LIO_READ</dt> 
<dd>A <i>lio_listio</i>() element operation option requesting a read.</dd> 
<dt>LIO_WAIT</dt> 
<dd>A <i>lio_listio</i>() synchronization operation indicating that the calling thread is to suspend until the <i>lio_listio</i>() operation is complete.</dd> 
<dt>LIO_WRITE</dt> 
<dd>A <i>lio_listio</i>() element operation option requesting a write.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int      aio_cancel(int, struct aiocb *);
int      aio_error(const struct aiocb *);
int      aio_fsync(int, struct aiocb *);
int      aio_read(struct aiocb *);
ssize_t  aio_return(struct aiocb *);
int      aio_suspend(const struct aiocb *const [], int,
             const struct timespec *);
int      aio_write(struct aiocb *);
int      lio_listio(int, struct aiocb *restrict const [restrict], int,
             struct sigevent *restrict);</pre> <p>Inclusion of the <i>&lt;aio.h&gt;</i> header may make visible symbols defined in the headers <i>&lt;fcntl.h&gt;</i>, <i>&lt;signal.h&gt;</i>, and <i>&lt;time.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>aio_cancel</i>()</i>, <i><i>aio_error</i>()</i>, <i><i>aio_fsync</i>()</i>, <i><i>aio_read</i>()</i>, <i><i>aio_return</i>()</i>, <i><i>aio_suspend</i>()</i>, <i><i>aio_write</i>()</i>, <i><i>fsync</i>()</i>, <i><i>lio_listio</i>()</i>, <i><i>lseek</i>()</i>, <i><i>read</i>()</i>, <i><i>write</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
