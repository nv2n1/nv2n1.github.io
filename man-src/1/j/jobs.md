---

title: "jobs(1)"
name: "jobs"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jobs/"
description: "jobs – display status of jobs in the current session"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>jobs – display status of jobs in the current session</p> <h2>SYNOPSIS</h2>
<pre><code>jobs [-l|-p] [job_id...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>jobs</i> utility shall display the status of jobs that were started in the current shell environment; see <i>Section 2.12</i>, <i>Shell Execution Environment</i>.</p>
<p>When <i>jobs</i> reports the termination status of a job, the shell shall remove its process ID from the list of those ``known in the current shell execution environment''; see <i>Section 2.9.3.1</i>, <i>Examples</i>.</p> <h2>OPTIONS</h2>
<p>The <i>jobs</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>(The letter ell.) Provide more information about each job listed. This information shall include the job number, current job, process group ID, state, and the command that formed the job.</dd> 
<dt><b>-p</b></dt> 
<dd>Display only the process IDs for the process group leaders of the selected jobs.</dd>
</dl>
<p>By default, the <i>jobs</i> utility shall display the status of all stopped jobs, running background jobs and all jobs whose status has changed and have not been reported by the shell.</p> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>job_id</i></dt> 
<dd>Specifies the jobs for which the status is to be displayed. If no <i>job_id</i> is given, the status information for all jobs shall be displayed. The format of <i>job_id</i> is described in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>jobs</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error and informative messages written to standard output.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>If the <b>-p</b> option is specified, the output shall consist of one line for each process ID:</p>
 <pre>&quot;%d\n&quot;, &lt;<i>process ID</i>&gt;</pre> <p>Otherwise, if the <b>-l</b> option is not specified, the output shall be a series of lines of the form:</p>
 <pre>&quot;[%d] %c %s %s\n&quot;, &lt;<i>job-number</i>&gt;, &lt;<i>current</i>&gt;, &lt;<i>state</i>&gt;, &lt;<i>command</i>&gt;</pre> <p>where the fields shall be as follows:</p>
<dl> 
<dt>&lt;<i>current</i>&gt;</dt> 
<dd>The character <b>'+'</b> identifies the job that would be used as a default for the <i>fg</i> or <i>bg</i> utilities; this job can also be specified using the <i>job_id</i> %+ or <b>&quot;%%&quot;</b>. The character <b>'-'</b> identifies the job that would become the default if the current default job were to exit; this job can also be specified using the <i>job_id</i> %-. For other jobs, this field is a &lt;space&gt;. At most one job can be identified with <b>'+'</b> and at most one job can be identified with <b>'-'</b>. If there is any suspended job, then the current job shall be a suspended job. If there are at least two suspended jobs, then the previous job also shall be a suspended job.</dd> 
<dt>&lt;<i>job-number</i>&gt;</dt> 
<dd>A number that can be used to identify the process group to the <i>wait</i>, <i>fg</i>, <i>bg</i>, and <i>kill</i> utilities. Using these utilities, the job can be identified by prefixing the job number with <b>'%'</b>.</dd> 
<dt>&lt;<i>state</i>&gt;</dt> 
<dd>One of the following strings (in the POSIX locale):</dd>
</dl> <dl> 
<dt><b>Running</b></dt> 
<dd>Indicates that the job has not been suspended by a signal and has not exited.</dd> 
<dt><b>Done</b></dt> 
<dd>Indicates that the job completed and returned exit status zero.</dd> 
<dt><b>Done</b>(<i>code</i>)</dt> 
<dd>Indicates that the job completed normally and that it exited with the specified non-zero exit status, <i>code</i>, expressed as a decimal number.</dd> 
<dt><b>Stopped</b></dt> 
<dd>Indicates that the job was suspended by the SIGTSTP signal.</dd> 
<dt><b>Stopped</b> (<b>SIGTSTP</b>)</dt> 
<dd>Indicates that the job was suspended by the SIGTSTP signal.</dd> 
<dt><b>Stopped</b> (<b>SIGSTOP</b>)</dt> 
<dd>Indicates that the job was suspended by the SIGSTOP signal.</dd> 
<dt><b>Stopped</b> (<b>SIGTTIN</b>)</dt> 
<dd>Indicates that the job was suspended by the SIGTTIN signal.</dd> 
<dt><b>Stopped</b> (<b>SIGTTOU</b>)</dt> 
<dd>Indicates that the job was suspended by the SIGTTOU signal.</dd>
</dl>
<p>The implementation may substitute the string <b>Suspended</b> in place of <b>Stopped</b>. If the job was terminated by a signal, the format of &lt;<i>state</i>&gt; is unspecified, but it shall be visibly distinct from all of the other &lt;<i>state</i>&gt; formats shown here and shall indicate the name or description of the signal causing the termination.</p> <dl> 
<dt>&lt;<i>command</i>&gt;</dt> 
<dd>The associated command that was given to the shell.</dd>
</dl>
<p>If the <b>-l</b> option is specified, a field containing the process group ID shall be inserted before the &lt;<i>state</i>&gt; field. Also, more processes in a process group may be output on separate lines, using only the process ID and &lt;<i>command</i>&gt; fields.</p> <h2>STDERR</h2>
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
<p>The <b>-p</b> option is the only portable way to find out the process group of a job because different implementations have different strategies for defining the process group of the job. Usage such as $(<i>jobs</i> <b>-p</b>) provides a way of referring to the process group of the job in an implementation-independent way.</p>
<p>The <i>jobs</i> utility does not work as expected when it is operating in its own utility execution environment because that environment has no applicable jobs to manipulate. See the APPLICATION USAGE section for <i><i>bg</i></i>. For this reason, <i>jobs</i> is generally implemented as a shell regular built-in.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Both <b>&quot;%%&quot;</b> and <b>&quot;%+&quot;</b> are used to refer to the current job. Both forms are of equal validity—the <b>&quot;%%&quot;</b> mirroring <b>&quot;$$&quot;</b> and <b>&quot;%+&quot;</b> mirroring the output of <i>jobs</i>. Both forms reflect historical practice of the KornShell and the C shell with job control.</p>
<p>The job control features provided by <i>bg</i>, <i>fg</i>, and <i>jobs</i> are based on the KornShell. The standard developers examined the characteristics of the C shell versions of these utilities and found that differences exist. Despite widespread use of the C shell, the KornShell versions were selected for this volume of POSIX.1‐2017 to maintain a degree of uniformity with the rest of the KornShell features selected (such as the very popular command line editing features).</p>
<p>The <i>jobs</i> utility is not dependent on the job control option, as are the seemingly related <i>bg</i> and <i>fg</i> utilities because <i>jobs</i> is useful for examining background jobs, regardless of the condition of job control. When the user has invoked a <i>set</i> <b>+m</b> command and job control has been turned off, <i>jobs</i> can still be used to examine the background jobs associated with that current session. Similarly, <i>kill</i> can then be used to kill background jobs with <i>kill</i> %&lt;<i>background job number</i>&gt;.</p>
<p>The output for terminated jobs is left unspecified to accommodate various historical systems. The following formats have been witnessed:</p>
<dl> 
<dt> 1.</dt> 
<dd><b>Killed</b>(<i>signal name</i>)</dd> 
<dt> 2.</dt> 
<dd><i>signal name</i></dd> 
<dt> 3.</dt> 
<dd><i>signal name</i>(<b>coredump</b>)</dd> 
<dt> 4.</dt> 
<dd><i>signal description</i>- <b>core dumped</b></dd>
</dl>
<p>Most users should be able to understand these formats, although it means that applications have trouble parsing them.</p>
<p>The calculation of job IDs was not described since this would suggest an implementation, which may impose unnecessary restrictions.</p>
<p>In an early proposal, a <b>-n</b> option was included to ``Display the status of jobs that have changed, exited, or stopped since the last status report''. It was removed because the shell always writes any changed status of jobs before each prompt.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.12</i>, <i>Shell Execution Environment</i>, <i><i>bg</i></i>, <i><i>fg</i></i>, <i><i>kill</i></i>, <i><i>wait</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
