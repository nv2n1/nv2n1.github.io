---

title: "exit(1)"
name: "exit"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exit/"
description: "exit – cause the shell to exit"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>exit – cause the shell to exit</p> <h2>SYNOPSIS</h2>
<pre><code>exit [n]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>exit</i> utility shall cause the shell to exit from its current execution environment with the exit status specified by the unsigned decimal integer <i>n</i>. If the current execution environment is a subshell environment, the shell shall exit from the subshell environment with the specified exit status and continue in the environment from which that subshell environment was invoked; otherwise, the shell utility shall terminate with the specified exit status. If <i>n</i> is specified, but its value is not between 0 and 255 inclusively, the exit status is undefined.</p>
<p>A <i>trap</i> on <b>EXIT</b> shall be executed before the shell terminates, except when the <i>exit</i> utility is invoked in that <i>trap</i> itself, in which case the shell shall exit immediately.</p> <h2>OPTIONS</h2>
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
<p>The exit status shall be <i>n</i>, if specified, except that the behavior is unspecified if <i>n</i> is not an unsigned decimal integer or is greater than 255. Otherwise, the value shall be the exit value of the last command executed, or zero if no command was executed. When <i>exit</i> is executed in a <i>trap</i> action, the last command is considered to be the command that executed immediately preceding the <i>trap</i> action.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>Exit with a <i>true</i> value:</p>
 <pre>exit 0</pre> <p>Exit with a <i>false</i> value:</p>
 <pre>exit 1</pre> <p>Propagate error handling from within a subshell:</p>
 <pre>(
    command1 || exit 1
    command2 || exit 1
    exec command3
) &gt; outputfile || exit 1
echo &quot;outputfile created successfully&quot;</pre> <h2>RATIONALE</h2>
<p>As explained in other sections, certain exit status values have been reserved for special uses and should be used by applications only for those purposes:</p>
<dl> 
<dt> 126</dt> 
<dd>A file to be executed was found, but it was not an executable utility.</dd> 
<dt> 127</dt> 
<dd>A utility to be executed was not found.</dd> 
<dt>&gt;128</dt> 
<dd>A command was interrupted by a signal.</dd>
</dl>
<p>The behavior of <i>exit</i> when given an invalid argument or unknown option is unspecified, because of differing practices in the various historical implementations. A value larger than 255 might be truncated by the shell, and be unavailable even to a parent process that uses <i>waitid</i>() to get the full exit value. It is recommended that implementations that detect any usage error should cause a non-zero exit status (or, if the shell is interactive and the error does not cause the shell to abort, store a non-zero value in <b>&quot;$?&quot;</b>), but even this was not done historically in all shells.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
