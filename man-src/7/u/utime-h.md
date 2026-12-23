---
title: "utime.h(7)"
name: "utime-h"
section: "7"
letter: "u"
url: "/docs/linux/man/7-utime-h/"
description: "utime.h – access and modification times structure"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>utime.h – access and modification times structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utime.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;utime.h&gt;</i> header shall declare the <b>utimbuf</b> structure, which shall include the following members:</p>
 <pre>time_t    actime    Access time.
time_t    modtime   Modification time.</pre> <p>The times shall be measured in seconds since the Epoch.</p>
<p>The <i>&lt;utime.h&gt;</i> header shall define the <b>time_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>int utime(const char *, const struct utimbuf *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>utime</i>() function only allows setting file timestamps to the nearest second. Applications should use the <i>utimensat</i>() function instead. See <i>&lt;sys/stat.h&gt;</i>.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>&lt;utime.h&gt;</i> header may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>futimens</i>()</i>, <i><i>utime</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
