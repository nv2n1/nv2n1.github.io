---

title: "eval(1)"
name: "eval"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eval/"
description: "eval – construct command by concatenating arguments"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>eval – construct command by concatenating arguments</p> <h2>SYNOPSIS</h2>
<pre><code>eval [argument...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>eval</i> utility shall construct a command by concatenating <i>argument</i>s together, separating each with a &lt;space&gt; character. The constructed command shall be read and executed by the shell.</p> <h2>OPTIONS</h2>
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
<p>If there are no <i>argument</i>s, or only null <i>argument</i>s, <i>eval</i> shall return a zero exit status; otherwise, it shall return the exit status of the command defined by the string of concatenated <i>argument</i>s separated by &lt;space&gt; characters, or a non-zero exit status if the concatenation could not be parsed as a command and the shell is interactive (and therefore did not abort).</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Since <i>eval</i> is not required to recognize the <b>&quot;--&quot;</b> end of options delimiter, in cases where the argument(s) to <i>eval</i> might begin with <b>'-'</b> it is recommended that the first argument is prefixed by a string that will not alter the commands to be executed, such as a &lt;space&gt; character:</p>
 <pre>eval &quot; $commands&quot;</pre> <p>or:</p>
 <pre>eval &quot; $(some_command)&quot;</pre> <h2>EXAMPLES</h2>
<pre>foo=10 x=foo
y='$'$x
echo $y
<b>$foo</b>
eval y='$'$x
echo $y
<b>10</b></pre> <h2>RATIONALE</h2>
<p>This standard allows, but does not require, <i>eval</i> to recognize <b>&quot;--&quot;</b>. Although this means applications cannot use <b>&quot;--&quot;</b> to protect against options supported as an extension (or errors reported for unsupported options), the nature of the <i>eval</i> utility is such that other means can be used to provide this protection (see APPLICATION USAGE above).</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
