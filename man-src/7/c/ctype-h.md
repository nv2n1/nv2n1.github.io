---
title: "ctype.h(7)"
name: "ctype-h"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctype-h/"
description: "ctype.h – character types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ctype.h – character types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;ctype.h&gt;</i> header shall define the <b>locale_t</b> type as described in <i>&lt;locale.h&gt;</i>, representing a locale object.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers.</p>
 <pre>int   isalnum(int);
int   isalnum_l(int, locale_t);
int   isalpha(int);
int   isalpha_l(int, locale_t);
int   isascii(int);
int   isblank(int);
int   isblank_l(int, locale_t);
int   iscntrl(int);
int   iscntrl_l(int, locale_t);
int   isdigit(int);
int   isdigit_l(int, locale_t);
int   isgraph(int);
int   isgraph_l(int, locale_t);
int   islower(int);
int   islower_l(int, locale_t);
int   isprint(int);
int   isprint_l(int, locale_t);
int   ispunct(int);
int   ispunct_l(int, locale_t);
int   isspace(int);
int   isspace_l(int, locale_t);
int   isupper(int);
int   isupper_l(int, locale_t);
int   isxdigit(int);
int   isxdigit_l(int, locale_t);
int   toascii(int);
int   tolower(int);
int   tolower_l(int, locale_t);
int   toupper(int);
int   toupper_l(int, locale_t);</pre> <p>The <i>&lt;ctype.h&gt;</i> header shall define the following as macros:</p>
 <pre>int   _toupper(int);
int   _tolower(int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;locale.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>isalnum</i>()</i>, <i><i>isalpha</i>()</i>, <i><i>isascii</i>()</i>, <i><i>isblank</i>()</i>, <i><i>iscntrl</i>()</i>, <i><i>isdigit</i>()</i>, <i><i>isgraph</i>()</i>, <i><i>islower</i>()</i>, <i><i>isprint</i>()</i>, <i><i>ispunct</i>()</i>, <i><i>isspace</i>()</i>, <i><i>isupper</i>()</i>, <i><i>isxdigit</i>()</i>, <i><i>mblen</i>()</i>, <i><i>mbstowcs</i>()</i>, <i><i>mbtowc</i>()</i>, <i><i>setlocale</i>()</i>, <i><i>toascii</i>()</i>, <i><i>tolower</i>()</i>, <i><i>_tolower</i>()</i>, <i><i>toupper</i>()</i>, <i><i>_toupper</i>()</i>, <i><i>wcstombs</i>()</i>, <i><i>wctomb</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
