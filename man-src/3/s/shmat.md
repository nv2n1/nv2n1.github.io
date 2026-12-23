---
title: "shmat(3)"
name: "shmat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shmat/"
description: "shmat – XSI shared memory attach operation"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>shmat – XSI shared memory attach operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
void *shmat(int shmid, const void *shmaddr, int shmflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>shmat</i>() function operates on XSI shared memory (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>shmat</i>() function attaches the shared memory segment associated with the shared memory identifier specified by <i>shmid</i> to the address space of the calling process. The segment is attached at the address specified by one of the following criteria:</p>
<dl> 
<dt> *</dt> 
<dd>If <i>shmaddr</i> is a null pointer, the segment is attached at the first available address as selected by the system.</dd> 
<dt> *</dt> 
<dd>If <i>shmaddr</i> is not a null pointer and (<i>shmflg</i> &amp;SHM_RND) is non-zero, the segment is attached at the address given by (<i>shmaddr</i> -((<i>uintptr_t</i>)<i>shmaddr</i> %SHMLBA)). The character <b>'%'</b> is the C-language remainder operator.</dd> 
<dt> *</dt> 
<dd>If <i>shmaddr</i> is not a null pointer and (<i>shmflg</i> &amp;SHM_RND) is 0, the segment is attached at the address given by <i>shmaddr</i>.</dd> 
<dt> *</dt> 
<dd>The segment is attached for reading if (<i>shmflg</i> &amp;SHM_RDONLY) is non-zero and the calling process has read permission; otherwise, if it is 0 and the calling process has read and write permission, the segment is attached for reading and writing.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>shmat</i>() shall increment the value of <i>shm_nattch</i> in the data structure associated with the shared memory ID of the attached shared memory segment and return the segment's start address. Also, the <i>shm_atime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</p>
<p>Otherwise, the shared memory segment shall not be attached, <i>shmat</i>() shall return (<b>void *</b>)-1, and <i>errno</i> shall be set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>shmat</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Operation permission is denied to the calling process; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>shmid</i> is not a valid shared memory identifier, the <i>shmaddr</i> is not a null pointer, and the value of (<i>shmaddr</i> -((<i>uintptr_t</i>)<i>shmaddr</i> %SHMLBA)) is an illegal address for attaching shared memory; or the <i>shmaddr</i> is not a null pointer, (<i>shmflg</i> &amp;SHM_RND) is 0, and the value of <i>shmaddr</i> is an illegal address for attaching shared memory.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The number of shared memory segments attached to the calling process would exceed the system-imposed limit.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The available data space is not large enough to accommodate the shared memory segment.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>exec</i></i>, <i><i>exit</i>()</i>, <i><i>fork</i>()</i>, <i><i>shmctl</i>()</i>, <i><i>shmdt</i>()</i>, <i><i>shmget</i>()</i>, <i><i>shm_open</i>()</i>, <i><i>shm_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>, <i><b>&lt;sys_shm.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
