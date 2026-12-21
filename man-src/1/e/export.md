---

title: "export(1)"
name: "export"
section: "1"
letter: "e"
url: "/docs/linux/man/1-export/"
description: "export – set the export attribute for variables"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>export – set the export attribute for variables</p> <h2>SYNOPSIS</h2>
<pre><code>export name[=word]...
export -p</code></pre><h2>DESCRIPTION</h2>
<p>The shell shall give the <i>export</i> attribute to the variables corresponding to the specified <i>name</i>s, which shall cause them to be in the environment of subsequently executed commands. If the name of a variable is followed by =<i>word</i>, then the value of that variable shall be set to <i>word</i>.</p>
<p>The <i>export</i> special built-in shall support the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>When <b>-p</b> is specified, <i>export</i> shall write to the standard output the names and values of all exported variables, in the following format:</p>
 <pre>&quot;export %s=%s\n&quot;, &lt;<i>name</i>&gt;, &lt;<i>value</i>&gt;</pre> <p>if <i>name</i> is set, and:</p>
 <pre>&quot;export %s\n&quot;, &lt;<i>name</i>&gt;</pre> <p>if <i>name</i> is unset.</p>
<p>The shell shall format the output, including the proper use of quoting, so that it is suitable for reinput to the shell as commands that achieve the same exporting results, except:</p>
<dl> 
<dt> 1.</dt> 
<dd>Read-only variables with values cannot be reset.</dd> 
<dt> 2.</dt> 
<dd>Variables that were unset at the time they were output need not be reset to the unset state if a value is assigned to the variable between the time the state was saved and the time at which the saved output is reinput to the shell.</dd>
</dl>
<p>When no arguments are given, the results are unspecified.</p> <h2>OPTIONS</h2>
<p>See the DESCRIPTION.</p> <h2>OPERANDS</h2>
<p>See the DESCRIPTION.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>None.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>See the DESCRIPTION.</p> <h2>STDERR S</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt> 0</dt> 
<dd>All <i>name</i> operands were successfully exported.</dd> 
<dt>&gt;0</dt> 
<dd>At least one <i>name</i> could not be exported, or the <b>-p</b> option was specified and an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Note that, unless <i>X</i> was previously marked readonly, the value of <b>&quot;$?&quot;</b> after:</p>
 <pre>export X=$(false)</pre> <p>will be 0 (because <i>export</i> successfully set <i>X</i> to the empty string) and that execution continues, even if <i>set</i> <b>-e</b> is in effect. In order to detect command substitution failures, a user must separate the assignment from the export, as in:</p>
 <pre>X=$(false)
export X</pre> <h2>EXAMPLES</h2>
<p>Export <i>PWD</i> and <i>HOME</i> variables:</p>
 <pre>export PWD HOME</pre> <p>Set and export the <i>PATH</i> variable:</p>
 <pre>export PATH=/local/bin:$PATH</pre> <p>Save and restore all exported variables:</p>
 <pre>export -p &gt; <i>temp-file</i>
unset <i>a lot of variables</i>
... <i>processing</i>
. <i>temp-file</i></pre> <h2>RATIONALE</h2>
<p>Some historical shells use the no-argument case as the functional equivalent of what is required here with <b>-p</b>. This feature was left unspecified because it is not historical practice in all shells, and some scripts may rely on the now-unspecified results on their implementations. Attempts to specify the <b>-p</b> output as the default case were unsuccessful in achieving consensus. The <b>-p</b> option was added to allow portable access to the values that can be saved and then later restored using; for example, a <i>dot</i> script.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
