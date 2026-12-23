---
title: "wcscoll(3)"
name: "wcscoll"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcscoll/"
description: "wcscoll, wcscoll_l – wide-character string comparison using collating information"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wcscoll, wcscoll_l – wide-character string comparison using collating information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int wcscoll(const wchar_t *ws1, const wchar_t *ws2);
int wcscoll_l(const wchar_t *ws1, const wchar_t *ws2,
    locale_t locale);</code></pre><h2>DESCRIPTION</h2>
<p>For <i>wcscoll</i>(): The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>wcscoll</i>() and <i>wcscoll_l</i>() functions shall compare the wide-character string pointed to by <i>ws1</i> to the wide-character string pointed to by <i>ws2</i>, both interpreted as appropriate to the <i>LC_COLLATE</i> category of the current locale, or the locale represented by <i>locale</i>, respectively.</p>
<p>The <i>wcscoll</i>() and <i>wcscoll_l</i>() functions shall not change the setting of <i>errno</i> if successful.</p>
<p>An application wishing to check for error situations should set <i>errno</i> to 0 before calling <i>wcscoll</i>() or <i>wcscoll_l</i>(). If <i>errno</i> is non-zero on return, an error has occurred.</p>
<p>The behavior is undefined if the <i>locale</i> argument to <i>wcscoll_l</i>() is the special locale object LC_GLOBAL_LOCALE or is not a valid locale object handle.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>wcscoll</i>() and <i>wcscoll_l</i>() shall return an integer greater than, equal to, or less than 0, according to whether the wide-character string pointed to by <i>ws1</i> is greater than, equal to, or less than the wide-character string pointed to by <i>ws2</i>, when both are interpreted as appropriate to the current locale, or to the locale represented by <i>locale</i>, respectively. On error, <i>wcscoll</i>() and <i>wcscoll_l</i>() shall set <i>errno</i>, but no return value is reserved to indicate an error.</p> <h2>ERRORS</h2>
<p>These functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>ws1</i> or <i>ws2</i> arguments contain wide-character codes outside the domain of the collating sequence.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>wcsxfrm</i>() and <i>wcscmp</i>() functions should be used for sorting large lists.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>wcscmp</i>()</i>, <i><i>wcsxfrm</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;wchar.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
