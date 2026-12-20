---
title: "bg(1)"
name: "bg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bg/"
description: "bg – run jobs in the background"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>bg — run jobs in the background</p> <h2>SYNOPSIS</h2>
<pre><code>bg [job_id...]</code></pre><h2>DESCRIPTION</h2>
<p>If job control is enabled (see the description of <i>set</i> <b>-m</b>), the <i>bg</i> utility shall resume suspended jobs from the current environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>) by running them as background jobs. If the job specified by <i>job_id</i> is already a running background job, the <i>bg</i> utility shall have no effect and shall exit successfully.</p>
<p>Using <i>bg</i> to place a job into the background shall cause its process ID to become ``known in the current shell execution environment'', as if it had been started as an asynchronous list; see <i>Section 2.9.3.1</i>, <i>Examples</i>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>job_id</i></dt> 
<dd>Specify the job to be resumed as a background job. If no <i>job_id</i> operand is given, the most recently suspended job shall be used. The format of <i>job_id</i> is described in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>bg</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd> <br/> Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The output of <i>bg</i> shall consist of a line in the format:</p>
 <pre>&quot;[%d] %s\n&quot;, &lt;<i>job-number</i>&gt;, &lt;<i>command</i>&gt;</pre> <p>where the fields are as follows:</p>
<dl> 
<dt>&lt;<i>job-number</i>&gt;</dt> 
<dd>A number that can be used to identify the job to the <i>wait</i>, <i>fg</i>, and <i>kill</i> utilities. Using these utilities, the job can be identified by prefixing the job number with <b>'%'</b>.</dd> 
<dt>&lt;<i>command</i>&gt;</dt> 
<dd>The associated command that was given to the shell.</dd>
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
<p>If job control is disabled, the <i>bg</i> utility shall exit with an error and no job shall be placed in the background.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>A job is generally suspended by typing the SUSP character (&lt;control&gt;‐Z on most systems); see the Base Definitions volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>. At that point, <i>bg</i> can put the job into the background. This is most effective when the job is expecting no terminal input and its output has been redirected to non-terminal files. A background job can be forced to stop when it has terminal output by issuing the command:</p>
 <pre>stty tostop</pre> <p>A background job can be stopped with the command:</p>
 <pre>kill -s stop <i>job ID</i></pre> <p>The <i>bg</i> utility does not work as expected when it is operating in its own utility execution environment because that environment has no suspended jobs. In the following examples:</p>
 <pre>... | xargs bg
(bg)</pre> <p>each <i>bg</i> operates in a different environment and does not share its parent shell's understanding of jobs. For this reason, <i>bg</i> is generally implemented as a shell regular built-in.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The extensions to the shell specified in this volume of POSIX.1‐2017 have mostly been based on features provided by the KornShell. The job control features provided by <i>bg</i>, <i>fg</i>, and <i>jobs</i> are also based on the KornShell. The standard developers examined the characteristics of the C shell versions of these utilities and found that differences exist. Despite widespread use of the C shell, the KornShell versions were selected for this volume of POSIX.1‐2017 to maintain a degree of uniformity with the rest of the KornShell features selected (such as the very popular command line editing features).</p>
<p>The <i>bg</i> utility is expected to wrap its output if the output exceeds the number of display columns.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.9.3.1</i>, <i>Examples</i>, <i><i>fg</i></i>, <i><i>kill</i></i>, <i><i>jobs</i></i>, <i><i>wait</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Chapter 11</i>, <i>General Terminal Interface</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
