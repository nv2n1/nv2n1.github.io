---

title: "qmove(1)"
name: "qmove"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmove/"
description: "qmove – move batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qmove – move batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qmove destination job_identifier...</code></pre><h2>DESCRIPTION</h2>
<p>To move a batch job is to remove the batch job from the batch queue in which it resides and instantiate the batch job in another batch queue. A batch job is moved by a request to the batch server that manages the batch job. The <i>qmove</i> utility is a user-accessible batch client that requests the movement of one or more batch jobs.</p>
<p>The <i>qmove</i> utility shall move those batch jobs, and only those batch jobs, for which a batch <i>job_identifier</i> is presented to the utility.</p>
<p>The <i>qmove</i> utility shall move batch jobs in the order in which the corresponding batch <i>job_identifier</i>s are presented to the utility.</p>
<p>If the <i>qmove</i> utility fails to process a batch <i>job_identifier</i> successfully, the utility shall proceed to process the remaining batch <i>job_identifier</i>s, if any.</p>
<p>The <i>qmove</i> utility shall move batch jobs by sending a <i>Move Job Request</i> to the batch server that manages each batch job. The <i>qmove</i> utility shall not exit before the batch jobs corresponding to all successfully processed batch <i>job_identifier</i>s have been moved.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The <i>qmove</i> utility shall accept one operand that conforms to the syntax for a destination (see <i>Section 3.3.2</i>, <i>Destination</i>).</p>
<p>The <i>qmove</i> utility shall accept one or more operands that conform to the syntax for a batch <i>job_identifier</i> (see <i>Section 3.3.1</i>, <i>Batch Job Identifier</i>).</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qmove</i>:</p>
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
<p>None.</p> <h2>STDERR</h2>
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
<p>In addition to the default behavior, the <i>qmove</i> utility shall not be required to write a diagnostic message to standard error when the error reply received from a batch server indicates that the batch <i>job_identifier</i> does not exist on the server. Whether or not the <i>qmove</i> utility waits to output the diagnostic message while attempting to locate the job on other servers is implementation-defined.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qmove</i> utility allows users to move jobs between queues.</p>
<p>The alternative to using the <i>qmove</i> utility—deleting the batch job and requeuing it—entails considerably more typing.</p>
<p>Since the means of selecting jobs based on attributes has been encapsulated in the <i>qselect</i> utility, the only option of the <i>qmove</i> utility concerns authorization. The <b>-u</b> option provides the user with the convenience of changing the user identifier under which the batch job will execute. Minimalism and consistency have taken precedence over convenience; the <b>-u</b> option has been deleted because the equivalent capability exists with the <b>-u</b> option of the <i>qalter</i> utility.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qmove</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>qalter</i></i>, <i><i>qselect</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
