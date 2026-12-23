---
title: "posix_spawnattr_getschedparam(3)"
name: "posix_spawnattr_getschedparam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_spawnattr_getschedparam/"
description: "posix_spawnattr_getschedparam, posix_spawnattr_setschedparam – get and set the spawn-schedparam attribute of a spawn attributes object (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_spawnattr_getschedparam, posix_spawnattr_setschedparam – get and set the spawn-schedparam attribute of a spawn attributes object (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;spawn.h&gt;
#include &lt;sched.h&gt;
int posix_spawnattr_getschedparam(const posix_spawnattr_t
    *restrict attr, struct sched_param *restrict schedparam);
int posix_spawnattr_setschedparam(posix_spawnattr_t *restrict attr,
    const struct sched_param *restrict schedparam);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_spawnattr_getschedparam</i>() function shall obtain the value of the <i>spawn-schedparam</i> attribute from the attributes object referenced by <i>attr</i>.</p>
<p>The <i>posix_spawnattr_setschedparam</i>() function shall set the <i>spawn-schedparam</i> attribute in an initialized attributes object referenced by <i>attr</i>.</p>
<p>The <i>spawn-schedparam</i> attribute represents the scheduling parameters to be assigned to the new process image in a spawn operation (if POSIX_SPAWN_SETSCHEDULER or POSIX_SPAWN_SETSCHEDPARAM is set in the <i>spawn-flags</i> attribute). The default value of this attribute is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>posix_spawnattr_getschedparam</i>() shall return zero and store the value of the <i>spawn-schedparam</i> attribute of <i>attr</i> into the object referenced by the <i>schedparam</i> parameter; otherwise, an error number shall be returned to indicate the error.</p>
<p>Upon successful completion, <i>posix_spawnattr_setschedparam</i>() shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>attr</i> is invalid.</dd>
</dl>
<p>The <i>posix_spawnattr_setschedparam</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the attribute being set is not valid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>These functions are part of the Spawn and Process Scheduling options and need not be provided on all implementations.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_spawn</i>()</i>, <i><i>posix_spawnattr_destroy</i>()</i>, <i><i>posix_spawnattr_getsigdefault</i>()</i>, <i><i>posix_spawnattr_getflags</i>()</i>, <i><i>posix_spawnattr_getpgroup</i>()</i>, <i><i>posix_spawnattr_getschedpolicy</i>()</i>, <i><i>posix_spawnattr_getsigmask</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sched.h&gt;</b></i>, <i><b>&lt;spawn.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
