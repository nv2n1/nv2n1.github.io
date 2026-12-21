---
title: "colon(1)"
name: "colon"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colon/"
description: "colon – null utility"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>colon – null utility</p> <h2>SYNOPSIS</h2>
<pre><code>: [argument...]</code></pre><h2>DESCRIPTION</h2>
<p>This utility shall only expand command <i>argument</i>s. It is used when a command is needed, as in the <b>then</b> condition of an <b>if</b> command, but nothing is to be done by the command.</p> <h2>OPTIONS</h2>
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
<p>Zero.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<pre>: ${X=abc}
if     false
then   :
else   echo $X
fi
<b>abc</b></pre>
<p>As with any of the special built-ins, the null utility can also have variable assignments and redirections associated with it, such as:</p>
 <pre>x=y : &gt; z</pre> <p>which sets variable <i>x</i> to the value <i>y</i> (so that it persists after the null utility completes) and creates or truncates file <b>z</b>.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
