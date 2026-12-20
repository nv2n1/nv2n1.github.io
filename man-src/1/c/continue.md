---
title: "continue(1)"
name: "continue"
section: "1"
letter: "c"
url: "/docs/linux/man/1-continue/"
description: "continue – continue for, while, or until loop"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>continue – continue for, while, or until loop</p> <h2>SYNOPSIS</h2>
<pre><code>continue [n]</code></pre><h2>DESCRIPTION</h2>
<p>If <i>n</i> is specified, the <i>continue</i> utility shall return to the top of the <i>n</i>th enclosing <b>for</b>, <b>while</b>, or <b>until</b> loop. If <i>n</i> is not specified, <i>continue</i> shall behave as if <i>n</i> was specified as 1. Returning to the top of the loop involves repeating the condition list of a <b>while</b> or <b>until</b> loop or performing the next assignment of a <b>for</b> loop, and re-executing the loop if appropriate.</p>
<p>The value of <i>n</i> is a positive decimal integer. If <i>n</i> is greater than the number of enclosing loops, the outermost enclosing loop shall be used. If there is no enclosing loop, the behavior is unspecified.</p>
<p>The meaning of ``enclosing'' shall be as specified in the description of the <i>break</i> utility.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>See the DESCRIPTION.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>None.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>The <i>n</i> value was not an unsigned decimal integer greater than or equal to 1.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<pre>for i in *
do
    if test -d &quot;$i&quot;
    then continue
    fi
    printf '&quot;%s&quot; is not a directory.\n' &quot;$i&quot;
done</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
