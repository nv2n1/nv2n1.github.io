---

title: "times(1)"
name: "times"
section: "1"
letter: "t"
url: "/docs/linux/man/1-times/"
description: "times – write process times"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>times – write process times</p> <h2>SYNOPSIS</h2>
<pre><code>times</code></pre><h2>DESCRIPTION</h2>
<p>The <i>times</i> utility shall write the accumulated user and system times for the shell and for all of its child processes, in the following POSIX locale format:</p>
 <pre>&quot;%dm%fs %dm%fs\n%dm%fs %dm%fs\n&quot;, &lt;<i>shell user minutes</i>&gt;,
    &lt;<i>shell user seconds</i>&gt;, &lt;<i>shell system minutes</i>&gt;,
    &lt;<i>shell system seconds</i>&gt;, &lt;<i>children user minutes</i>&gt;,
    &lt;<i>children user seconds</i>&gt;, &lt;<i>children system minutes</i>&gt;,
    &lt;<i>children system seconds</i>&gt;</pre> <p>The four pairs of times shall correspond to the members of the <i>&lt;sys/times.h&gt;</i> <b>tms</b> structure (defined in the Base Definitions volume of POSIX.1‐2017, <i>Chapter 13</i>, <i>Headers</i>) as returned by <i>times</i>(): <i>tms_utime</i>, <i>tms_stime</i>, <i>tms_cutime</i>, and <i>tms_cstime</i>, respectively.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>None.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>None.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>See the DESCRIPTION.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<pre><b>$</b> times
<b>0m0.43s 0m1.11s</b>
<b>8m44.18s 1m43.23s</b></pre> <h2>RATIONALE</h2>
<p>The <i>times</i> special built-in from the Single UNIX Specification is now required for all conforming shells.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_times.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
