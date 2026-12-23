---
title: "shmctl(3)"
name: "shmctl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shmctl/"
description: "shmctl – XSI shared memory control operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>shmctl – XSI shared memory control operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
int shmctl(int shmid, int cmd, struct shmid_ds *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>shmctl</i>() function operates on XSI shared memory (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>shmctl</i>() function provides a variety of shared memory control operations as specified by <i>cmd</i>. The following values for <i>cmd</i> are available:</p>
<dl> 
<dt>IPC_STAT</dt> 
<dd>Place the current value of each member of the <b>shmid_ds</b> data structure associated with <i>shmid</i> into the structure pointed to by <i>buf</i>. The contents of the structure are defined in <i>&lt;sys/shm.h&gt;</i>.</dd> 
<dt>IPC_SET</dt> 
<dd>Set the value of the following members of the <b>shmid_ds</b> data structure associated with <i>shmid</i> to the corresponding value found in the structure pointed to by <i>buf</i>:</dd>
</dl>  <pre>shm_perm.uid
shm_perm.gid
shm_perm.mode    Low-order nine bits.</pre> <p>Also, the <i>shm_ctime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</p>
<p>IPC_SET can only be executed by a process that has an effective user ID equal to either that of a process with appropriate privileges or to the value of <i>shm_perm.cuid</i> or <i>shm_perm.uid</i> in the <b>shmid_ds</b> data structure associated with <i>shmid</i>.</p> <dl> 
<dt>IPC_RMID</dt> 
<dd>Remove the shared memory identifier specified by <i>shmid</i> from the system and destroy the shared memory segment and <b>shmid_ds</b> data structure associated with it. IPC_RMID can only be executed by a process that has an effective user ID equal to either that of a process with appropriate privileges or to the value of <i>shm_perm.cuid</i> or <i>shm_perm.uid</i> in the <b>shmid_ds</b> data structure associated with <i>shmid</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>shmctl</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>shmctl</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The argument <i>cmd</i> is equal to IPC_STAT and the calling process does not have read permission; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>shmid</i> is not a valid shared memory identifier, or the value of <i>cmd</i> is not a valid command.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>cmd</i> is equal to IPC_RMID or IPC_SET and the effective user ID of the calling process is not equal to that of a process with appropriate privileges and it is not equal to the value of <i>shm_perm.cuid</i> or <i>shm_perm.uid</i> in the data structure associated with <i>shmid</i>.</dd>
</dl>
<p>The <i>shmctl</i>() function may fail if:</p>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The <i>cmd</i> argument is IPC_STAT and the <i>gid</i> or <i>uid</i> value is too large to be stored in the structure pointed to by the <i>buf</i> argument.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>shmat</i>()</i>, <i><i>shmdt</i>()</i>, <i><i>shmget</i>()</i>, <i><i>shm_open</i>()</i>, <i><i>shm_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.346</i>, <i>Shared Memory Object</i>, <i><b>&lt;sys_shm.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
