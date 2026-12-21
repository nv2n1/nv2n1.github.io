---

title: "ulimit(1)"
name: "ulimit"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ulimit/"
description: "ulimit – set or report file size limit"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ulimit – set or report file size limit</p> <h2>SYNOPSIS</h2>
<pre><code>ulimit [-f] [blocks]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ulimit</i> utility shall set or report the file-size writing limit imposed on files written by the shell and its child processes (files of any size may be read). Only a process with appropriate privileges can increase the limit.</p> <h2>OPTIONS</h2>
<p>The <i>ulimit</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Set (or report, if no <i>blocks</i> operand is present), the file size limit in blocks. The <b>-f</b> option shall also be the default case.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>blocks</i></dt> 
<dd>The number of 512-byte blocks to use as the new file size limit.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>ulimit</i>:</p>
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
<p>The standard output shall be used when no <i>blocks</i> operand is present. If the current number of blocks is limited, the number of blocks in the current limit shall be written in the following format:</p>
 <pre>&quot;%d\n&quot;, &lt;<i>number of 512-byte blocks</i>&gt;</pre> <p>If there is no current limit on the number of blocks, in the POSIX locale the following format shall be used:</p>
 <pre>&quot;unlimited\n&quot;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>A request for a higher limit was rejected or an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Since <i>ulimit</i> affects the current shell execution environment, it is always provided as a shell regular built-in. If it is called in a separate utility execution environment, such as one of the following:</p>
 <pre>nohup ulimit -f 10000
env ulimit 10000</pre> <p>it does not affect the file size limit of the caller's environment.</p>
<p>Once a limit has been decreased by a process, it cannot be increased (unless appropriate privileges are involved), even back to the original system limit.</p> <h2>EXAMPLES</h2>
<p>Set the file size limit to 51200 bytes:</p>
 <pre>ulimit -f 100</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>ulimit</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
