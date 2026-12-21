---

title: "qrerun(1)"
name: "qrerun"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrerun/"
description: "qrerun – rerun batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qrerun – rerun batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qrerun job_identifier...</code></pre><h2>DESCRIPTION</h2>
<p>To rerun a batch job is to terminate the session leader of the batch job, delete any associated checkpoint files, and return the batch job to the batch queued state. A batch job is rerun by a request to the batch server that manages the batch job. The <i>qrerun</i> utility is a user-accessible batch client that requests the rerunning of one or more batch jobs.</p>
<p>The <i>qrerun</i> utility shall rerun those batch jobs for which a batch <i>job_identifier</i> is presented to the utility.</p>
<p>The <i>qrerun</i> utility shall rerun batch jobs in the order in which their batch <i>job_identifier</i>s are presented to the utility.</p>
<p>If the <i>qrerun</i> utility fails to process any batch <i>job_identifier</i> successfully, the utility shall proceed to process the remaining batch <i>job_identifier</i>s, if any.</p>
<p>The <i>qrerun</i> utility shall rerun batch jobs by sending a <i>Rerun Job Request</i> to the batch server that manages each batch job.</p>
<p>For each successfully processed batch <i>job_identifier</i>, the <i>qrerun</i> utility shall have rerun the corresponding batch job at the time the utility exits.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The <i>qrerun</i> utility shall accept one or more operands that conform to the syntax for a batch <i>job_identifier</i> (see <i>Section 3.3.1</i>, <i>Batch Job Identifier</i>).</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qrerun</i>:</p>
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
<p>In addition to the default behavior, the <i>qrerun</i> utility shall not be required to write a diagnostic message to standard error when the error reply received from a batch server indicates that the batch <i>job_identifier</i> does not exist on the server. Whether or not the <i>qrerun</i> utility waits to output the diagnostic message while attempting to locate the job on other servers is implementation-defined.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qrerun</i> utility allows users to cause jobs in the running state to exit and rerun.</p>
<p>The <i>qrerun</i> utility is a new utility, <i>vis-a-vis</i> existing practice, that has been defined in this volume of POSIX.1‐2017 to correct user-perceived deficiencies in the existing practice.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qrerun</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
