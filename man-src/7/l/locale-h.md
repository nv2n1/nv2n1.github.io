---
title: "locale.h(7)"
name: "locale-h"
section: "7"
letter: "l"
url: "/docs/linux/man/7-locale-h/"
description: "locale.h – category macros"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>locale.h – category macros</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;locale.h&gt;</i> header shall define the <b>lconv</b> structure, which shall include at least the following members. (See the definitions of <i>LC_MONETARY</i> in <i>Section 7.3.3</i>, <i>LC_MONETARY</i> and <i>Section 7.3.4</i>, <i>LC_NUMERIC</i>.)</p>
 <pre>char    *currency_symbol
char    *decimal_point
char     frac_digits
char    *grouping
char    *int_curr_symbol
char     int_frac_digits
char     int_n_cs_precedes
char     int_n_sep_by_space
char     int_n_sign_posn
char     int_p_cs_precedes
char     int_p_sep_by_space
char     int_p_sign_posn
char    *mon_decimal_point
char    *mon_grouping
char    *mon_thousands_sep
char    *negative_sign
char     n_cs_precedes
char     n_sep_by_space
char     n_sign_posn
char    *positive_sign
char     p_cs_precedes
char     p_sep_by_space
char     p_sign_posn
char    *thousands_sep</pre> <p>The <i>&lt;locale.h&gt;</i> header shall define NULL (as described in <i>&lt;stddef.h&gt;</i>) and at least the following as macros:</p>

<pre>LC_ALL
LC_COLLATE
LC_CTYPE
LC_MESSAGES
LC_MONETARY
LC_NUMERIC
LC_TIME</pre>
<p>which shall expand to integer constant expressions with distinct values for use as the first argument to the <i>setlocale</i>() function.</p>
<p>Additional macro definitions, beginning with the characters <i>LC_</i> and an uppercase letter, may also be specified by the implementation.</p>
<p>The <i>&lt;locale.h&gt;</i> header shall contain at least the following macros representing bitmasks for use with the <i>newlocale</i>() function for each supported locale category: LC_COLLATE_MASK LC_CTYPE_MASK LC_MESSAGES_MASK LC_MONETARY_MASK LC_NUMERIC_MASK LC_TIME_MASK</p>
<p>In addition, a macro to set the bits for all categories set shall be defined: LC_ALL_MASK</p>
<p>The <i>&lt;locale.h&gt;</i> header shall define LC_GLOBAL_LOCALE, a special locale object descriptor used by the <i>duplocale</i>() and <i>uselocale</i>() functions.</p>
<p>The <i>&lt;locale.h&gt;</i> header shall define the <b>locale_t</b> type, representing a locale object.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided for use with ISO C standard compilers.</p>
 <pre>locale_t      duplocale(locale_t);
void          freelocale(locale_t);
struct lconv *localeconv(void);
locale_t      newlocale(int, const char *, locale_t);
char         *setlocale(int, const char *);
locale_t      uselocale (locale_t);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>It is suggested that each category macro name for use in <i>setlocale</i>() have a corresponding macro name ending in <i>_MASK</i> for use in <i>newlocale</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 8</i>, <i>Environment Variables</i>, <i><b>&lt;stddef.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>duplocale</i>()</i>, <i><i>freelocale</i>()</i>, <i><i>localeconv</i>()</i>, <i><i>newlocale</i>()</i>, <i><i>setlocale</i>()</i>, <i><i>uselocale</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
