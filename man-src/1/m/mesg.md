---

title: "mesg(1)"
name: "mesg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mesg/"
description: "mesg – permit or deny messages"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mesg – permit or deny messages</p> <h2>SYNOPSIS</h2>
<pre><code>mesg [y|n]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mesg</i> utility shall control whether other users are allowed to send messages via <i>write</i>, <i>talk</i>, or other utilities to a terminal device. The terminal device affected shall be determined by searching for the first terminal in the sequence of devices associated with standard input, standard output, and standard error, respectively. With no arguments, <i>mesg</i> shall report the current state without changing it. Processes with appropriate privileges may be able to send messages to the terminal independent of the current state.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported in the POSIX locale:</p>
<dl> 
<dt><i>y</i></dt> 
<dd>Grant permission to other users to send messages to the terminal device.</dd> 
<dt><i>n</i></dt> 
<dd>Deny permission to other users to send messages to the terminal device.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>mesg</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written (by <i>mesg</i>) to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>If no operand is specified, <i>mesg</i> shall display the current terminal state in an unspecified format.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Receiving messages is allowed.</dd> 
<dt> 1</dt> 
<dd>Receiving messages is not allowed.</dd> 
<dt>&gt;1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The mechanism by which the message status of the terminal is changed is unspecified. Therefore, unspecified actions may cause the status of the terminal to change after <i>mesg</i> has successfully completed. These actions may include, but are not limited to: another invocation of the <i>mesg</i> utility, login procedures; invocation of the <i>stty</i> utility, invocation of the <i>chmod</i> utility or <i>chmod</i>() function, and so on.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The terminal changed by <i>mesg</i> is that associated with the standard input, output, or error, rather than the controlling terminal for the session. This is because users logged in more than once should be able to change any of their login terminals without having to stop the job running in those sessions. This is not a security problem involving the terminals of other users because appropriate privileges would be required to affect the terminal of another user.</p>
<p>The method of checking each of the first three file descriptors in sequence until a terminal is found was adopted from System V.</p>
<p>The file <b>/dev/tty</b> is not specified for the terminal device because it was thought to be too restrictive. Typical environment changes for the <i>n</i> operand are that write permissions are removed for <i>others</i> and <i>group</i> from the appropriate device. It was decided to leave the actual description of what is done as unspecified because of potential differences between implementations.</p>
<p>The format for standard output is unspecified because of differences between historical implementations. This output is generally not useful to shell scripts (they can use the exit status), so exact parsing of the output is unnecessary.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>talk</i></i>, <i><i>write</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
