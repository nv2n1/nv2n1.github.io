---
title: "pthread_rwlockattr_getpshared(3)"
name: "pthread_rwlockattr_getpshared"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlockattr_getpshared/"
description: "pthread_rwlockattr_getpshared, pthread_rwlockattr_setpshared – get and set the process-shared attribute of the read-write lock attributes object"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pthread_rwlockattr_getpshared, pthread_rwlockattr_setpshared – get and set the process-shared attribute of the read-write lock attributes object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_rwlockattr_getpshared(const pthread_rwlockattr_t
    *restrict attr, int *restrict pshared);
int pthread_rwlockattr_setpshared(pthread_rwlockattr_t *attr,
    int pshared);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pthread_rwlockattr_getpshared</i>() function shall obtain the value of the <i>process-shared</i> attribute from the initialized attributes object referenced by <i>attr</i>. The <i>pthread_rwlockattr_setpshared</i>() function shall set the <i>process-shared</i> attribute in an initialized attributes object referenced by <i>attr</i>.</p>
<p>The <i>process-shared</i> attribute shall be set to PTHREAD_PROCESS_SHARED to permit a read-write lock to be operated upon by any thread that has access to the memory where the read-write lock is allocated, even if the read-write lock is allocated in memory that is shared by multiple processes. See <i>Section 2.9.9</i>, <i>Synchronization Object Copies and Alternative Mappings</i> for further requirements. The default value of the <i>process-shared</i> attribute shall be PTHREAD_PROCESS_PRIVATE.</p>
<p>Additional attributes, their default values, and the names of the associated functions to get and set those attribute values are implementation-defined.</p>
<p>The behavior is undefined if the value specified by the <i>attr</i> argument to <i>pthread_rwlockattr_getpshared</i>() or <i>pthread_rwlockattr_setpshared</i>() does not refer to an initialized read-write lock attributes object.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>pthread_rwlockattr_getpshared</i>() function shall return zero and store the value of the <i>process-shared</i> attribute of <i>attr</i> into the object referenced by the <i>pshared</i> parameter. Otherwise, an error number shall be returned to indicate the error.</p>
<p>If successful, the <i>pthread_rwlockattr_setpshared</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pthread_rwlockattr_setpshared</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The new value specified for the attribute is outside the range of legal values for that attribute.</dd>
</dl>
<p>These functions shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>pthread_rwlock_destroy</i>()</i>, <i><i>pthread_rwlockattr_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;pthread.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
