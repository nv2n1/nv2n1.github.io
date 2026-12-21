---

title: "write(1)"
name: "write"
section: "1"
letter: "w"
url: "/docs/linux/man/1-write/"
description: "write – write to another user"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>write – write to another user</p> <h2>SYNOPSIS</h2>
<pre><code>write user_name [terminal]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>write</i> utility shall read lines from the standard input and write them to the terminal of the specified user. When first invoked, it shall write the message:</p>
 <pre><b>Message from </b><i>sender-login-id</i> (<i>sending-terminal</i>) <b>[</b><i>date</i><b>]</b>...</pre> <p>to <i>user_name</i>. When it has successfully completed the connection, the sender's terminal shall be alerted twice to indicate that what the sender is typing is being written to the recipient's terminal.</p>
<p>If the recipient wants to reply, this can be accomplished by typing:</p>
 <pre>write <i>sender-login-id </i><b>[</b><i>sending-terminal</i><b>]</b></pre> <p>upon receipt of the initial message. Whenever a line of input as delimited by an NL, EOF, or EOL special character (see the Base Definitions volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>) is accumulated while in canonical input mode, the accumulated data shall be written on the other user's terminal. Characters shall be processed as follows:</p>
<dl> 
<dt> *</dt> 
<dd>Typing &lt;alert&gt; shall write the &lt;alert&gt; character to the recipient's terminal.</dd> 
<dt> *</dt> 
<dd>Typing the erase and kill characters shall affect the sender's terminal in the manner described by the <b>termios</b> interface in the Base Definitions volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>.</dd> 
<dt> *</dt> 
<dd>Typing the interrupt or end-of-file characters shall cause <i>write</i> to write an appropriate message (<b>&quot;EOT\n&quot;</b> in the POSIX locale) to the recipient's terminal and exit.</dd> 
<dt> *</dt> 
<dd>Typing characters from <i>LC_CTYPE</i> classifications <b>print</b> or <b>space</b> shall cause those characters to be sent to the recipient's terminal.</dd> 
<dt> *</dt> 
<dd>When and only when the <i>stty</i> <b>iexten</b> local mode is enabled, the existence and processing of additional special control characters and multi-byte or single-byte functions is implementation-defined.</dd> 
<dt> *</dt> 
<dd>Typing other non-printable characters shall cause implementation-defined sequences of printable characters to be written to the recipient's terminal.</dd>
</dl>
<p>To write to a user who is logged in more than once, the <i>terminal</i> argument can be used to indicate which terminal to write to; otherwise, the recipient's terminal is selected in an implementation-defined manner and an informational message is written to the sender's standard output, indicating which terminal was chosen.</p>
<p>Permission to be a recipient of a <i>write</i> message can be denied or granted by use of the <i>mesg</i> utility. However, a user's privilege may further constrain the domain of accessibility of other users' terminals. The <i>write</i> utility shall fail when the user lacks appropriate privileges to perform the requested action.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>user_name</i></dt> 
<dd>Login name of the person to whom the message shall be written. The application shall ensure that this operand is of the form returned by the <i>who</i> utility.</dd> 
<dt><i>terminal</i></dt> 
<dd>Terminal identification in the same format provided by the <i>who</i> utility.</dd>
</dl> <h2>STDIN</h2>
<p>Lines to be copied to the recipient's terminal are read from standard input.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>write</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files). If the recipient's locale does not use an <i>LC_CTYPE</i> equivalent to the sender's, the results are undefined.</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error and informative messages written to standard output.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>If an interrupt signal is received, <i>write</i> shall write an appropriate message on the recipient's terminal and exit with a status of zero. It shall take the standard action for all other signals.</p> <h2>STDOUT</h2>
<p>An informational message shall be written to standard output if a recipient is logged in more than once.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>The recipient's terminal is used for output.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>The addressed user is not logged on or the addressed user denies permission.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>talk</i> utility is considered by some users to be a more usable utility on full-screen terminals.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>write</i> utility was included in this volume of POSIX.1‐2017 since it can be implemented on all terminal types. The standard developers considered the <i>talk</i> utility, which cannot be implemented on certain terminals, to be a ``better'' communications interface. Both of these programs are in widespread use on historical implementations. Therefore, the standard developers decided that both utilities should be specified.</p>
<p>The format of the terminal name is unspecified, but the descriptions of <i>ps</i>, <i>talk</i>, <i>who</i>, and <i>write</i> require that they all use or accept the same format.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mesg</i></i>, <i><i>talk</i></i>, <i><i>who</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Chapter 11</i>, <i>General Terminal Interface</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
