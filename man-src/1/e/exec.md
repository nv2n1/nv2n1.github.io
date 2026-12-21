---

title: "exec(1)"
name: "exec"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exec/"
description: "exec – execute commands and open, close, or copy file descriptors"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>exec – execute commands and open, close, or copy file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>exec [command [argument...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>exec</i> utility shall open, close, and/or copy file descriptors as specified by any redirections as part of the command.</p>
<p>If <i>exec</i> is specified without <i>command</i> or <i>argument</i>s, and any file descriptors with numbers greater than 2 are opened with associated redirection statements, it is unspecified whether those file descriptors remain open when the shell invokes another utility. Scripts concerned that child shells could misuse open file descriptors can always close them explicitly, as shown in one of the following examples.</p>
<p>If <i>exec</i> is specified with <i>command</i>, it shall replace the shell with <i>command</i> without creating a new process. If <i>argument</i>s are specified, they shall be arguments to <i>command</i>. Redirection affects the current shell execution environment.</p> <h2>OPTIONS</h2>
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
<p>If <i>command</i> is specified, <i>exec</i> shall not return to the shell; rather, the exit status of the process shall be the exit status of the program implementing <i>command</i>, which overlaid the shell. If <i>command</i> is not found, the exit status shall be 127. If <i>command</i> is found, but it is not an executable utility, the exit status shall be 126. If a redirection error occurs (see <i>Section 2.8.1</i>, <i>Consequences of Shell Errors</i>), the shell shall exit with a value in the range 1-125. Otherwise, <i>exec</i> shall return a zero exit status.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>Open <i>readfile</i> as file descriptor 3 for reading:</p>
 <pre>exec 3&lt; readfile</pre> <p>Open <i>writefile</i> as file descriptor 4 for writing:</p>
 <pre>exec 4&gt; writefile</pre> <p>Make file descriptor 5 a copy of file descriptor 0:</p>
 <pre>exec 5&lt;&amp;0</pre> <p>Close file descriptor 3:</p>
 <pre>exec 3&lt;&amp;-</pre> <p>Cat the file <b>maggie</b> by replacing the current shell with the <i>cat</i> utility:</p>
 <pre>exec cat maggie</pre> <h2>RATIONALE</h2>
<p>Most historical implementations were not conformant in that:</p>
 <pre>foo=bar exec cmd</pre> <p>did not pass <b>foo</b> to <b>cmd</b>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
