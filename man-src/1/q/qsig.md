---

title: "qsig(1)"
name: "qsig"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsig/"
description: "qsig – signal batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qsig – signal batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qsig [-s signal] job_identifier...</code></pre><h2>DESCRIPTION</h2>
<p>To signal a batch job is to send a signal to the session leader of the batch job. A batch job is signaled by sending a request to the batch server that manages the batch job. The <i>qsig</i> utility is a user-accessible batch client that requests the signaling of a batch job.</p>
<p>The <i>qsig</i> utility shall signal those batch jobs for which a batch <i>job_identifier</i> is presented to the utility. The <i>qsig</i> utility shall not signal any batch jobs whose batch <i>job_identifier</i>s are not presented to the utility.</p>
<p>The <i>qsig</i> utility shall signal batch jobs in the order in which the corresponding batch <i>job_identifier</i>s are presented to the utility. If the <i>qsig</i> utility fails to process a batch <i>job_identifier</i> successfully, the utility shall proceed to process the remaining batch <i>job_identifier</i>s, if any.</p>
<p>The <i>qsig</i> utility shall signal batch jobs by sending a <i>Signal Job Request</i> to the batch server that manages the batch job.</p>
<p>For each successfully processed batch <i>job_identifier</i>, the <i>qsig</i> utility shall have received a completion reply to each <i>Signal Job Request</i> sent to a batch server at the time the utility exits.</p> <h2>OPTIONS</h2>
<p>The <i>qsig</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported by the implementation:</p>
<dl> 
<dt><b>-s </b><i>signal</i></dt> 
<dd>Define the signal to be sent to the batch job.</dd>
</dl> <p>The <i>qsig</i> utility shall accept a <i>signal</i> option-argument that is either a symbolic signal name or an unsigned integer signal number (see the POSIX.1‐1990 standard, Section 3.3.1.1). The <i>qsig</i> utility shall accept signal names for which the SIG prefix has been omitted.</p>
<p>If the <i>signal</i> option-argument is a signal name, the <i>qsig</i> utility shall send that name.</p>
<p>If the <i>signal</i> option-argument is a number, the <i>qsig</i> utility shall send the signal value represented by the number.</p>
<p>If the <b>-s</b> option is not presented to the <i>qsig</i> utility, the utility shall send the signal SIGTERM to each signaled batch job.</p> <h2>OPERANDS</h2>
<p>The <i>qsig</i> utility shall accept one or more operands that conform to the syntax for a batch <i>job_identifier</i> (see <i>Section 3.3.1</i>, <i>Batch Job Identifier</i>).</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qsig</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>LOGNAME</i></dt> 
<dd>Determine the login name of the user.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>An implementation of the <i>qsig</i> utility may write informative messages to standard output.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>In addition to the default behavior, the <i>qsig</i> utility shall not be required to write a diagnostic message to standard error when the error reply received from a batch server indicates that the batch <i>job_identifier</i> does not exist on the server. Whether or not the <i>qsig</i> utility waits to output the diagnostic message while attempting to locate the batch job on other servers is implementation-defined.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qsig</i> utility allows users to signal batch jobs.</p>
<p>A user may be unable to signal a batch job with the <i>kill</i> utility of the operating system for a number of reasons. First, the process ID of the batch job may be unknown to the user. Second, the processes of the batch job may be on a remote node. However, by virtue of communication between batch nodes, the <i>qsig</i> utility can arrange for the signaling of a process.</p>
<p>Because a batch job that is not running cannot be signaled, and because the signal may not terminate the batch job, the <i>qsig</i> utility is not a substitute for the <i>qdel</i> utility.</p>
<p>The options of the <i>qsig</i> utility allow the user to specify the signal that is to be sent to the batch job.</p>
<p>The <b>-s</b> option allows users to specify a signal by name or by number, and thus override the default signal. The POSIX.1‐1990 standard defines signals by both name and number.</p>
<p>The <i>qsig</i> utility is a new utility, <i>vis-a-vis</i> existing practice; it has been defined in this volume of POSIX.1‐2017 in response to user-perceived shortcomings in existing practice.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qsig</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>kill</i></i>, <i><i>qdel</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
