---
title: "monetary.h(7)"
name: "monetary-h"
section: "7"
letter: "m"
url: "/docs/linux/man/7-monetary-h/"
description: "monetary.h – monetary types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>monetary.h – monetary types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;monetary.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;monetary.h&gt;</i> header shall define the <b>locale_t</b> type as described in <i>&lt;locale.h&gt;</i>.</p>
<p>The <i>&lt;monetary.h&gt;</i> header shall define the <b>size_t</b> type as described in <i>&lt;stddef.h&gt;</i>.</p>
<p>The <i>&lt;monetary.h&gt;</i> header shall define the <b>ssize_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers.</p>
 <pre>ssize_t  strfmon(char *restrict, size_t, const char *restrict, ...);
ssize_t  strfmon_l(char *restrict, size_t, locale_t,
             const char *restrict, ...);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;locale.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>strfmon</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
