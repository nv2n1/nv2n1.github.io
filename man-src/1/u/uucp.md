---

title: "uucp(1)"
name: "uucp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uucp/"
description: "uucp – system-to-system copy"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>uucp – system-to-system copy</p> <h2>SYNOPSIS</h2>
<pre><code>uucp [-cCdfjmr] [-n user] source-file... destination-file</code></pre><h2>DESCRIPTION</h2>
<p>The <i>uucp</i> utility shall copy files named by the <i>source-file</i> argument to the <i>destination-file</i> argument. The files named can be on local or remote systems.</p>
<p>The <i>uucp</i> utility cannot guarantee support for all character encodings in all circumstances. For example, transmission data may be restricted to 7 bits by the underlying network, 8-bit data and filenames need not be portable to non-internationalized systems, and so on. Under these circumstances, it is recommended that only characters defined in the ISO/IEC 646:1991 standard International Reference Version (equivalent to ASCII) 7-bit range of characters be used, and that only characters defined in the portable filename character set be used for naming files. The protocol for transfer of files is unspecified by POSIX.1‐2008.</p>
<p>Typical implementations of this utility require a communications line configured to use the Base Definitions volume of POSIX.1‐2017, <i>Chapter 11</i>, <i>General Terminal Interface</i>, but other communications means may be used. On systems where there are no available communications means (either temporarily or permanently), this utility shall write an error message describing the problem and exit with a non-zero exit status.</p> <h2>OPTIONS</h2>
<p>The <i>uucp</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Do not copy local file to the spool directory for transfer to the remote machine (default).</dd> 
<dt><b>-C</b></dt> 
<dd>Force the copy of local files to the spool directory for transfer.</dd> 
<dt><b>-d</b></dt> 
<dd>Make all necessary directories for the file copy (default).</dd> 
<dt><b>-f</b></dt> 
<dd>Do not make intermediate directories for the file copy.</dd> 
<dt><b>-j</b></dt> 
<dd>Write the job identification string to standard output. This job identification can be used by <i>uustat</i> to obtain the status or terminate a job.</dd> 
<dt><b>-m</b></dt> 
<dd>Send mail to the requester when the copy is completed.</dd> 
<dt><b>-n </b><i>user</i></dt> 
<dd>Notify <i>user</i> on the remote system that a file was sent.</dd> 
<dt><b>-r</b></dt> 
<dd>Do not start the file transfer; just queue the job.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>destination-file</i>, <i>source-file</i></dt> 
<dd>A pathname of a file to be copied to, or from, respectively. Either name can be a pathname on the local machine, or can have the form:</dd>
</dl>  <pre><i>system-name</i>!<i>pathname</i></pre> <p>where <i>system-name</i> is taken from a list of system names that <i>uucp</i> knows about. The destination <i>system-name</i> can also be a list of names such as:</p>
 <pre><i>system-name</i>!<i>system-name</i>!...!<i>system-name</i>!<i>pathname</i></pre> <p>in which case, an attempt is made to send the file via the specified route to the destination. Care should be taken to ensure that intermediate nodes in the route are willing to forward information.</p>
<p>The shell pattern matching notation characters <b>'?'</b>, <b>'*'</b>, and <b>&quot;[...]&quot;</b> appearing in <i>pathname</i> shall be expanded on the appropriate system.</p>
<p>Pathnames can be one of:</p>
<dl> 
<dt> 1.</dt> 
<dd>An absolute pathname.</dd> 
<dt> 2.</dt> 
<dd>A pathname preceded by ~<i>user</i> where <i>user</i> is a login name on the specified system and is replaced by that user's login directory. Note that if an invalid login is specified, the default is to the public directory (called <i>PUBDIR</i>; the actual location of <i>PUBDIR</i> is implementation-defined).</dd> 
<dt> 3.</dt> 
<dd>A pathname preceded by ~/<i>destination</i> where <i>destination</i> is appended to <i>PUBDIR</i>.</dd>
</dl> <dl> 
<dt><b>Note:</b></dt> 
<dd>This destination is treated as a filename unless more than one file is being transferred by this request or the destination is already a directory. To ensure that it is a directory, follow the destination with a <b>'/'</b>. For example, <b>~/dan/</b> as the destination makes the directory <b>PUBDIR/dan</b> if it does not exist and puts the requested files in that directory.</dd>
</dl> <dl> 
<dt> 4.</dt> 
<dd>Anything else shall be prefixed by the current directory.</dd>
</dl>
<p>If the result is an erroneous pathname for the remote system, the copy shall fail. If the <i>destination-file</i> is a directory, the last part of the <i>source-file</i> name shall be used.</p>
<p>The read, write, and execute permissions given by <i>uucp</i> are implementation-defined.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>The files to be copied are regular files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>uucp</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_COLLATE</i></dt> 
<dd>Determine the locale for the behavior of ranges, equivalence classes, and multi-character collating elements within bracketed filename patterns.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files) and the behavior of character classes within bracketed filename patterns (for example, <b>&quot;'[[:lower:]]*'&quot;</b>).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error, and informative messages written to standard output.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>The output files (which may be on other systems) are copies of the input files.</p>
<p>If <b>-m</b> is used, mail files are modified.</p> <h2>EXTENDED DESCRIPTION</h2>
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
<p>The domain of remotely accessible files can (and for obvious security reasons usually should) be severely restricted.</p>
<p>Note that the <b>'!'</b> character in addresses has to be escaped when using <i>csh</i> as a command interpreter because of its history substitution syntax. For <i>ksh</i> and <i>sh</i> the escape is not necessary, but may be used.</p>
<p>As noted above, shell metacharacters appearing in pathnames are expanded on the appropriate system. On an internationalized system, this is done under the control of local settings of <i>LC_COLLATE</i> and <i>LC_CTYPE</i>. Thus, care should be taken when using bracketed filename patterns, as collation and typing rules may vary from one system to another. Also be aware that certain types of expression (that is, equivalence classes, character classes, and collating symbols) need not be supported on non-internationalized systems.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mailx</i></i>, <i><i>uuencode</i></i>, <i><i>uustat</i></i>, <i><i>uux</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Chapter 11</i>, <i>General Terminal Interface</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
