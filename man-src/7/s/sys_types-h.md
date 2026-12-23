---
title: "sys_types.h(7)"
name: "sys_types-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_types-h/"
description: "sys/types.h – data types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/types.h – data types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/types.h&gt;</i> header shall define at least the following types:</p>
<dl> 
<dt><b>blkcnt_t</b></dt> 
<dd>Used for file block counts.</dd> 
<dt><b>blksize_t</b></dt> 
<dd>Used for block sizes.</dd> 
<dt><b>clock_t</b></dt> 
<dd>Used for system times in clock ticks or CLOCKS_PER_SEC; see <i>&lt;time.h&gt;</i>.</dd> 
<dt><b>clockid_t</b></dt> 
<dd>Used for clock ID type in the clock and timer functions.</dd> 
<dt><b>dev_t</b></dt> 
<dd>Used for device IDs.</dd> 
<dt><b>fsblkcnt_t</b></dt> 
<dd>Used for file system block counts.</dd> 
<dt><b>fsfilcnt_t</b></dt> 
<dd>Used for file system file counts.</dd> 
<dt><b>gid_t</b></dt> 
<dd>Used for group IDs.</dd> 
<dt><b>id_t</b></dt> 
<dd>Used as a general identifier; can be used to contain at least a <b>pid_t</b>, <b>uid_t</b>, or <b>gid_t</b>.</dd> 
<dt><b>ino_t</b></dt> 
<dd>Used for file serial numbers.</dd> 
<dt><b>key_t</b></dt> 
<dd>Used for XSI interprocess communication.</dd> 
<dt><b>mode_t</b></dt> 
<dd>Used for some file attributes.</dd> 
<dt><b>nlink_t</b></dt> 
<dd>Used for link counts.</dd> 
<dt><b>off_t</b></dt> 
<dd>Used for file sizes.</dd> 
<dt><b>pid_t</b></dt> 
<dd>Used for process IDs and process group IDs.</dd> 
<dt><b>pthread_attr_t</b></dt> 
<dd>Used to identify a thread attribute object.</dd> 
<dt><b>pthread_barrier_t</b></dt> 
<dd>Used to identify a barrier.</dd> 
<dt><b>pthread_barrierattr_t</b></dt> 
<dd>Used to define a barrier attributes object.</dd> 
<dt><b>pthread_cond_t</b></dt> 
<dd>Used for condition variables.</dd> 
<dt><b>pthread_condattr_t</b></dt> 
<dd>Used to identify a condition attribute object.</dd> 
<dt><b>pthread_key_t</b></dt> 
<dd>Used for thread-specific data keys.</dd> 
<dt><b>pthread_mutex_t</b></dt> 
<dd>Used for mutexes.</dd> 
<dt><b>pthread_mutexattr_t</b></dt> 
<dd>Used to identify a mutex attribute object.</dd> 
<dt><b>pthread_once_t</b></dt> 
<dd>Used for dynamic package initialization.</dd> 
<dt><b>pthread_rwlock_t</b></dt> 
<dd>Used for read-write locks.</dd> 
<dt><b>pthread_rwlockattr_t</b></dt> 
<dd>Used for read-write lock attributes.</dd> 
<dt><b>pthread_spinlock_t</b></dt> 
<dd>Used to identify a spin lock.</dd> 
<dt><b>pthread_t</b></dt> 
<dd>Used to identify a thread.</dd> 
<dt><b>size_t</b></dt> 
<dd>Used for sizes of objects.</dd> 
<dt><b>ssize_t</b></dt> 
<dd>Used for a count of bytes or an error indication.</dd> 
<dt><b>suseconds_t</b></dt> 
<dd>Used for time in microseconds.</dd> 
<dt><b>time_t</b></dt> 
<dd>Used for time in seconds.</dd> 
<dt><b>timer_t</b></dt> 
<dd>Used for timer ID returned by <i>timer_create</i>().</dd> 
<dt><b>trace_attr_t</b></dt> 
<dd>Used to identify a trace stream attributes object</dd> 
<dt><b>trace_event_id_t</b></dt> 
<dd>Used to identify a trace event type.</dd> 
<dt><b>trace_event_set_t</b></dt> 
<dd>Used to identify a trace event type set.</dd> 
<dt><b>trace_id_t</b></dt> 
<dd>Used to identify a trace stream.</dd> 
<dt><b>uid_t</b></dt> 
<dd>Used for user IDs.</dd>
</dl>
<p>All of the types shall be defined as arithmetic types of an appropriate length, with the following exceptions:</p>

<pre><b>pthread_attr_t</b>
<b>pthread_barrier_t</b>
<b>pthread_barrierattr_t</b>
<b>pthread_cond_t</b>
<b>pthread_condattr_t</b>
<b>pthread_key_t</b>
<b>pthread_mutex_t</b>
<b>pthread_mutexattr_t</b>
<b>pthread_once_t</b>
<b>pthread_rwlock_t</b>
<b>pthread_rwlockattr_t</b>
<b>pthread_spinlock_t</b>
<b>pthread_t</b>
<b>timer_t</b>
<b>trace_attr_t</b>
<b>trace_event_id_t</b>
<b>trace_event_set_t</b>
<b>trace_id_t</b></pre>
<p>Additionally:</p>
<dl> 
<dt> *</dt> 
<dd><b>mode_t</b> shall be an integer type.</dd> 
<dt> *</dt> 
<dd><b>dev_t</b> shall be an integer type.</dd> 
<dt> *</dt> 
<dd><b>nlink_t</b>, <b>uid_t</b>, <b>gid_t</b>, and <b>id_t</b> shall be integer types.</dd> 
<dt> *</dt> 
<dd><b>blkcnt_t</b> and <b>off_t</b> shall be signed integer types.</dd> 
<dt> *</dt> 
<dd><b>fsblkcnt_t</b>, <b>fsfilcnt_t</b>, and <b>ino_t</b> shall be defined as unsigned integer types.</dd> 
<dt> *</dt> 
<dd><b>size_t</b> shall be an unsigned integer type.</dd> 
<dt> *</dt> 
<dd><b>blksize_t</b>, <b>pid_t</b>, and <b>ssize_t</b> shall be signed integer types.</dd> 
<dt> *</dt> 
<dd><b>clock_t</b> shall be an integer or real-floating type. <b>time_t</b> shall be an integer type.</dd>
</dl>
<p>The type <b>ssize_t</b> shall be capable of storing values at least in the range [-1, {SSIZE_MAX}].</p>
<p>The type <b>suseconds_t</b> shall be a signed integer type capable of storing values at least in the range [-1, 1000000].</p>
<p>The implementation shall support one or more programming environments in which the widths of <b>blksize_t</b>, <b>pid_t</b>, <b>size_t</b>, <b>ssize_t</b>, and <b>suseconds_t</b> are no greater than the width of type <b>long</b>. The names of these programming environments can be obtained using the <i>confstr</i>() function or the <i>getconf</i> utility.</p>
<p>There are no defined comparison or assignment operators for the following types:</p>

<pre><b>pthread_attr_t</b>
<b>pthread_barrier_t</b>
<b>pthread_barrierattr_t</b>
<b>pthread_cond_t</b>
<b>pthread_condattr_t</b>
<b>pthread_mutex_t</b>
<b>pthread_mutexattr_t</b>
<b>pthread_rwlock_t</b>
<b>pthread_rwlockattr_t</b>
<b>pthread_spinlock_t</b>
<b>timer_t</b>
<b>trace_attr_t</b></pre>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>confstr</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i><i>getconf</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
