---
title: "mprotect(3)"
name: "mprotect"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mprotect/"
description: "mprotect – set protection of memory mapping"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mprotect – set protection of memory mapping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mprotect(void *addr, size_t len, int prot);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mprotect</i>() function shall change the access protections to be that specified by <i>prot</i> for those whole pages containing any part of the address space of the process starting at address <i>addr</i> and continuing for <i>len</i> bytes. The parameter <i>prot</i> determines whether read, write, execute, or some combination of accesses are permitted to the data being mapped. The <i>prot</i> argument should be either PROT_NONE or the bitwise-inclusive OR of one or more of PROT_READ, PROT_WRITE, and PROT_EXEC.</p>
<p>If an implementation cannot support the combination of access types specified by <i>prot</i>, the call to <i>mprotect</i>() shall fail.</p>
<p>An implementation may permit accesses other than those specified by <i>prot</i>; however, no implementation shall permit a write to succeed where PROT_WRITE has not been set or shall permit any access where PROT_NONE alone has been set. Implementations shall support at least the following values of <i>prot</i>: PROT_NONE, PROT_READ, PROT_WRITE, and the bitwise-inclusive OR of PROT_READ and PROT_WRITE. If PROT_WRITE is specified, the application shall ensure that it has opened the mapped objects in the specified address range with write permission, unless MAP_PRIVATE was specified in the original mapping, regardless of whether the file descriptors used to map the objects have since been closed.</p>
<p>The implementation may require that <i>addr</i> be a multiple of the page size as returned by <i>sysconf</i>().</p>
<p>The behavior of this function is unspecified if the mapping was not established by a call to <i>mmap</i>().</p>
<p>When <i>mprotect</i>() fails for reasons other than <b>[EINVAL]</b>, the protections on some of the pages in the range [<i>addr</i>,<i>addr</i>+<i>len</i>) may have been changed.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>mprotect</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>mprotect</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The <i>prot</i> argument specifies a protection that violates the access permission the process has to the underlying memory object.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The <i>prot</i> argument specifies PROT_WRITE over a MAP_PRIVATE mapping and there are insufficient memory resources to reserve for locking the private page.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Addresses in the range [<i>addr</i>,<i>addr</i>+<i>len</i>) are invalid for the address space of a process, or specify one or more pages which are not mapped.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The <i>prot</i> argument specifies PROT_WRITE on a MAP_PRIVATE mapping, and it would require more space than the system is able to supply for locking the private pages, if required.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The implementation does not support the combination of accesses requested in the <i>prot</i> argument.</dd>
</dl>
<p>The <i>mprotect</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>addr</i> argument is not a multiple of the page size as returned by <i>sysconf</i>().</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Most implementations require that <i>addr</i> is a multiple of the page size as returned by <i>sysconf</i>().</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mmap</i>()</i>, <i><i>sysconf</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
