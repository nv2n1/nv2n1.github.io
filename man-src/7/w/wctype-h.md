---
title: "wctype.h(7)"
name: "wctype-h"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wctype-h/"
description: "wctype.h – wide-character classification and mapping utilities"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wctype.h – wide-character classification and mapping utilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;wctype.h&gt;</i> header shall define the following types:</p>
<dl> 
<dt><b>wint_t</b></dt> 
<dd>As described in <i>&lt;wchar.h&gt;</i>.</dd> 
<dt><b>wctrans_t</b></dt> 
<dd>A scalar type that can hold values which represent locale-specific character mappings.</dd> 
<dt><b>wctype_t</b></dt> 
<dd>As described in <i>&lt;wchar.h&gt;</i>.</dd>
</dl>
<p>The <i>&lt;wctype.h&gt;</i> header shall define the <b>locale_t</b> type as described in <i>&lt;locale.h&gt;</i>.</p>
<p>The <i>&lt;wctype.h&gt;</i> header shall define the following macro:</p>
<dl> 
<dt>WEOF</dt> 
<dd>As described in <i>&lt;wchar.h&gt;</i>.</dd>
</dl>
<p>For all functions described in this header that accept an argument of type <b>wint_t</b>, the value is representable as a <b>wchar_t</b> or equals the value of WEOF. If this argument has any other value, the behavior is undefined.</p>
<p>The behavior of these functions shall be affected by the <i>LC_CTYPE</i> category of the current locale.</p>
<p>Inclusion of the <i>&lt;wctype.h&gt;</i> header may make visible all symbols from the headers <i>&lt;ctype.h&gt;</i>, <i>&lt;stdarg.h&gt;</i>, <i>&lt;stddef.h&gt;</i>, <i>&lt;stdio.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, <i>&lt;string.h&gt;</i>, <i>&lt;time.h&gt;</i>, and <i>&lt;wchar.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers.</p>
 <pre>int       iswalnum(wint_t);
int       iswalnum_l(wint_t, locale_t);
int       iswalpha(wint_t);
int       iswalpha_l(wint_t, locale_t);
int       iswblank(wint_t);
int       iswblank_l(wint_t, locale_t);
int       iswcntrl(wint_t);
int       iswcntrl_l(wint_t, locale_t);
int       iswctype(wint_t, wctype_t);
int       iswctype_l(wint_t, wctype_t, locale_t);
int       iswdigit(wint_t);
int       iswdigit_l(wint_t, locale_t);
int       iswgraph(wint_t);
int       iswgraph_l(wint_t, locale_t);
int       iswlower(wint_t);
int       iswlower_l(wint_t, locale_t);
int       iswprint(wint_t);
int       iswprint_l(wint_t, locale_t);
int       iswpunct(wint_t);
int       iswpunct_l(wint_t, locale_t);
int       iswspace(wint_t);
int       iswspace_l(wint_t, locale_t);
int       iswupper(wint_t);
int       iswupper_l(wint_t, locale_t);
int       iswxdigit(wint_t);
int       iswxdigit_l(wint_t, locale_t);
wint_t    towctrans(wint_t, wctrans_t);
wint_t    towctrans_l(wint_t, wctrans_t, locale_t);
wint_t    towlower(wint_t);
wint_t    towlower_l(wint_t, locale_t);
wint_t    towupper(wint_t);
wint_t    towupper_l(wint_t, locale_t);
wctrans_t wctrans(const char *);
wctrans_t wctrans_l(const char *, locale_t);
wctype_t  wctype(const char *);
wctype_t  wctype_l(const char *, locale_t);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;ctype.h&gt;</b></i>, <i><b>&lt;locale.h&gt;</b></i>, <i><b>&lt;stdarg.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;stdio.h&gt;</b></i>, <i><b>&lt;stdlib.h&gt;</b></i>, <i><b>&lt;string.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>iswalnum</i>()</i>, <i><i>iswalpha</i>()</i>, <i><i>iswblank</i>()</i>, <i><i>iswcntrl</i>()</i>, <i><i>iswctype</i>()</i>, <i><i>iswdigit</i>()</i>, <i><i>iswgraph</i>()</i>, <i><i>iswlower</i>()</i>, <i><i>iswprint</i>()</i>, <i><i>iswpunct</i>()</i>, <i><i>iswspace</i>()</i>, <i><i>iswupper</i>()</i>, <i><i>iswxdigit</i>()</i>, <i><i>setlocale</i>()</i>, <i><i>towctrans</i>()</i>, <i><i>towlower</i>()</i>, <i><i>towupper</i>()</i>, <i><i>wctrans</i>()</i>, <i><i>wctype</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
