---
title: "_longjmp(3)"
name: "_longjmp"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_longjmp/"
description: "_longjmp, _setjmp – non-local goto"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>_longjmp, _setjmp – non-local goto</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;setjmp.h&gt;
void _longjmp(jmp_buf env, int val);
int _setjmp(jmp_buf env);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>_longjmp</i>() and <i>_setjmp</i>() functions shall be equivalent to <i>longjmp</i>() and <i>setjmp</i>(), respectively, with the additional restriction that <i>_longjmp</i>() and <i>_setjmp</i>() shall not manipulate the signal mask.</p>
<p>If <i>_longjmp</i>() is called even though <i>env</i> was never initialized by a call to <i>_setjmp</i>(), or when the last such call was in a function that has since returned, the results are undefined.</p> <h2>RETURN VALUE</h2>
<p>Refer to <i><i>longjmp</i>()</i> and <i><i>setjmp</i>()</i>.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>If <i>_longjmp</i>() is executed and the environment in which <i>_setjmp</i>() was executed no longer exists, errors can occur. The conditions under which the environment of the <i>_setjmp</i>() no longer exists include exiting the function that contains the <i>_setjmp</i>() call, and exiting an inner block with temporary storage. This condition might not be detectable, in which case the <i>_longjmp</i>() occurs and, if the environment no longer exists, the contents of the temporary storage of an inner block are unpredictable. This condition might also cause unexpected process termination. If the function has returned, the results are undefined.</p>
<p>Passing <i>longjmp</i>() a pointer to a buffer not created by <i>setjmp</i>(), passing <i>_longjmp</i>() a pointer to a buffer not created by <i>_setjmp</i>(), passing <i>siglongjmp</i>() a pointer to a buffer not created by <i>sigsetjmp</i>(), or passing any of these three functions a buffer that has been modified by the user can cause all the problems listed above, and more.</p>
<p>The <i>_longjmp</i>() and <i>_setjmp</i>() functions are included to support programs written to historical system interfaces. New applications should use <i>siglongjmp</i>() and <i>sigsetjmp</i>() respectively.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>_longjmp</i>() and <i>_setjmp</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>longjmp</i>()</i>, <i><i>setjmp</i>()</i>, <i><i>siglongjmp</i>()</i>, <i><i>sigsetjmp</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;setjmp.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
