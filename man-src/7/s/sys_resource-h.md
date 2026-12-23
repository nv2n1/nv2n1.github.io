---
title: "sys_resource.h(7)"
name: "sys_resource-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_resource-h/"
description: "sys/resource.h – definitions for XSI resource operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/resource.h – definitions for XSI resource operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the following symbolic constants as possible values of the <i>which</i> argument of <i>getpriority</i>() and <i>setpriority</i>():</p>
<dl> 
<dt>PRIO_PROCESS</dt> 
<dd>Identifies the <i>who</i> argument as a process ID.</dd> 
<dt>PRIO_PGRP</dt> 
<dd>Identifies the <i>who</i> argument as a process group ID.</dd> 
<dt>PRIO_USER</dt> 
<dd>Identifies the <i>who</i> argument as a user ID.</dd>
</dl>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the following type through <b>typedef</b>:</p>
<dl> 
<dt><b>rlim_t</b></dt> 
<dd>Unsigned integer type used for limit values.</dd>
</dl>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the following symbolic constants, which shall have values suitable for use in <b>#if</b> preprocessing directives:</p>
<dl> 
<dt>RLIM_INFINITY</dt> 
<dd>A value of <b>rlim_t</b> indicating no limit.</dd> 
<dt>RLIM_SAVED_MAX</dt> 
<dd>A value of type <b>rlim_t</b> indicating an unrepresentable saved hard limit.</dd> 
<dt>RLIM_SAVED_CUR</dt> 
<dd>A value of type <b>rlim_t</b> indicating an unrepresentable saved soft limit.</dd>
</dl>
<p>On implementations where all resource limits are representable in an object of type <b>rlim_t</b>, RLIM_SAVED_MAX and RLIM_SAVED_CUR need not be distinct from RLIM_INFINITY.</p>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the following symbolic constants as possible values of the <i>who</i> parameter of <i>getrusage</i>():</p>
<dl> 
<dt>RUSAGE_SELF</dt> 
<dd>Returns information about the current process.</dd> 
<dt>RUSAGE_CHILDREN</dt> 
<dd>Returns information about children of the current process.</dd>
</dl>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the <b>rlimit</b> structure, which shall include at least the following members:</p>
 <pre>rlim_t rlim_cur  The current (soft) limit.
rlim_t rlim_max  The hard limit.</pre> <p>The <i>&lt;sys/resource.h&gt;</i> header shall define the <b>rusage</b> structure, which shall include at least the following members:</p>
 <pre>struct timeval ru_utime  User time used.
struct timeval ru_stime  System time used.</pre> <p>The <i>&lt;sys/resource.h&gt;</i> header shall define the <b>timeval</b> structure as described in <i>&lt;sys/time.h&gt;</i>.</p>
<p>The <i>&lt;sys/resource.h&gt;</i> header shall define the following symbolic constants as possible values for the <i>resource</i> argument of <i>getrlimit</i>() and <i>setrlimit</i>():</p>
<dl> 
<dt>RLIMIT_CORE</dt> 
<dd>Limit on size of <b>core</b> file.</dd> 
<dt>RLIMIT_CPU</dt> 
<dd>Limit on CPU time per process.</dd> 
<dt>RLIMIT_DATA</dt> 
<dd>Limit on data segment size.</dd> 
<dt>RLIMIT_FSIZE</dt> 
<dd>Limit on file size.</dd> 
<dt>RLIMIT_NOFILE</dt> 
<dd>Limit on number of open files.</dd> 
<dt>RLIMIT_STACK</dt> 
<dd>Limit on stack size.</dd> 
<dt>RLIMIT_AS</dt> 
<dd>Limit on address space size.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int  getpriority(int, id_t);
int  getrlimit(int, struct rlimit *);
int  getrusage(int, struct rusage *);
int  setpriority(int, id_t, int);
int  setrlimit(int, const struct rlimit *);</pre> <p>The <i>&lt;sys/resource.h&gt;</i> header shall define the <b>id_t</b> type through <b>typedef</b>, as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>Inclusion of the <i>&lt;sys/resource.h&gt;</i> header may also make visible all symbols from <i>&lt;sys/time.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_time.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>getpriority</i>()</i>, <i><i>getrlimit</i>()</i>, <i><i>getrusage</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
