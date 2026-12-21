---

title: "readonly(1)"
name: "readonly"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readonly/"
description: "readonly – set the readonly attribute for variables"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>readonly – set the readonly attribute for variables</p> <h2>SYNOPSIS</h2>
<pre><code>readonly name[=word]...
readonly -p</code></pre><h2>DESCRIPTION</h2>
<p>The variables whose <i>name</i>s are specified shall be given the <i>readonly</i> attribute. The values of variables with the <i>readonly</i> attribute cannot be changed by subsequent assignment, nor can those variables be unset by the <i>unset</i> utility. If the name of a variable is followed by =<i>word</i>, then the value of that variable shall be set to <i>word</i>.</p>
<p>The <i>readonly</i> special built-in shall support the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>When <b>-p</b> is specified, <i>readonly</i> writes to the standard output the names and values of all read-only variables, in the following format:</p>
 <pre>&quot;readonly %s=%s\n&quot;, &lt;<i>name</i>&gt;, &lt;<i>value</i>&gt;</pre> <p>if <i>name</i> is set, and</p>
 <pre>&quot;readonly %s\n&quot;, &lt;<i>name</i>&gt;</pre> <p>if <i>name</i> is unset.</p>
<p>The shell shall format the output, including the proper use of quoting, so that it is suitable for reinput to the shell as commands that achieve the same value and <i>readonly</i> attribute-setting results in a shell execution environment in which:</p>
<dl> 
<dt> 1.</dt> 
<dd>Variables with values at the time they were output do not have the <i>readonly</i> attribute set.</dd> 
<dt> 2.</dt> 
<dd>Variables that were unset at the time they were output do not have a value at the time at which the saved output is reinput to the shell.</dd>
</dl>
<p>When no arguments are given, the results are unspecified.</p> <h2>OPTIONS</h2>
<p>See the DESCRIPTION.</p> <h2>OPERANDS</h2>
<p>See the DESCRIPTION.</p> <h2>STDIN</h2>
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
<dd>All <i>name</i> operands were successfully marked readonly.</dd> 
<dt>&gt;0</dt> 
<dd>At least one <i>name</i> could not be marked readonly, or the <b>-p</b> option was specified and an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<pre>readonly HOME PWD</pre> <h2>RATIONALE</h2>
<p>Some historical shells preserve the <i>readonly</i> attribute across separate invocations. This volume of POSIX.1‐2017 allows this behavior, but does not require it.</p>
<p>The <b>-p</b> option allows portable access to the values that can be saved and then later restored using, for example, a <i>dot</i> script. Also see the RATIONALE for <i><i>export</i></i> for a description of the no-argument and <b>-p</b> output cases and a related example.</p>
<p>Read-only functions were considered, but they were omitted as not being historical practice or particularly useful. Furthermore, functions must not be read-only across invocations to preclude ``spoofing'' (spoofing is the term for the practice of creating a program that acts like a well-known utility with the intent of subverting the real intent of the user) of administrative or security-relevant (or security-conscious) shell scripts.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
