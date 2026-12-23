---
title: "_toupper(3)"
name: "_toupper"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_toupper/"
description: "_toupper – transliterate lowercase characters to uppercase"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>_toupper – transliterate lowercase characters to uppercase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
int _toupper(int c);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>_toupper</i>() macro shall be equivalent to <i>toupper</i>() except that the application shall ensure that the argument <i>c</i> is a lowercase letter.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>_toupper</i>() shall return the uppercase letter corresponding to the argument passed.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications should use the <i>toupper</i>() function instead of the obsolescent <i>_toupper</i>() function.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>_toupper</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>islower</i>()</i>, <i><i>toupper</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 7</i>, <i>Locale</i>, <i><b>&lt;ctype.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
