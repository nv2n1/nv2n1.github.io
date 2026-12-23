---
title: "munmap(3)"
name: "munmap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munmap/"
description: "munmap – unmap pages of memory"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>munmap – unmap pages of memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int munmap(void *addr, size_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>munmap</i>() function shall remove any mappings for those entire pages containing any part of the address space of the process starting at <i>addr</i> and continuing for <i>len</i> bytes. Further references to these pages shall result in the generation of a SIGSEGV signal to the process. If there are no mappings in the specified address range, then <i>munmap</i>() has no effect.</p>
<p>The implementation may require that <i>addr</i> be a multiple of the page size as returned by <i>sysconf</i>().</p>
<p>If a mapping to be removed was private, any modifications made in this address range shall be discarded.</p>
<p>Any memory locks (see <i><i>mlock</i>()</i> and <i><i>mlockall</i>()</i>) associated with this address range shall be removed, as if by an appropriate call to <i>munlock</i>().</p>
<p>If a mapping removed from a typed memory object causes the corresponding address range of the memory pool to be inaccessible by any process in the system except through allocatable mappings (that is, mappings of typed memory objects opened with the POSIX_TYPED_MEM_MAP_ALLOCATABLE flag), then that range of the memory pool shall become deallocated and may become available to satisfy future typed memory allocation requests.</p>
<p>A mapping removed from a typed memory object opened with the POSIX_TYPED_MEM_MAP_ALLOCATABLE flag shall not affect in any way the availability of that typed memory for allocation.</p>
<p>The behavior of this function is unspecified if the mapping was not established by a call to <i>mmap</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>munmap</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>munmap</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Addresses in the range [<i>addr</i>,<i>addr</i>+<i>len</i>) are outside the valid range for the address space of a process.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>len</i> argument is 0.</dd>
</dl>
<p>The <i>munmap</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>addr</i> argument is not a multiple of the page size as returned by <i>sysconf</i>().</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>munmap</i>() function corresponds to SVR4, just as the <i>mmap</i>() function does.</p>
<p>It is possible that an application has applied process memory locking to a region that contains shared memory. If this has occurred, the <i>munmap</i>() call ignores those locks and, if necessary, causes those locks to be removed.</p>
<p>Most implementations require that <i>addr</i> is a multiple of the page size as returned by <i>sysconf</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mlock</i>()</i>, <i><i>mlockall</i>()</i>, <i><i>mmap</i>()</i>, <i><i>posix_typed_mem_open</i>()</i>, <i><i>sysconf</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
