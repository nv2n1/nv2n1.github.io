---

title: "uux(1)"
name: "uux"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uux/"
description: "uux – remote command execution"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>uux – remote command execution</p> <h2>SYNOPSIS</h2>
<pre><code>uux [-jnp] command-string</code></pre><h2>DESCRIPTION</h2>
<p>The <i>uux</i> utility shall gather zero or more files from various systems, execute a shell pipeline (see <i>Section 2.9</i>, <i>Shell Commands</i>) on a specified system, and then send the standard output of the command to a file on a specified system. Only the first command of a pipeline can have a <i>system-name</i>! prefix. All other commands in the pipeline shall be executed on the system of the first command.</p>
<p>The following restrictions are applicable to the shell pipeline processed by <i>uux</i>:</p>
<dl> 
<dt> *</dt> 
<dd>In gathering files from different systems, pathname expansion shall not be performed by <i>uux</i>. Thus, a request such as:</dd>
</dl>  <pre>uux &quot;c99 remsys!~/*.c&quot;</pre> <p>would attempt to copy the file named literally <b>*.c</b> to the local system.</p> <dl> 
<dt> *</dt> 
<dd>The redirection operators <b>&quot;&gt;&gt;&quot;</b>, <b>&quot;&lt;&lt;&quot;</b>, <b>&quot;&gt;|&quot;</b>, and <b>&quot;&gt;&amp;&quot;</b> shall not be accepted. Any use of these redirection operators shall cause this utility to write an error message describing the problem and exit with a non-zero exit status.</dd> 
<dt> *</dt> 
<dd>The reserved word <b>!</b> cannot be used at the head of the pipeline to modify the exit status. (See the <i>command-string</i> operand description below.)</dd> 
<dt> *</dt> 
<dd>Alias substitution shall not be performed.</dd>
</dl>
<p>A filename can be specified as for <i>uucp</i>; it can be an absolute pathname, a pathname preceded by ~<i>name</i> (which is replaced by the corresponding login directory), a pathname specified as ~/<i>dest</i> (<i>dest</i> is prefixed by the public directory called <i>PUBDIR</i>; the actual location of <i>PUBDIR</i> is implementation-defined), or a simple filename (which is prefixed by <i>uux</i> with the current directory). See <i><i>uucp</i></i> for the details.</p>
<p>The execution of commands on remote systems shall take place in an execution directory known to the <i>uucp</i> system. All files required for the execution shall be put into this directory unless they already reside on that machine. Therefore, the application shall ensure that non-local filenames (without path or machine reference) are unique within the <i>uux</i> request.</p>
<p>The <i>uux</i> utility shall attempt to get all files to the execution system. For files that are output files, the application shall ensure that the filename is escaped using parentheses.</p>
<p>The remote system shall notify the user by mail if the requested command on the remote system was disallowed or the files were not accessible. This notification can be turned off by the <b>-n</b> option.</p>
<p>Typical implementations of this utility require a communications line configured to use the Base Definitions volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>, but other communications means may be used. On systems where there are no available communications means (either temporarily or permanently), this utility shall write an error message describing the problem and exit with a non-zero exit status.</p>
<p>The <i>uux</i> utility cannot guarantee support for all character encodings in all circumstances. For example, transmission data may be restricted to 7 bits by the underlying network, 8-bit data and filenames need not be portable to non-internationalized systems, and so on. Under these circumstances, it is recommended that only characters defined in the ISO/IEC 646:1991 standard International Reference Version (equivalent to ASCII) 7-bit range of characters be used and that only characters defined in the portable filename character set be used for naming files.</p> <h2>OPTIONS</h2>
<p>The <i>uux</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-j</b></dt> 
<dd>Write the job identification string to standard output. This job identification can be used by <i>uustat</i> to obtain the status or terminate a job.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not notify the user if the command fails.</dd> 
<dt><b>-p</b></dt> 
<dd>Make the standard input to <i>uux</i> the standard input to the <i>command-string</i>.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>command-string</i></dt> 
<dd>A string made up of one or more arguments that are similar to normal command arguments, except that the command and any filenames can be prefixed by <i>system-name</i>!. A null <i>system-name</i> shall be interpreted as the local system.</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall not be used unless the <b>'-'</b> or <b>-p</b> option is specified; in those cases, the standard input shall be made the standard input of the <i>command-string</i>.</p> <h2>INPUT FILES</h2>
<p>Input files shall be selected according to the contents of <i>command-string</i>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>uux</i>:</p>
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
<p>The standard output shall not be used unless the <b>-j</b> option is specified; in that case, the job identification string shall be written to standard output in the following format:</p>
 <pre>&quot;%s\n&quot;, &lt;<i>jobid</i>&gt;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>Output files shall be created or written, or both, according to the contents of <i>command-string</i>.</p>
<p>If <b>-n</b> is not used, mail files shall be modified following any command or file-access failures on the remote system.</p> <h2>EXTENDED DESCRIPTION</h2>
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
<p>This utility is part of the UUCP Utilities option and need not be supported by all implementations.</p>
<p>Note that, for security reasons, many installations limit the list of commands executable on behalf of an incoming request from <i>uux</i>. Many sites permit little more than the receipt of mail via <i>uux</i>.</p>
<p>Any characters special to the command interpreter should be quoted either by quoting the entire <i>command-string</i> or quoting the special characters as individual arguments.</p>
<p>As noted in <i>uucp</i>, shell pattern matching notation characters appearing in pathnames are expanded on the appropriate local system. This is done under the control of local settings of <i>LC_COLLATE</i> and <i>LC_CTYPE</i>. Thus, care should be taken when using bracketed filename patterns, as collation and typing rules may vary from one system to another. Also be aware that certain types of expression (that is, equivalence classes, character classes, and collating symbols) need not be supported on non-internationalized systems.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The following command gets <b>file1</b> from system <b>a</b> and <b>file2</b> from system <b>b</b>, executes <i>diff</i> on the local system, and puts the results in <b>file.diff</b> in the local <i>PUBDIR</i> directory. (<i>PUBDIR</i> is the <i>uucp</i> public directory on the local system.)</dd>
</dl>  <pre>uux &quot;!diff a!/usr/file1 b!/a4/file2 &gt;!~/file.diff&quot;</pre> <dl> 
<dt> 2.</dt> 
<dd>The following command fails because <i>uux</i> places all files copied to a system in the same working directory. Although the files <b>xyz</b> are from two different systems, their filenames are the same and conflict.</dd>
</dl>  <pre>uux &quot;!diff a!/usr1/xyz b!/usr2/xyz &gt;!~/xyz.diff&quot;</pre> <dl> 
<dt> 3.</dt> 
<dd>The following command succeeds (assuming <i>diff</i> is permitted on system <b>a</b>) because the file local to system <b>a</b> is not copied to the working directory, and hence does not conflict with the file from system <b>c</b>.</dd>
</dl>  <pre>uux &quot;a!diff a!/usr/xyz c!/usr/xyz &gt;!~/xyz.diff&quot;</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 2</i>, <i>Shell Command Language</i>, <i><i>uucp</i></i>, <i><i>uuencode</i></i>, <i><i>uustat</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Chapter 11</i>, <i>General Terminal Interface</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
