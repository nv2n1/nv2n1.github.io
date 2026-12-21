---

title: "return(1)"
name: "return"
section: "1"
letter: "r"
url: "/docs/linux/man/1-return/"
description: "return – return from a function or dot script"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>return – return from a function or dot script</p> <h2>SYNOPSIS</h2>
<pre><code>return [n]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>return</i> utility shall cause the shell to stop executing the current function or <i>dot</i> script. If the shell is not currently executing a function or <i>dot</i> script, the results are unspecified.</p> <h2>OPTIONS</h2>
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
<p>The value of the special parameter <b>'?'</b> shall be set to <i>n</i>, an unsigned decimal integer, or to the exit status of the last command executed if <i>n</i> is not specified. If <i>n</i> is not an unsigned decimal integer, or is greater than 255, the results are unspecified. When <i>return</i> is executed in a <i>trap</i> action, the last command is considered to be the command that executed immediately preceding the <i>trap</i> action.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The behavior of <i>return</i> when not in a function or <i>dot</i> script differs between the System V shell and the KornShell. In the System V shell this is an error, whereas in the KornShell, the effect is the same as <i>exit</i>.</p>
<p>The results of returning a number greater than 255 are undefined because of differing practices in the various historical implementations. Some shells AND out all but the low-order 8 bits; others allow larger values, but not of unlimited size.</p>
<p>See the discussion of appropriate exit status values under <i><i>exit</i></i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.9.5</i>, <i>Function Definition Command</i>, <i>Section 2.14</i>, <i>Special Built-In Utilities</i>, <i><i>dot</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
