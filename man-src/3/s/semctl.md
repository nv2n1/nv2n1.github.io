---
title: "semctl(3)"
name: "semctl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semctl/"
description: "semctl – XSI semaphore control operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>semctl – XSI semaphore control operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;
int semctl(int semid, int semnum, int cmd, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>semctl</i>() function operates on XSI semaphores (see the Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>semctl</i>() function provides a variety of semaphore control operations as specified by <i>cmd</i>. The fourth argument is optional and depends upon the operation requested. If required, it is of type <b>union semun</b>, which the application shall explicitly declare:</p>
 <pre>union semun {
    int val;
    struct semid_ds *buf;
    unsigned short  *array;
} arg;</pre> <p>Each operation shall be performed atomically.</p>
<p>The following semaphore control operations as specified by <i>cmd</i> are executed with respect to the semaphore specified by <i>semid</i> and <i>semnum</i>. The level of permission required for each operation is shown with each command; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>. The symbolic names for the values of <i>cmd</i> are defined in the <i>&lt;sys/sem.h&gt;</i> header:</p>
<dl> 
<dt>GETVAL</dt> 
<dd>Return the value of <i>semval</i>; see <i>&lt;sys/sem.h&gt;</i>. Requires read permission.</dd> 
<dt>SETVAL</dt> 
<dd>Set the value of <i>semval</i> to <i>arg.val</i>, where <i>arg</i> is the value of the fourth argument to <i>semctl</i>(). When this command is successfully executed, the <i>semadj</i> value corresponding to the specified semaphore in all processes is cleared. Also, the <i>sem_ctime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>. Requires alter permission; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt>GETPID</dt> 
<dd>Return the value of <i>sempid</i>. Requires read permission.</dd> 
<dt>GETNCNT</dt> 
<dd>Return the value of <i>semncnt</i>. Requires read permission.</dd> 
<dt>GETZCNT</dt> 
<dd>Return the value of <i>semzcnt</i>. Requires read permission.</dd>
</dl>
<p>The following values of <i>cmd</i> operate on each <i>semval</i> in the set of semaphores:</p>
<dl> 
<dt>GETALL</dt> 
<dd>Return the value of <i>semval</i> for each semaphore in the semaphore set and place into the array pointed to by <i>arg.array</i>, where <i>arg</i> is the fourth argument to <i>semctl</i>(). Requires read permission.</dd> 
<dt>SETALL</dt> 
<dd>Set the value of <i>semval</i> for each semaphore in the semaphore set according to the array pointed to by <i>arg.array</i>, where <i>arg</i> is the fourth argument to <i>semctl</i>(). When this command is successfully executed, the <i>semadj</i> values corresponding to each specified semaphore in all processes are cleared. Also, the <i>sem_ctime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>. Requires alter permission.</dd>
</dl>
<p>The following values of <i>cmd</i> are also available:</p>
<dl> 
<dt>IPC_STAT</dt> 
<dd>Place the current value of each member of the <b>semid_ds</b> data structure associated with <i>semid</i> into the structure pointed to by <i>arg.buf</i>, where <i>arg</i> is the fourth argument to <i>semctl</i>(). The contents of this structure are defined in <i>&lt;sys/sem.h&gt;</i>. Requires read permission.</dd> 
<dt>IPC_SET</dt> 
<dd>Set the value of the following members of the <b>semid_ds</b> data structure associated with <i>semid</i> to the corresponding value found in the structure pointed to by <i>arg.buf</i>, where <i>arg</i> is the fourth argument to <i>semctl</i>():</dd>
</dl>  <pre>sem_perm.uid
sem_perm.gid
sem_perm.mode</pre> <p>The mode bits specified in <i>Section 2.7.1</i>, <i>IPC General Description</i> are copied into the corresponding bits of the <i>sem_perm.mode</i> associated with <i>semid</i>. The stored values of any other bits are unspecified. The <i>sem_ctime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</p>
<p>This command can only be executed by a process that has an effective user ID equal to either that of a process with appropriate privileges or to the value of <i>sem_perm.cuid</i> or <i>sem_perm.uid</i> in the <b>semid_ds</b> data structure associated with <i>semid</i>.</p> <dl> 
<dt>IPC_RMID</dt> 
<dd>Remove the semaphore identifier specified by <i>semid</i> from the system and destroy the set of semaphores and <b>semid_ds</b> data structure associated with it. This command can only be executed by a process that has an effective user ID equal to either that of a process with appropriate privileges or to the value of <i>sem_perm.cuid</i> or <i>sem_perm.uid</i> in the <b>semid_ds</b> data structure associated with <i>semid</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If successful, the value returned by <i>semctl</i>() depends on <i>cmd</i> as follows:</p>
<dl> 
<dt>GETVAL</dt> 
<dd>The value of <i>semval</i>.</dd> 
<dt>GETPID</dt> 
<dd>The value of <i>sempid</i>.</dd> 
<dt>GETNCNT</dt> 
<dd>The value of <i>semncnt</i>.</dd> 
<dt>GETZCNT</dt> 
<dd>The value of <i>semzcnt</i>.</dd> 
<dt>All others</dt> 
<dd>0.</dd>
</dl>
<p>Otherwise, <i>semctl</i>() shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>semctl</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Operation permission is denied to the calling process; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>semid</i> is not a valid semaphore identifier, or the value of <i>semnum</i> is less than 0 or greater than or equal to <i>sem_nsems</i>, or the value of <i>cmd</i> is not a valid command.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>cmd</i> is equal to IPC_RMID or IPC_SET and the effective user ID of the calling process is not equal to that of a process with appropriate privileges and it is not equal to the value of <i>sem_perm.cuid</i> or <i>sem_perm.uid</i> in the data structure associated with <i>semid</i>.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The argument <i>cmd</i> is equal to SETVAL or SETALL and the value to which <i>semval</i> is to be set is greater than the system-imposed maximum.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>Refer to <i><i>semop</i>()</i>.</p> <h2>APPLICATION USAGE</h2>
<p>The fourth parameter in the SYNOPSIS section is now specified as <b>&quot;...&quot;</b> in order to avoid a clash with the ISO C standard when referring to the union <i>semun</i> (as defined in Issue 3) and for backwards-compatibility.</p>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication. Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>semget</i>()</i>, <i><i>semop</i>()</i>, <i><i>sem_close</i>()</i>, <i><i>sem_destroy</i>()</i>, <i><i>sem_getvalue</i>()</i>, <i><i>sem_init</i>()</i>, <i><i>sem_open</i>()</i>, <i><i>sem_post</i>()</i>, <i><i>sem_trywait</i>()</i>, <i><i>sem_unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.17</i>, <i>Semaphore</i>, <i><b>&lt;sys_sem.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
