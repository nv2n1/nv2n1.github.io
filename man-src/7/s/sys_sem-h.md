---
title: "sys_sem.h(7)"
name: "sys_sem-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_sem-h/"
description: "sys/sem.h – XSI semaphore facility"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/sem.h – XSI semaphore facility</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sem.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/sem.h&gt;</i> header shall define the following symbolic constant for use as a semaphore operation flag:</p>
<dl> 
<dt>SEM_UNDO</dt> 
<dd>Set up adjust on exit entry.</dd>
</dl>
<p>The <i>&lt;sys/sem.h&gt;</i> header shall define the following symbolic constants for use as commands for the <i>semctl</i>() function:</p>
<dl> 
<dt>GETNCNT</dt> 
<dd>Get <i>semncnt</i>.</dd> 
<dt>GETPID</dt> 
<dd>Get <i>sempid</i>.</dd> 
<dt>GETVAL</dt> 
<dd>Get <i>semval</i>.</dd> 
<dt>GETALL</dt> 
<dd>Get all cases of <i>semval</i>.</dd> 
<dt>GETZCNT</dt> 
<dd>Get <i>semzcnt</i>.</dd> 
<dt>SETVAL</dt> 
<dd>Set <i>semval</i>.</dd> 
<dt>SETALL</dt> 
<dd>Set all cases of <i>semval</i>.</dd>
</dl>
<p>The <i>&lt;sys/sem.h&gt;</i> header shall define the <b>semid_ds</b> structure, which shall include the following members:</p>
 <pre>struct ipc_perm  sem_perm  Operation permission structure.
unsigned short   sem_nsems Number of semaphores in set.
time_t           sem_otime Last <i>semop</i>() time.
time_t           sem_ctime Last time changed by <i>semctl</i>().</pre> <p>The <i>&lt;sys/sem.h&gt;</i> header shall define the <b>pid_t</b>, <b>size_t</b>, and <b>time_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>A semaphore shall be represented by an anonymous structure, which shall include the following members:</p>
 <pre>unsigned short  semval   Semaphore value.
pid_t           sempid   Process ID of last operation.
unsigned short  semncnt  Number of processes waiting for <i>semval</i>
                         to become greater than current value.
unsigned short  semzcnt  Number of processes waiting for <i>semval</i>
                         to become 0.</pre> <p>The <i>&lt;sys/sem.h&gt;</i> header shall define the <b>sembuf</b> structure, which shall include the following members:</p>
 <pre>unsigned short  sem_num   Semaphore number.
short           sem_op    Semaphore operation.
short           sem_flg   Operation flags.</pre> <p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int   semctl(int, int, int, ...);
int   semget(key_t, int, int);
int   semop(int, struct sembuf *, size_t);</pre> <p>In addition, the <i>&lt;sys/sem.h&gt;</i> header shall include the <i>&lt;sys/ipc.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_ipc.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>semctl</i>()</i>, <i><i>semget</i>()</i>, <i><i>semop</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
