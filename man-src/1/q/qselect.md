---

title: "qselect(1)"
name: "qselect"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qselect/"
description: "qselect – select batch jobs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>qselect – select batch jobs</p> <h2>SYNOPSIS</h2>
<pre><code>qselect [-a [op]date_time] [-A account_string] [-c [op]interval]
    [-h hold_list] [-l resource_list] [-N name] [-p [op]priority]
    [-q destination] [-r y|n] [-s states] [-u user_list]</code></pre><h2>DESCRIPTION</h2>
<p>To select a set of batch jobs is to return the batch <i>job_identifier</i>s for each batch job that meets a list of selection criteria. A set of batch jobs is selected by a request to a batch server. The <i>qselect</i> utility is a user-accessible batch client that requests the selection of batch jobs.</p>
<p>Upon successful completion, the <i>qselect</i> utility shall have returned a list of zero or more batch <i>job_identifier</i>s that meet the criteria specified by the options and option-arguments presented to the utility.</p>
<p>The <i>qselect</i> utility shall select batch jobs by sending a <i>Select Jobs Request</i> to a batch server. The <i>qselect</i> utility shall not exit until the server replies to each request generated.</p>
<p>For each option presented to the <i>qselect</i> utility, the utility shall restrict the set of selected batch jobs as described in the OPTIONS section.</p>
<p>The <i>qselect</i> utility shall not restrict selection of batch jobs except by authorization and as required by the options presented to the utility.</p>
<p>When an option is specified with a mandatory or optional <i>op</i> component to the option-argument, then <i>op</i> shall specify a relation between the value of a certain batch job attribute and the <i>value</i> component of the option-argument. If an <i>op</i> is allowable on an option, then the description of the option letter indicates the <i>op</i> as either mandatory or optional. Acceptable strings for the <i>op</i> component, and the relation the string indicates, are shown in the following list:</p>
<dl> 
<dt>.eq.</dt> 
<dd>The value represented by the attribute of the batch job is equal to the value represented by the option-argument.</dd> 
<dt>.ge.</dt> 
<dd>The value represented by the attribute of the batch job is greater than or equal to the value represented by the option-argument.</dd> 
<dt>.gt.</dt> 
<dd>The value represented by the attribute of the batch job is greater than the value represented by the option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The value represented by the attribute of the batch job is less than the value represented by the option-argument.</dd> 
<dt>.le.</dt> 
<dd>The value represented by the attribute of the batch job is less than or equal to the value represented by the option-argument.</dd> 
<dt>.ne.</dt> 
<dd>The value represented by the attribute of the batch job is not equal to the value represented by the option-argument.</dd>
</dl> <h2>OPTIONS</h2>
<p>The <i>qselect</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported by the implementation:</p>
<dl> 
<dt><b>-a [</b><i>op</i><b>]</b><i>date_time</i></dt> 
<dd>Restrict selection to a specific time, or a range of times.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Execution_Time</i> attribute is related to the Epoch equivalent of the local time expressed by the value of the <i>date_time</i> component of the option-argument in the manner indicated by the value of the <i>op</i> component of the option-argument.</p>
<p>The <i>qselect</i> utility shall accept a <i>date_time</i> component of the option-argument that conforms to the syntax of the <i>time</i> operand of the <i>touch</i> utility.</p>
<p>If the <i>op</i> component of the option-argument is not presented to the <i>qselect</i> utility, the utility shall select batch jobs for which the <i>Execution_Time</i> attribute is equal to the <i>date_time</i> component of the option-argument.</p>
<p>When comparing times, the <i>qselect</i> utility shall use the following definitions for the <i>op</i> component of the option-argument:</p>
<dl> 
<dt>.eq.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is equal to the time represented by the <i>date_time</i> component of the option-argument.</dd> 
<dt>.ge.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is after or equal to the time represented by the <i>date_time</i> component of the option-argument.</dd> 
<dt>.gt.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is after the time represented by the <i>date_time</i> component of the option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is before the time represented by the <i>date_time</i> component of the option-argument.</dd> 
<dt>.le.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is before or equal to the time represented by the <i>date_time</i> component of the option-argument.</dd> 
<dt>.ne.</dt> 
<dd>The time represented by value of the <i>Execution_Time</i> attribute of the batch job is not equal to the time represented by the <i>date_time</i> component of the option-argument.</dd>
</dl>
<p>The <i>qselect</i> utility shall accept the defined character strings for the <i>op</i> component of the option-argument.</p> <dl> 
<dt><b>-A </b><i>account_string</i></dt> 
<dd>Restrict selection to the batch jobs charging a specified account.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Account_Name</i> attribute of the batch job matches the value of the <i>account_string</i> option-argument.</p>
<p>The syntax of the <i>account_string</i> option-argument is unspecified.</p> <dl> 
<dt><b>-c [</b><i>op</i><b>]</b><i>interval</i></dt> 
<dd>Restrict selection to batch jobs within a range of checkpoint intervals.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Checkpoint</i> attribute relates to the value of the <i>interval</i> component of the option-argument in the manner indicated by the value of the <i>op</i> component of the option-argument.</p>
<p>If the <i>op</i> component of the option-argument is omitted, the <i>qselect</i> utility shall select batch jobs for which the value of the <i>Checkpoint</i> attribute is equal to the value of the <i>interval</i> component of the option-argument.</p>
<p>When comparing checkpoint intervals, the <i>qselect</i> utility shall use the following definitions for the <i>op</i> component of the option-argument:</p>
<dl> 
<dt>.eq.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job equals the value of the <i>interval</i> component of the option-argument.</dd> 
<dt>.ge.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job is greater than or equal to the value of the <i>interval</i> component option-argument.</dd> 
<dt>.gt.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job is greater than the value of the <i>interval</i> component option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job is less than the value of the <i>interval</i> component option-argument.</dd> 
<dt>.le.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job is less than or equal to the value of the <i>interval</i> component option-argument.</dd> 
<dt>.ne.</dt> 
<dd>The value of the <i>Checkpoint</i> attribute of the batch job does not equal the value of the <i>interval</i> component option-argument.</dd>
</dl>
<p>The <i>qselect</i> utility shall accept the defined character strings for the <i>op</i> component of the option-argument.</p>
<p>The ordering relationship for the values of the interval option-argument is defined to be:</p>
 <pre>`n' .gt. `s' .gt. `c=<i>minutes</i>' .ge. `c'</pre> <p>When comparing <i>Checkpoint</i> attributes with an interval having the value of the single character <b>'u'</b>, only equality or inequality are valid comparisons.</p> <dl> 
<dt><b>-h </b><i>hold_list</i></dt> 
<dd>Restrict selection to batch jobs that have a specific type of hold.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Hold_Types</i> attribute matches the value of the <i>hold_list</i> option-argument.</p>
<p>The <i>qselect</i> <b>-h</b> option shall accept a value for the <i>hold_list</i> option-argument that is a string of alphanumeric characters in the portable character set (see the Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>).</p>
<p>The <i>qselect</i> utility shall accept a value for the <i>hold_list</i> option-argument that is a string of one or more of the characters <b>'u'</b>, <b>'s'</b>, or <b>'o'</b>, or the single character <b>'n'</b>.</p>
<p>Each unique character in the <i>hold_list</i> option-argument of the <i>qselect</i> utility is defined as follows, each representing a different hold type:</p>
<dl> 
<dt>u</dt> 
<dd>USER</dd> 
<dt>s</dt> 
<dd>SYSTEM</dd> 
<dt>o</dt> 
<dd>OPERATOR</dd>
</dl>
<p>If any of these characters are duplicated in the <i>hold_list</i> option-argument, the duplicates shall be ignored.</p>
<p>The <i>qselect</i> utility shall consider it an error if any hold type other than <b>'n'</b> is combined with hold type <b>'n'</b>.</p>
<p>Strictly conforming applications shall not repeat any of the characters <b>'u'</b>, <b>'s'</b>, <b>'o'</b>, or <b>'n'</b> within the <i>hold_list</i> option-argument. The <i>qselect</i> utility shall permit the repetition of characters, but shall not assign additional meaning to the repeated characters.</p>
<p>An implementation may define other hold types. The conformance document for an implementation shall describe any additional hold types, how they are specified, their internal behavior, and how they affect the behavior of the utility.</p> <dl> 
<dt><b>-l </b><i>resource_list</i></dt> 
<dd>Restrict selection to batch jobs with specified resource limits and attributes.</dd>
</dl> <p>The <i>qselect</i> utility shall accept a <i>resource_list</i> option-argument with the following syntax:</p>
 <pre><i>resource_name op value </i><b>[</b>,,<i>resource_name op value</i>,, ...<b>]</b></pre> <p>When comparing resource values, the <i>qselect</i> utility shall use the following definitions for the <i>op</i> component of the option-argument:</p>
<dl> 
<dt>.eq.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job equals the value of the value component of the option-argument.</dd> 
<dt>.ge.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job is greater than or equal to the value of the <i>value</i> component of the option-argument.</dd> 
<dt>.gt.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job is greater than the value of the value component of the option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job is less than the value of the value component of the option-argument.</dd> 
<dt>.ne.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job does not equal the value of the value component of the option-argument.</dd> 
<dt>.le.</dt> 
<dd>The value of the resource of the same name in the <i>Resource_List</i> attribute of the batch job is less than or equal to the value of the <i>value</i> component of the option-argument.</dd>
</dl>
<p>When comparing the limit of a <i>Resource_List</i> attribute with the <i>value</i> component of the option-argument, if the limit, the value, or both are non-numeric, only equality or inequality are valid comparisons.</p>
<p>The <i>qselect</i> utility shall select only batch jobs for which the values of the <i>resource_name</i>s listed in the <i>resource_list</i> option-argument match the corresponding limits of the <i>Resource_List</i> attribute of the batch job.</p>
<p>Limits of <i>resource_name</i>s present in the <i>Resource_List</i> attribute of the batch job that have no corresponding values in the <i>resource_list</i> option-argument shall not be considered when selecting batch jobs.</p> <dl> 
<dt><b>-N </b><i>name</i></dt> 
<dd>Restrict selection to batch jobs with a specified name.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Job_Name</i> attribute matches the value of the <i>name</i> option-argument. The string specified in the <i>name</i> option-argument shall be passed, uninterpreted, to the server. This allows an implementation to match ``wildcard'' patterns against batch job names.</p>
<p>An implementation shall describe in the conformance document the format it supports for matching against the <i>Job_Name</i> attribute.</p> <dl> 
<dt><b>-p [</b><i>op</i><b>]</b><i>priority</i></dt> 
<dd>Restrict selection to batch jobs of the specified priority or range of priorities.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Priority</i> attribute of the batch job relates to the value of the <i>priority</i> component of the option-argument in the manner indicated by the value of the <i>op</i> component of the option-argument.</p>
<p>If the <i>op</i> component of the option-argument is omitted, the <i>qselect</i> utility shall select batch jobs for which the value of the <i>Priority</i> attribute of the batch job is equal to the value of the <i>priority</i> component of the option-argument.</p>
<p>When comparing priority values, the <i>qselect</i> utility shall use the following definitions for the <i>op</i> component of the option-argument:</p>
<dl> 
<dt>.eq.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job equals the value of the <i>priority</i> component of the option-argument.</dd> 
<dt>.ge.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job is greater than or equal to the value of the <i>priority</i> component option-argument.</dd> 
<dt>.gt.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job is greater than the value of the <i>priority</i> component option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job is less than the value of the <i>priority</i> component option-argument.</dd> 
<dt>.lt.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job is less than or equal to the value of the <i>priority</i> component option-argument.</dd> 
<dt>.ne.</dt> 
<dd>The value of the <i>Priority</i> attribute of the batch job does not equal the value of the <i>priority</i> component option-argument.</dd>
</dl> <dl> 
<dt><b>-q </b><i>destination</i></dt> 
<dd>Restrict selection to the specified batch queue or server, or both.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs that are located at the destination indicated by the value of the <i>destination</i> option-argument.</p>
<p>The destination defines a batch queue, a server, or a batch queue at a server.</p>
<p>The <i>qselect</i> utility shall accept an option-argument for the <b>-q</b> option that conforms to the syntax for a destination. If the <b>-q</b> option is not presented to the <i>qselect</i> utility, the utility shall select batch jobs from all batch queues at the default batch server.</p>
<p>If the option-argument describes only a batch queue, the <i>qselect</i> utility shall select only batch jobs from the batch queue of the specified name at the default batch server. The means by which <i>qselect</i> determines the default server is implementation-defined.</p>
<p>If the option-argument describes only a batch server, the <i>qselect</i> utility shall select batch jobs from all the batch queues at that batch server.</p>
<p>If the option-argument describes both a batch queue and a batch server, the <i>qselect</i> utility shall select only batch jobs from the specified batch queue at the specified server.</p> <dl> 
<dt><b>-r </b>y|n</dt> 
<dd>Restrict selection to batch jobs with the specified rerunability status.</dd>
</dl> <p>The <i>qselect</i> utility shall select only batch jobs for which the value of the <i>Rerunable</i> attribute of the batch job matches the value of the option-argument.</p>
<p>The <i>qselect</i> utility shall accept a value for the option-argument that consists of either the single character <b>'y'</b> or the single character <b>'n'</b>. The character <b>'y'</b> represents the value TRUE, and the character <b>'n'</b> represents the value FALSE.</p> <dl> 
<dt><b>-s </b><i>states</i></dt> 
<dd>Restrict selection to batch jobs in the specified states.</dd>
</dl> <p>The <i>qselect</i> utility shall accept an option-argument that consists of any combination of the characters <b>'e'</b>, <b>'q'</b>, <b>'r'</b>, <b>'w'</b>, <b>'h'</b>, and <b>'t'</b>.</p>
<p>Conforming applications shall not repeat any character in the option-argument. The <i>qselect</i> utility shall permit the repetition of characters in the option-argument, but shall not assign additional meaning to repeated characters.</p>
<p>The <i>qselect</i> utility shall interpret the characters in the <i>states</i> option-argument as follows:</p>
<dl> 
<dt>e</dt> 
<dd>Represents the EXITING state.</dd> 
<dt>q</dt> 
<dd>Represents the QUEUED state.</dd> 
<dt>r</dt> 
<dd>Represents the RUNNING state.</dd> 
<dt>t</dt> 
<dd>Represents the TRANSITING state.</dd> 
<dt>h</dt> 
<dd>Represents the HELD state.</dd> 
<dt>w</dt> 
<dd>Represents the WAITING state.</dd>
</dl>
<p>For each character in the <i>states</i> option-argument, the <i>qselect</i> utility shall select batch jobs in the corresponding state.</p> <dl> 
<dt><b>-u </b><i>user_list</i></dt> 
<dd>Restrict selection to batch jobs owned by the specified user names.</dd>
</dl> <p>The <i>qselect</i> utility shall select only the batch jobs of those users specified in the <i>user_list</i> option-argument.</p>
<p>The <i>qselect</i> utility shall accept a <i>user_list</i> option-argument that conforms to the following syntax:</p>
 <pre><i>username</i><b>[</b>@<i>host</i><b>][</b>,,<i>username</i><b>[</b>@<i>host</i><b>]</b>,, ...<b>]</b></pre> <p>The <i>qselect</i> utility shall accept only one user name that is missing a corresponding host name. The <i>qselect</i> utility shall accept only one user name per named host.</p> <h2>OPERANDS</h2>
<p>None.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>qselect</i>:</p>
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
<dt><i>TZ</i></dt> 
<dd>Determine the timezone used to interpret the <i>date-time</i> option-argument. If <i>TZ</i> is unset or null, an unspecified default timezone shall be used.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The <i>qselect</i> utility shall write zero or more batch <i>job_identifier</i>s to standard output.</p>
<p>The <i>qselect</i> utility shall separate the batch <i>job_identifier</i>s written to standard output by white space.</p>
<p>The <i>qselect</i> utility shall write batch <i>job_identifier</i>s in the following format:</p>
 <pre><i>sequence_number.server_name</i>@<i>server</i></pre> <h2>STDERR</h2>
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
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>The following example shows how a user might use the <i>qselect</i> utility in conjunction with the <i>qdel</i> utility to delete all of his or her jobs in the queued state without affecting any jobs that are already running:</p>
 <pre>qdel $(qselect -s q)</pre> <p>or:</p>
 <pre>qselect -s q || xargs qdel</pre> <h2>RATIONALE</h2>
<p>The <i>qselect</i> utility allows users to acquire a list of job identifiers that match user-specified selection criteria. The list of identifiers returned by the <i>qselect</i> utility conforms to the syntax of the batch job identifier list processed by a utility such as <i>qmove</i>, <i>qdel</i>, and <i>qrls</i>. The <i>qselect</i> utility is thus a powerful tool for causing another batch system utility to act upon a set of jobs that match a list of selection criteria.</p>
<p>The options of the <i>qselect</i> utility let the user apply a number of useful filters for selecting jobs. Each option further restricts the selection of jobs. Many of the selection options allow the specification of a relational operator. The FORTRAN-like syntax of the operator—that is, <b>&quot;.lt.&quot;</b>—was chosen rather than the C-like <b>&quot;&lt;=&quot;</b> meta-characters.</p>
<p>The <b>-a</b> option allows users to restrict the selected jobs to those that have been submitted (or altered) to wait until a particular time. The time period is determined by the argument of this option, which includes both a time and an operator—it is thus possible to select jobs waiting until a specific time, jobs waiting until after a certain time, or those waiting for a time before the specified time.</p>
<p>The <b>-A</b> option allows users to restrict the selected jobs to those that have been submitted (or altered) to charge a particular account.</p>
<p>The <b>-c</b> option allows users to restrict the selected jobs to those whose checkpointing interval falls within the specified range.</p>
<p>The <b>-l</b> option allows users to select those jobs whose resource limits fall within the range indicated by the value of the option. For example, a user could select those jobs for which the CPU time limit is greater than two hours.</p>
<p>The <b>-N</b> option allows users to select jobs by job name. For instance, all the parts of a task that have been divided in parallel jobs might be given the same name, and thus manipulated as a group by means of this option.</p>
<p>The <b>-q</b> option allows users to select jobs in a specified queue.</p>
<p>The <b>-r</b> option allows users to select only those jobs with a specified rerun criteria. For instance, a user might select only those jobs that can be rerun for use with the <i>qrerun</i> utility.</p>
<p>The <b>-s</b> option allows users to select only those jobs that are in a certain state.</p>
<p>The <b>-u</b> option allows users to select jobs that have been submitted to execute under a particular account.</p>
<p>The selection criteria provided by the options of the <i>qselect</i> utility allow users to select jobs based on all the appropriate attributes that can be assigned to jobs by the <i>qsub</i> utility.</p>
<p>Historically, the <i>qselect</i> utility has not been a part of existing practice; it is an improvement that has been introduced in this volume of POSIX.1‐2017.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>qselect</i> utility may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 3</i>, <i>Batch Environment Services</i>, <i><i>qdel</i></i>, <i><i>qrerun</i></i>, <i><i>qrls</i></i>, <i><i>qselect</i></i>, <i><i>qsub</i></i>, <i><i>touch</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 6.1</i>, <i>Portable Character Set</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
