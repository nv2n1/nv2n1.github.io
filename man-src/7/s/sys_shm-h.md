---
title: "sys_shm.h(7)"
name: "sys_shm-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_shm-h/"
description: "sys/shm.h – XSI shared memory facility"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/shm.h – XSI shared memory facility</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/shm.h&gt;</i> header shall define the following symbolic constants:</p>
<dl> 
<dt>SHM_RDONLY</dt> 
<dd>Attach read-only (else read-write).</dd> 
<dt>SHM_RND</dt> 
<dd>Round attach address to SHMLBA.</dd> 
<dt>SHMLBA</dt> 
<dd>Segment low boundary address multiple.</dd>
</dl>
<p>The <i>&lt;sys/shm.h&gt;</i> header shall define the following data types through <b>typedef</b>:</p>
<dl> 
<dt><b>shmatt_t</b></dt> 
<dd>Unsigned integer used for the number of current attaches that must be able to store values at least as large as a type <b>unsigned short</b>.</dd>
</dl>
<p>The <i>&lt;sys/shm.h&gt;</i> header shall define the <b>shmid_ds</b> structure, which shall include the following members:</p>
 <pre>struct ipc_perm shm_perm   Operation permission structure.
size_t          shm_segsz  Size of segment in bytes.
pid_t           shm_lpid   Process ID of last shared memory operation.
pid_t           shm_cpid   Process ID of creator.
shmatt_t        shm_nattch Number of current attaches.
time_t          shm_atime  Time of last <i>shmat</i>().
time_t          shm_dtime  Time of last <i>shmdt</i>().
time_t          shm_ctime  Time of last change by <i>shmctl</i>().</pre> <p>The <i>&lt;sys/shm.h&gt;</i> header shall define the <b>pid_t</b>, <b>size_t</b>, and <b>time_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>void *shmat(int, const void *, int);
int   shmctl(int, int, struct shmid_ds *);
int   shmdt(const void *);
int   shmget(key_t, size_t, int);</pre> <p>In addition, the <i>&lt;sys/shm.h&gt;</i> header shall include the <i>&lt;sys/ipc.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_ipc.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>shmat</i>()</i>, <i><i>shmctl</i>()</i>, <i><i>shmdt</i>()</i>, <i><i>shmget</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
