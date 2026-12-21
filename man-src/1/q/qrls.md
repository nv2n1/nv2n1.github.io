---

title: "qrls(1)"
name: "qrls"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrls/"
description: "qrls – release batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qrls – release batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qrls [-h hold_list] job_identifier...</code></pre><h2>DESCRIPTION</h2>
<p>A batch job might have one or more holds, which prevent the batch job from executing. A batch job from which all the holds have been removed becomes eligible for execution and is said to have been released. A batch job hold is removed by sending a request to the batch server that manages the batch job. The <i>qrls</i> utility is a user-accessible client of batch services that requests holds be removed from one or more batch jobs.</p>
<p>The <i>qrls</i> utility shall remove one or more holds from those batch jobs for which a batch <i>job_identifier</i> is presented to the utility.</p>
<p>The <i>qrls</i> utility shall remove holds from batch jobs in the order in which their batch <i>job_identifier</i>s are presented to the utility.</p>
<p>If the <i>qrls</i> utility fails to process a batch <i>job_identifier</i> successfully, the utility shall proceed to process the remaining batch <i>job_identifier</i>s, if any.</p>
<p>The <i>qrls</i> utility shall remove holds on each batch job by sending a <i>Release Job Request</i> to the batch server that manages the batch job.</p>
<p>The <i>qrls</i> utility shall not exit until the holds have been removed from the batch job corresponding to each successfully processed batch <i>job_identifier</i>.</p> <h2>OPTIONS</h2>
<p>The <i>qrls</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported by the implementation:</p>
<dl> 
<dt><b>-h </b><i>hold_list</i></dt> 
<dd>Define the types of holds to be removed from the batch job.</dd>
</dl> <p>The <i>qrls</i> <b>-h</b> option shall accept a value for the <i>hold_list</i> option-argument that is a string of alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>).</p>
<p>The <i>qrls</i> utility shall accept a value for the <i>hold_list</i> option-argument that is a string of one or more of the characters <b>'u'</b>, <b>'s'</b>, or <b>'o'</b>, or the single character <b>'n'</b>.</p>
<p>For each unique character in the <i>hold_list</i> option-argument, the <i>qrls</i> utility shall add a value to the <i>Hold_Types</i> attribute of the batch job as follows, each representing a different hold type:</p>
<dl> 
<dt>u</dt> 
<dd>USER</dd> 
<dt>s</dt> 
<dd>SYSTEM</dd> 
<dt>o</dt> 
<dd>OPERATOR</dd>
</dl>
<p>If any of these characters are duplicated in the <i>hold_list</i> option-argument, the duplicates shall be ignored.</p>
<p>An existing <i>Hold_Types</i> attribute can be cleared by the following hold type:</p>
<dl> 
<dt>n</dt> 
<dd>NO_HOLD</dd>
</dl>
<p>The <i>qrls</i> utility shall consider it an error if any hold type other than <b>'n'</b> is combined with hold type <b>'n'</b>.</p>
<p>Strictly conforming applications shall not repeat any of the characters <b>'u'</b>, <b>'s'</b>, <b>'o'</b>, or <b>'n'</b> within the <i>hold_list</i> option-argument. The <i>qrls</i> utility shall permit the repetition of characters, but shall not assign additional meaning to the repeated characters.</p>
<p>An implementation may define other hold types. The conformance document for an implementation shall describe any additional hold types, how they are specified, their internal behavior, and how they affect the behavior of the utility.</p>
<p>If the <b>-h</b> option is not presented to the <i>qrls</i> utility, the implementation shall remove the USER hold in the <i>Hold_Types</i> attribute.</p> <h2>OPERANDS</h2>
<p>The <i>qrls</i> utility shall accept one or more operands that conform to the syntax for a batch <i>job_identifier</i> (see <i>Section 3.3.1</i>, <i>Batch Job Identifier</i>).</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qrls</i>:</p>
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
<p>In addition to the default behavior, the <i>qrls</i> utility shall not be required to write a diagnostic message to standard error when the error reply received from a batch server indicates that the batch <i>job_identifier</i> does not exist on the server. Whether or not the <i>qrls</i> utility waits to output the diagnostic message while attempting to locate the job on other servers is implementation-defined.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>qrls</i> utility allows users, operators, and administrators to remove holds from jobs.</p>
<p>The <i>qrls</i> utility does not support any job selection options or wildcard arguments. Users may acquire a list of jobs selected by attributes using the <i>qselect</i> utility. For example, a user could select all of their held jobs.</p>
<p>The <b>-h</b> option allows the user to specify the type of hold that is to be removed. This option allows for USER, SYSTEM, OPERATOR, and implementation-defined hold types. The batch server that manages the batch job will verify whether the user is authorized to remove the specified hold for the batch job. If more than one type of hold has been placed on the batch job, a user may wish to remove only some of them.</p>
<p>Mail is not required on release because the administrator has the tools and libraries to build this option if required.</p>
<p>The <i>qrls</i> utility is a new utility <i>vis-a-vis</i> existing practice; it has been defined in this volume of POSIX.1‐2017 as the natural complement to the <i>qhold</i> utility.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qrls</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>qhold</i></i>, <i><i>qselect</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
