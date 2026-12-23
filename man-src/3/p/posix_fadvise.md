---
title: "posix_fadvise(3)"
name: "posix_fadvise"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_fadvise/"
description: "posix_fadvise – file advisory information (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_fadvise – file advisory information (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int posix_fadvise(int fd, off_t offset, off_t len, int advice);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_fadvise</i>() function shall advise the implementation on the expected behavior of the application with respect to the data in the file associated with the open file descriptor, <i>fd</i>, starting at <i>offset</i> and continuing for <i>len</i> bytes. The specified range need not currently exist in the file. If <i>len</i> is zero, all data following <i>offset</i> is specified. The implementation may use this information to optimize handling of the specified data. The <i>posix_fadvise</i>() function shall have no effect on the semantics of other operations on the specified data, although it may affect the performance of other operations.</p>
<p>The advice to be applied to the data is specified by the <i>advice</i> parameter and may be one of the following values:</p>
<dl> 
<dt>POSIX_FADV_NORMAL</dt> 
<dd>Specifies that the application has no advice to give on its behavior with respect to the specified data. It is the default characteristic if no advice is given for an open file.</dd> 
<dt>POSIX_FADV_SEQUENTIAL</dt> 
<dd>Specifies that the application expects to access the specified data sequentially from lower offsets to higher offsets.</dd> 
<dt>POSIX_FADV_RANDOM</dt> 
<dd>Specifies that the application expects to access the specified data in a random order.</dd> 
<dt>POSIX_FADV_WILLNEED</dt> 
<dd>Specifies that the application expects to access the specified data in the near future.</dd> 
<dt>POSIX_FADV_DONTNEED</dt> 
<dd>Specifies that the application expects that it will not access the specified data in the near future.</dd> 
<dt>POSIX_FADV_NOREUSE</dt> 
<dd>Specifies that the application expects to access the specified data once and then not reuse it thereafter.</dd>
</dl>
<p>These values are defined in <i>&lt;fcntl.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>posix_fadvise</i>() shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>posix_fadvise</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>advice</i> is invalid, or the value of <i>len</i> is less than zero.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>The <i>fd</i> argument is associated with a pipe or FIFO.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>posix_fadvise</i>() function is part of the Advisory Information option and need not be provided on all implementations.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_madvise</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
