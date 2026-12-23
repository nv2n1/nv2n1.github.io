---
title: "semget(3)"
name: "semget"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semget/"
description: "semget – get set of XSI semaphores"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>semget – get set of XSI semaphores</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semget(key_t key, int nsems, int semflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>semget</i>() function operates on XSI semaphores (see the Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>semget</i>() function shall return the semaphore identifier associated with <i>key</i>.</p>
<p>A semaphore identifier with its associated <b>semid_ds</b> data structure and its associated set of <i>nsems</i> semaphores (see <i>&lt;sys/sem.h&gt;</i>) is created for <i>key</i> if one of the following is true:</p>
<dl> 
<dt> *</dt> 
<dd>The argument <i>key</i> is equal to IPC_PRIVATE.</dd> 
<dt> *</dt> 
<dd>The argument <i>key</i> does not already have a semaphore identifier associated with it and (<i>semflg</i> &amp;IPC_CREAT) is non-zero.</dd>
</dl>
<p>Upon creation, the <b>semid_ds</b> data structure associated with the new semaphore identifier is initialized as follows:</p>
<dl> 
<dt> *</dt> 
<dd>In the operation permissions structure <i>sem_perm.cuid</i>, <i>sem_perm.uid</i>, <i>sem_perm.cgid</i>, and <i>sem_perm.gid</i> shall be set to the effective user ID and effective group ID, respectively, of the calling process.</dd> 
<dt> *</dt> 
<dd>The low-order 9 bits of <i>sem_perm.mode</i> shall be set to the low-order 9 bits of <i>semflg</i>.</dd> 
<dt> *</dt> 
<dd>The variable <i>sem_nsems</i> shall be set to the value of <i>nsems</i>.</dd> 
<dt> *</dt> 
<dd>The variable <i>sem_otime</i> shall be set to 0 and <i>sem_ctime</i> shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</dd> 
<dt> *</dt> 
<dd>The data structure associated with each semaphore in the set need not be initialized. The <i>semctl</i>() function with the command SETVAL or SETALL can be used to initialize each semaphore.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>semget</i>() shall return a non-negative integer, namely a semaphore identifier; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>semget</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A semaphore identifier exists for <i>key</i>, but operation permission as specified by the low-order 9 bits of <i>semflg</i> would not be granted; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>A semaphore identifier exists for the argument <i>key</i> but ((<i>semflg</i> &amp;IPC_CREAT) &amp;&amp;(<i>semflg</i> &amp;IPC_EXCL)) is non-zero.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>nsems</i> is either less than or equal to 0 or greater than the system-imposed limit, or a semaphore identifier exists for the argument <i>key</i>, but the number of semaphores in the set associated with it is less than <i>nsems</i> and <i>nsems</i> is not equal to 0.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A semaphore identifier does not exist for the argument <i>key</i> and (<i>semflg</i> &amp;IPC_CREAT) is equal to 0.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>A semaphore identifier is to be created but the system-imposed limit on the maximum number of allowed semaphores system-wide would be exceeded.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>Refer to <i><i>semop</i>()</i>.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>A future version may require that the value of the <i>semval</i>, <i>sempid</i>, <i>semncnt</i>, and <i>semzcnt</i> members of all semaphores in a semaphore set be initialized to zero when a call to <i>semget</i>() creates a semaphore set. Many semaphore implementations already do this and it greatly simplifies what an application must do to initialize a semaphore set.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>ftok</i>()</i>, <i><i>semctl</i>()</i>, <i><i>semop</i>()</i>, <i><i>sem_close</i>()</i>, <i><i>sem_destroy</i>()</i>, <i><i>sem_getvalue</i>()</i>, <i><i>sem_init</i>()</i>, <i><i>sem_open</i>()</i>, <i><i>sem_post</i>()</i>, <i><i>sem_trywait</i>()</i>, <i><i>sem_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>, <i><b>&lt;sys_sem.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
