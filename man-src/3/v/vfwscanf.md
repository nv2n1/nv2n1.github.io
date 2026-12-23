---
title: "vfwscanf(3)"
name: "vfwscanf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vfwscanf/"
description: "vfwscanf, vswscanf, vwscanf – wide-character formatted input of a stdarg argument list"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>vfwscanf, vswscanf, vwscanf – wide-character formatted input of a stdarg argument list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdarg.h&gt;
#include &lt;stdio.h&gt;
#include &lt;wchar.h&gt;
int vfwscanf(FILE *restrict stream, const wchar_t *restrict format,
    va_list arg);
int vswscanf(const wchar_t *restrict ws, const wchar_t *restrict format,
    va_list arg);
int vwscanf(const wchar_t *restrict format, va_list arg);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>vfwscanf</i>(), <i>vswscanf</i>(), and <i>vwscanf</i>() functions shall be equivalent to the <i>fwscanf</i>(), <i>swscanf</i>(), and <i>wscanf</i>() functions, respectively, except that instead of being called with a variable number of arguments, they are called with an argument list as defined in the <i>&lt;stdarg.h&gt;</i> header. These functions shall not invoke the <i>va_end</i> macro. As these functions invoke the <i>va_arg</i> macro, the value of <i>ap</i> after the return is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Refer to <i><i>fwscanf</i>()</i>.</p> <h2>ERRORS</h2>
<p>Refer to <i><i>fwscanf</i>()</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications using these functions should call <i>va_end</i>(<i>ap</i>) afterwards to clean up.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.5</i>, <i>Standard I/O Streams</i>, <i><i>fwscanf</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;stdarg.h&gt;</b></i>, <i><b>&lt;stdio.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
