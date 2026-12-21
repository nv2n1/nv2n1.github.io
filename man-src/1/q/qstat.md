---

title: "qstat(1)"
name: "qstat"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qstat/"
description: "qstat – show status of batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qstat – show status of batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qstat [-f] job_identifier...
qstat -Q [-f] destination...
qstat -B [-f] server_name...</code></pre><h2>DESCRIPTION</h2>
<p>The status of a batch job, batch queue, or batch server is obtained by a request to the server. The <i>qstat</i> utility is a user-accessible batch client that requests the status of one or more batch jobs, batch queues, or servers, and writes the status information to standard output.</p>
<p>For each successfully processed batch <i>job_identifier</i>, the <i>qstat</i> utility shall display information about the corresponding batch job.</p>
<p>For each successfully processed destination, the <i>qstat</i> utility shall display information about the corresponding batch queue.</p>
<p>For each successfully processed server name, the <i>qstat</i> utility shall display information about the corresponding server.</p>
<p>The <i>qstat</i> utility shall acquire batch job status information by sending a <i>Job Status Request</i> to a batch server. The <i>qstat</i> utility shall acquire batch queue status information by sending a <i>Queue Status Request</i> to a batch server. The <i>qstat</i> utility shall acquire server status information by sending a <i>Server Status Request</i> to a batch server.</p> <h2>OPTIONS</h2>
<p>The <i>qstat</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported by the implementation:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Specify that a full display is produced.</dd>
</dl> <p>The minimum contents of a full display are specified in the STDOUT section.</p>
<p>Additional contents and format of a full display are implementation-defined.</p> <dl> 
<dt><b>-Q</b></dt> 
<dd>Specify that the operand is a destination.</dd>
</dl> <p>The <i>qstat</i> utility shall display information about each batch queue at each destination identified as an operand.</p> <dl> 
<dt><b>-B</b></dt> 
<dd>Specify that the operand is a server name.</dd>
</dl> <p>The <i>qstat</i> utility shall display information about each server identified as an operand.</p> <h2>OPERANDS</h2>
<p>If the <b>-Q</b> option is presented to the <i>qstat</i> utility, the utility shall accept one or more operands that conform to the syntax for a destination (see <i>Section 3.3.2</i>, <i>Destination</i>).</p>
<p>If the <b>-B</b> option is presented to the <i>qstat</i> utility, the utility shall accept one or more <i>server_name</i> operands.</p>
<p>If neither the <b>-B</b> nor the <b>-Q</b> option is presented to the <i>qstat</i> utility, the utility shall accept one or more operands that conform to the syntax for a batch <i>job_identifier</i> (see <i>Section 3.3.1</i>, <i>Batch Job Identifier</i>).</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qstat</i>:</p>
<dl> 
<dt><i>HOME</i></dt> 
<dd>Determine the pathname of the user's home directory.</dd> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_COLLATE</i></dt> 
<dd>Determine the locale for the behavior of ranges, equivalence classes, and multi-character collating elements within regular expressions.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>LC_NUMERIC</i></dt> 
<dd>Determine the locale for selecting the radix character used when writing floating-point formatted output.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>If an operand presented to the <i>qstat</i> utility is a batch <i>job_identifier</i> and the <b>-f</b> option is not specified, the <i>qstat</i> utility shall display the following items on a single line, in the stated order, with white space between each item, for each successfully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The batch <i>job_identifier</i></dd> 
<dt> *</dt> 
<dd>The batch job name</dd> 
<dt> *</dt> 
<dd>The <i>Job_Owner</i> attribute</dd> 
<dt> *</dt> 
<dd>The CPU time used by the batch job</dd> 
<dt> *</dt> 
<dd>The batch job state</dd> 
<dt> *</dt> 
<dd>The batch job location</dd>
</dl>
<p>If an operand presented to the <i>qstat</i> utility is a batch <i>job_identifier</i> and the <b>-f</b> option is specified, the <i>qstat</i> utility shall display the following items for each success fully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The batch <i>job_identifier</i></dd> 
<dt> *</dt> 
<dd>The batch job name</dd> 
<dt> *</dt> 
<dd>The <i>Job_Owner</i> attribute</dd> 
<dt> *</dt> 
<dd>The execution user ID</dd> 
<dt> *</dt> 
<dd>The CPU time used by the batch job</dd> 
<dt> *</dt> 
<dd>The batch job state</dd> 
<dt> *</dt> 
<dd>The batch job location</dd> 
<dt> *</dt> 
<dd>Additional implementation-defined information, if any, about the batch job or batch queue</dd>
</dl>
<p>If an operand presented to the <i>qstat</i> utility is a destination, the <b>-Q</b> option is specified, and the <b>-f</b> option is not specified, the <i>qstat</i> utility shall display the following items on a single line, in the stated order, with white space between each item, for each successfully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The batch queue name</dd> 
<dt> *</dt> 
<dd>The maximum number of batch jobs that shall be run in the batch queue concurrently</dd> 
<dt> *</dt> 
<dd>The total number of batch jobs in the batch queue</dd> 
<dt> *</dt> 
<dd>The status of the batch queue</dd> 
<dt> *</dt> 
<dd>For each state, the number of batch jobs in that state in the batch queue and the name of the state</dd> 
<dt> *</dt> 
<dd>The type of batch queue (execution or routing)</dd>
</dl>
<p>If the operands presented to the <i>qstat</i> utility are destinations, the <b>-Q</b> option is specified, and the <b>-f</b> option is specified, the <i>qstat</i> utility shall display the following items for each successfully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The batch queue name</dd> 
<dt> *</dt> 
<dd>The maximum number of batch jobs that shall be run in the batch queue concurrently</dd> 
<dt> *</dt> 
<dd>The total number of batch jobs in the batch queue</dd> 
<dt> *</dt> 
<dd>The status of the batch queue</dd> 
<dt> *</dt> 
<dd>For each state, the number of batch jobs in that state in the batch queue and the name of the state</dd> 
<dt> *</dt> 
<dd>The type of batch queue (execution or routing)</dd> 
<dt> *</dt> 
<dd>Additional implementation-defined information, if any, about the batch queue</dd>
</dl>
<p>If the operands presented to the <i>qstat</i> utility are batch server names, the <b>-B</b> option is specified, and the <b>-f</b> option is not specified, the <i>qstat</i> utility shall display the following items on a single line, in the stated order, with white space between each item, for each successfully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The batch server name</dd> 
<dt> *</dt> 
<dd>The maximum number of batch jobs that shall be run in the batch queue concurrently</dd> 
<dt> *</dt> 
<dd>The total number of batch jobs managed by the batch server</dd> 
<dt> *</dt> 
<dd>The status of the batch server</dd> 
<dt> *</dt> 
<dd>For each state, the number of batch jobs in that state and the name of the state</dd>
</dl>
<p>If the operands presented to the <i>qstat</i> utility are server names, the <b>-B</b> option is specified, and the <b>-f</b> option is specified, the <i>qstat</i> utility shall display the following items for each successfully processed operand:</p>
<dl> 
<dt> *</dt> 
<dd>The server name</dd> 
<dt> *</dt> 
<dd>The maximum number of batch jobs that shall be run in the batch queue concurrently</dd> 
<dt> *</dt> 
<dd>The total number of batch jobs managed by the server</dd> 
<dt> *</dt> 
<dd>The status of the server</dd> 
<dt> *</dt> 
<dd>For each state, the number of batch jobs in that state and the name of the state</dd> 
<dt> *</dt> 
<dd>Additional implementation-defined information, if any, about the server</dd>
</dl> <h2>STDERR</h2>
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
<p>In addition to the default behavior, the <i>qstat</i> utility shall not be required to write a diagnostic message to standard error when the error reply received from a batch server indicates that the batch <i>job_identifier</i> does not exist on the server. Whether or not the <i>qstat</i> utility waits to output the diagnostic message while attempting to locate the batch job on other servers is implementation-defined.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qstat</i> utility allows users to display the status of jobs and list the batch jobs in queues.</p>
<p>The operands of the <i>qstat</i> utility may be either job identifiers, queues (specified as destination identifiers), or batch server names. The <b>-Q</b> and <b>-B</b> options, or absence thereof, indicate the nature of the operands.</p>
<p>The other options of the <i>qstat</i> utility allow the user to control the amount of information displayed and the format in which it is displayed. Should a user wish to display the status of a set of jobs that match a selection criteria, the <i>qselect</i> utility may be used to acquire such a list.</p>
<p>The <b>-f</b> option allows users to request a ``full'' display in an implementation-defined format.</p>
<p>Historically, the <i>qstat</i> utility has been a part of the NQS and its derivatives, the existing practice on which it is based.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qstat</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>qselect</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
