---

title: "unset(1)"
name: "unset"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unset/"
description: "unset – unset values and attributes of variables and functions"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>unset – unset values and attributes of variables and functions</p> <h2>SYNOPSIS</h2>
<pre><code>unset [-fv] name...</code></pre><h2>DESCRIPTION</h2>
<p>Each variable or function specified by <i>name</i> shall be unset.</p>
<p>If <b>-v</b> is specified, <i>name</i> refers to a variable name and the shell shall unset it and remove it from the environment. Read-only variables cannot be unset.</p>
<p>If <b>-f</b> is specified, <i>name</i> refers to a function and the shell shall unset the function definition.</p>
<p>If neither <b>-f</b> nor <b>-v</b> is specified, <i>name</i> refers to a variable; if a variable by that name does not exist, it is unspecified whether a function by that name, if any, shall be unset.</p>
<p>Unsetting a variable or function that was not previously set shall not be considered an error and does not cause the shell to abort.</p>
<p>The <i>unset</i> special built-in shall support the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>Note that:</p>
 <pre>VARIABLE=</pre> <p>is not equivalent to an <i>unset</i> of <b>VARIABLE</b>; in the example, <b>VARIABLE</b> is set to <b>&quot;&quot;</b>. Also, the variables that can be <i>unset</i> should not be misinterpreted to include the special parameters (see <i>Section 2.5.2</i>, <i>Special Parameters</i>).</p> <h2>OPTIONS</h2>
<p>See the DESCRIPTION.</p> <h2>OPERANDS</h2>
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
<dd>All <i>name</i> operands were successfully unset.</dd> 
<dt>&gt;0</dt> 
<dd>At least one <i>name</i> could not be unset.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>Unset <i>VISUAL</i> variable:</p>
 <pre>unset -v VISUAL</pre> <p>Unset the functions <b>foo</b> and <b>bar</b>:</p>
 <pre>unset -f foo bar</pre> <h2>RATIONALE</h2>
<p>Consideration was given to omitting the <b>-f</b> option in favor of an <i>unfunction</i> utility, but the standard developers decided to retain historical practice.</p>
<p>The <b>-v</b> option was introduced because System V historically used one name space for both variables and functions. When <i>unset</i> is used without options, System V historically unset either a function or a variable, and there was no confusion about which one was intended. A portable POSIX application can use <i>unset</i> without an option to unset a variable, but not a function; the <b>-f</b> option must be used.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
