---
title: "shmget(3)"
name: "shmget"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shmget/"
description: "shmget – get an XSI shared memory segment"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>shmget – get an XSI shared memory segment</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
int shmget(key_t key, size_t size, int shmflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>shmget</i>() function operates on XSI shared memory (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>shmget</i>() function shall return the shared memory identifier associated with <i>key</i>.</p>
<p>A shared memory identifier, associated data structure, and shared memory segment of at least <i>size</i> bytes (see <i>&lt;sys/shm.h&gt;</i>) are created for <i>key</i> if one of the following is true:</p>
<dl> 
<dt> *</dt> 
<dd>The argument <i>key</i> is equal to IPC_PRIVATE.</dd> 
<dt> *</dt> 
<dd>The argument <i>key</i> does not already have a shared memory identifier associated with it and (<i>shmflg</i> &amp;IPC_CREAT) is non-zero.</dd>
</dl>
<p>Upon creation, the data structure associated with the new shared memory identifier shall be initialized as follows:</p>
<dl> 
<dt> *</dt> 
<dd>The values of <i>shm_perm.cuid</i>, <i>shm_perm.uid</i>, <i>shm_perm.cgid</i>, and <i>shm_perm.gid</i> are set to the effective user ID and effective group ID, respectively, of the calling process.</dd> 
<dt> *</dt> 
<dd>The low-order nine bits of <i>shm_perm.mode</i> are set to the low-order nine bits of <i>shmflg</i>.</dd> 
<dt> *</dt> 
<dd>The value of <i>shm_segsz</i> is set to the value of <i>size</i>.</dd> 
<dt> *</dt> 
<dd>The values of <i>shm_lpid</i>, <i>shm_nattch</i>, <i>shm_atime</i>, and <i>shm_dtime</i> are set to 0.</dd> 
<dt> *</dt> 
<dd>The value of <i>shm_ctime</i> is set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</dd>
</dl>
<p>When the shared memory segment is created, it shall be initialized with all zero values.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>shmget</i>() shall return a non-negative integer, namely a shared memory identifier; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>shmget</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A shared memory identifier exists for <i>key</i> but operation permission as specified by the low-order nine bits of <i>shmflg</i> would not be granted; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>A shared memory identifier exists for the argument <i>key</i> but (<i>shmflg</i> &amp;IPC_CREAT) &amp;&amp;(<i>shmflg</i> &amp;IPC_EXCL) is non-zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A shared memory segment is to be created and the value of size is less than the system-imposed minimum or greater than the system-imposed maximum.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>No shared memory segment is to be created and a shared memory segment exists for <i>key</i> but the size of the segment associated with it is less than <i>size</i>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A shared memory identifier does not exist for the argument <i>key</i> and (<i>shmflg</i> &amp;IPC_CREAT) is 0.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>A shared memory identifier and associated shared memory segment are to be created, but the amount of available physical memory is not sufficient to fill the request.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>A shared memory identifier is to be created, but the system-imposed limit on the maximum number of allowed shared memory identifiers system-wide would be exceeded.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>ftok</i>()</i>, <i><i>shmat</i>()</i>, <i><i>shmctl</i>()</i>, <i><i>shmdt</i>()</i>, <i><i>shm_open</i>()</i>, <i><i>shm_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>, <i><b>&lt;sys_shm.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
