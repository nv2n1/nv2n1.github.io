---

title: "fg(1)"
name: "fg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fg/"
description: "fg – run jobs in the foreground"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fg – run jobs in the foreground</p> <h2>SYNOPSIS</h2>
<pre><code>fg [job_id]</code></pre><h2>DESCRIPTION</h2>
<p>If job control is enabled (see the description of <i>set</i> <b>-m</b>), the <i>fg</i> utility shall move a background job from the current environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>) into the foreground.</p>
<p>Using <i>fg</i> to place a job into the foreground shall remove its process ID from the list of those ``known in the current shell execution environment''; see <i>Section 2.9.3.1</i>, <i>Examples</i>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>job_id</i></dt> 
<dd>Specify the job to be run as a foreground job. If no <i>job_id</i> operand is given, the <i>job_id</i> for the job that was most recently suspended, placed in the background, or run as a background job shall be used. The format of <i>job_id</i> is described in the Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>fg</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The <i>fg</i> utility shall write the command line of the job to standard output in the following format:</p>
 <pre>&quot;%s\n&quot;, &lt;<i>command</i>&gt;</pre> <h2>STDERR</h2>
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
<p>If job control is disabled, the <i>fg</i> utility shall exit with an error and no job shall be placed in the foreground.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>fg</i> utility does not work as expected when it is operating in its own utility execution environment because that environment has no applicable jobs to manipulate. See the APPLICATION USAGE section for <i><i>bg</i></i>. For this reason, <i>fg</i> is generally implemented as a shell regular built-in.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The extensions to the shell specified in this volume of POSIX.1‐2017 have mostly been based on features provided by the KornShell. The job control features provided by <i>bg</i>, <i>fg</i>, and <i>jobs</i> are also based on the KornShell. The standard developers examined the characteristics of the C shell versions of these utilities and found that differences exist. Despite widespread use of the C shell, the KornShell versions were selected for this volume of POSIX.1‐2017 to maintain a degree of uniformity with the rest of the KornShell features selected (such as the very popular command line editing features).</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.9.3.1</i>, <i>Examples</i>, <i>Section 2.12</i>, <i>Shell Execution Environment</i>, <i><i>bg</i></i>, <i><i>kill</i></i>, <i><i>jobs</i></i>, <i><i>wait</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.204</i>, <i>Job Control Job ID</i>, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
