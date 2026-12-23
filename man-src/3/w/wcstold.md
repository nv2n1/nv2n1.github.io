---
title: "wcstold(3)"
name: "wcstold"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcstold/"
description: "wcstold – convert a wide-character string to a double-precision number"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wcstold – convert a wide-character string to a double-precision number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
long double wcstold(const wchar_t *restrict nptr,
    wchar_t **restrict endptr);</code></pre><h2>DESCRIPTION</h2>
<p>Refer to <i><i>wcstod</i>()</i>.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
