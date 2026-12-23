---
title: "mlockall(3)"
name: "mlockall"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlockall/"
description: "mlockall, munlockall – lock/unlock the address space of a process (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mlockall, munlockall – lock/unlock the address space of a process (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mlockall(int flags);
int munlockall(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mlockall</i>() function shall cause all of the pages mapped by the address space of a process to be memory-resident until unlocked or until the process exits or <i>exec</i>s another process image. The <i>flags</i> argument determines whether the pages to be locked are those currently mapped by the address space of the process, those that are mapped in the future, or both. The <i>flags</i> argument is constructed from the bitwise-inclusive OR of one or more of the following symbolic constants, defined in <i>&lt;sys/mman.h&gt;</i>:</p>
<dl> 
<dt>MCL_CURRENT</dt> 
<dd>Lock all of the pages currently mapped into the address space of the process.</dd> 
<dt>MCL_FUTURE</dt> 
<dd>Lock all of the pages that become mapped into the address space of the process in the future, when those mappings are established.</dd>
</dl>
<p>If MCL_FUTURE is specified, and the automatic locking of future mappings eventually causes the amount of locked memory to exceed the amount of available physical memory or any other implementation-defined limit, the behavior is implementation-defined. The manner in which the implementation informs the application of these situations is also implementation-defined.</p>
<p>The <i>munlockall</i>() function shall unlock all currently mapped pages of the address space of the process. Any pages that become mapped into the address space of the process after a call to <i>munlockall</i>() shall not be locked, unless there is an intervening call to <i>mlockall</i>() specifying MCL_FUTURE or a subsequent call to <i>mlockall</i>() specifying MCL_CURRENT. If pages mapped into the address space of the process are also mapped into the address spaces of other processes and are locked by those processes, the locks established by the other processes shall be unaffected by a call by this process to <i>munlockall</i>().</p>
<p>Upon successful return from the <i>mlockall</i>() function that specifies MCL_CURRENT, all currently mapped pages of the address space of the process shall be memory-resident and locked. Upon return from the <i>munlockall</i>() function, all currently mapped pages of the address space of the process shall be unlocked with respect to the address space of the process. The memory residency of unlocked pages is unspecified.</p>
<p>Appropriate privileges are required to lock process memory with <i>mlockall</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>mlockall</i>() function shall return a value of zero. Otherwise, no additional memory shall be locked, and the function shall return a value of -1 and set <i>errno</i> to indicate the error. The effect of failure of <i>mlockall</i>() on previously existing locks in the address space is unspecified.</p>
<p>If it is supported by the implementation, the <i>munlockall</i>() function shall always return a value of zero. Otherwise, the function shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>mlockall</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Some or all of the memory identified by the operation could not be locked when the call was made.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>flags</i> argument is zero, or includes unimplemented flags.</dd>
</dl>
<p>The <i>mlockall</i>() function may fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Locking all of the pages currently mapped into the address space of the process would exceed an implementation-defined limit on the amount of memory that the process may lock.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have appropriate privileges to perform the requested operation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>exit</i>()</i>, <i><i>fork</i>()</i>, <i><i>mlock</i>()</i>, <i><i>munmap</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
