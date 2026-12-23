---
title: "wcsftime(3)"
name: "wcsftime"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcsftime/"
description: "wcsftime – convert date and time to a wide-character string"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wcsftime – convert date and time to a wide-character string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
size_t wcsftime(wchar_t *restrict wcs, size_t maxsize,
    const wchar_t *restrict format, const struct tm *restrict timeptr);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>wcsftime</i>() function shall be equivalent to the <i>strftime</i>() function, except that:</p>
<dl> 
<dt> *</dt> 
<dd>The argument <i>wcs</i> points to the initial element of an array of wide characters into which the generated output is to be placed.</dd> 
<dt> *</dt> 
<dd>The argument <i>maxsize</i> indicates the maximum number of wide characters to be placed in the output array.</dd> 
<dt> *</dt> 
<dd>The argument <i>format</i> is a wide-character string and the conversion specifications are replaced by corresponding sequences of wide characters. It is unspecified whether an encoding error occurs if the format string contains <b>wchar_t</b> values that do not correspond to members of the character set of the current locale.</dd> 
<dt> *</dt> 
<dd>Field widths specify the number of wide characters instead of the number of bytes.</dd> 
<dt> *</dt> 
<dd>The return value indicates the number of wide characters placed in the output array.</dd>
</dl>
<p>If copying takes place between objects that overlap, the behavior is undefined.</p> <h2>RETURN VALUE</h2>
<p>If the total number of resulting wide-character codes including the terminating null wide-character code is no more than <i>maxsize</i>, <i>wcsftime</i>() shall return the number of wide-character codes placed into the array pointed to by <i>wcs</i>, not including the terminating null wide-character code. Otherwise, zero is returned and the contents of the array are unspecified.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>strftime</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;wchar.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
