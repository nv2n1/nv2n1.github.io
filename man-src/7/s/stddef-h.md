---
title: "stddef.h(7)"
name: "stddef-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stddef-h/"
description: "stddef.h – standard type definitions"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stddef.h – standard type definitions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>&lt;stddef.h&gt;</i> header shall define the following macros:</p>
<dl> 
<dt>NULL</dt> 
<dd>Null pointer constant. The macro shall expand to an integer constant expression with the value 0 cast to type <b>void *</b>.</dd> 
<dt>offsetof(<i>type</i>, <i>member-designator</i>)</dt> 
<dd>Integer constant expression of type <b>size_t</b>, the value of which is the offset in bytes to the structure member (<i>member-designator</i>), from the beginning of its structure (<i>type</i>).</dd>
</dl>
<p>The <i>&lt;stddef.h&gt;</i> header shall define the following types:</p>
<dl> 
<dt><b>ptrdiff_t</b></dt> 
<dd>Signed integer type of the result of subtracting two pointers.</dd> 
<dt><b>wchar_t</b></dt> 
<dd>Integer type whose range of values can represent distinct codes for all members of the largest extended character set specified among the supported locales; the null character shall have the code value zero. Each member of the basic character set shall have a code value equal to its value when used as the lone character in an integer character constant if an implementation does not define __STDC_MB_MIGHT_NEQ_WC__.</dd> 
<dt><b>size_t</b></dt> 
<dd>Unsigned integer type of the result of the <i>sizeof</i> operator.</dd>
</dl>
<p>The implementation shall support one or more programming environments in which the widths of <b>ptrdiff_t</b>, <b>size_t</b>, and <b>wchar_t</b> are no greater than the width of type <b>long</b>. The names of these programming environments can be obtained using the <i>confstr</i>() function or the <i>getconf</i> utility.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The ISO C standard does not require the NULL macro to include the cast to type <b>void *</b> and specifies that the NULL macro be implementation-defined. POSIX.1‐2008 requires the cast and therefore need not be implementation-defined.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>confstr</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i><i>getconf</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
