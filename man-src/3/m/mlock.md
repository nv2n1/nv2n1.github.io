---
title: "mlock(3)"
name: "mlock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlock/"
description: "mlock, munlock – lock or unlock a range of process address space (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mlock, munlock – lock or unlock a range of process address space (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mlock(const void *addr, size_t len);
int munlock(const void *addr, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mlock</i>() function shall cause those whole pages containing any part of the address space of the process starting at address <i>addr</i> and continuing for <i>len</i> bytes to be memory-resident until unlocked or until the process exits or <i>exec</i>s another process image. The implementation may require that <i>addr</i> be a multiple of {PAGESIZE}.</p>
<p>The <i>munlock</i>() function shall unlock those whole pages containing any part of the address space of the process starting at address <i>addr</i> and continuing for <i>len</i> bytes, regardless of how many times <i>mlock</i>() has been called by the process for any of the pages in the specified range. The implementation may require that <i>addr</i> be a multiple of {PAGESIZE}.</p>
<p>If any of the pages in the range specified to a call to <i>munlock</i>() are also mapped into the address spaces of other processes, any locks established on those pages by another process are unaffected by the call of this process to <i>munlock</i>(). If any of the pages in the range specified by a call to <i>munlock</i>() are also mapped into other portions of the address space of the calling process outside the range specified, any locks established on those pages via the other mappings are also unaffected by this call.</p>
<p>Upon successful return from <i>mlock</i>(), pages in the specified range shall be locked and memory-resident. Upon successful return from <i>munlock</i>(), pages in the specified range shall be unlocked with respect to the address space of the process. Memory residency of unlocked pages is unspecified.</p>
<p>Appropriate privileges are required to lock process memory with <i>mlock</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>mlock</i>() and <i>munlock</i>() functions shall return a value of zero. Otherwise, no change is made to any locks in the address space of the process, and the function shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>mlock</i>() and <i>munlock</i>() functions shall fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Some or all of the address range specified by the <i>addr</i> and <i>len</i> arguments does not correspond to valid mapped pages in the address space of the process.</dd>
</dl>
<p>The <i>mlock</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Some or all of the memory identified by the operation could not be locked when the call was made.</dd>
</dl>
<p>The <i>mlock</i>() and <i>munlock</i>() functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>addr</i> argument is not a multiple of {PAGESIZE}.</dd>
</dl>
<p>The <i>mlock</i>() function may fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Locking the pages mapped by the specified range would exceed an implementation-defined limit on the amount of memory that the process may lock.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have appropriate privileges to perform the requested operation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>exit</i>()</i>, <i><i>fork</i>()</i>, <i><i>mlockall</i>()</i>, <i><i>munmap</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
