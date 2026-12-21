---
title: "sact(1)"
name: "sact"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sact/"
description: "sact – print current SCCS file-editing activity (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sact – print current SCCS file-editing activity (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>sact file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sact</i> utility shall inform the user of any impending deltas to a named SCCS file by writing a list to standard output. This situation occurs when <i>get</i> <b>-e</b> has been executed previously without a subsequent execution of <i>delta</i>, <i>unget</i>, or <i>sccs</i> <b>unedit</b>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of an existing SCCS file or a directory. If <i>file</i> is a directory, the <i>sact</i> utility shall behave as though each file in the directory were specified as a named file, except that non-SCCS files (last component of the pathname does not begin with <b>s.</b>) and unreadable files shall be silently ignored.</dd>
</dl> <p>If exactly one <i>file</i> operand appears, and it is <b>'-'</b>, the standard input shall be read; each line of the standard input shall be taken to be the name of an SCCS file to be processed. Non-SCCS files and unreadable files shall be silently ignored.</p> <h2>STDIN</h2>
<p>The standard input shall be a text file used only when the <i>file</i> operand is specified as <b>'-'</b>. Each line of the text file shall be interpreted as an SCCS pathname.</p> <h2>INPUT FILES</h2>
<p>Any SCCS files interrogated are files of an unspecified format.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>sact</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The output for each named file shall consist of a line in the following format:</p>
 <pre>&quot;%s %s %s %s %s\n&quot;, &lt;<i>SID</i>&gt;, &lt;<i>new SID</i>&gt;, &lt;<i>login</i>&gt;, &lt;<i>date</i>&gt;, &lt;<i>time</i>&gt;</pre> <dl> 
<dt>&lt;<i>SID</i>&gt;</dt> 
<dd>Specifies the SID of a delta that currently exists in the SCCS file to which changes are made to make the new delta.</dd> 
<dt>&lt;<i>new SID</i>&gt;</dt> 
<dd>Specifies the SID for the new delta to be created.</dd> 
<dt>&lt;<i>login</i>&gt;</dt> 
<dd>Contains the login name of the user who makes the delta (that is, who executed a <i>get</i> for editing).</dd> 
<dt>&lt;<i>date</i>&gt;</dt> 
<dd>Contains the date that <i>get</i> <b>-e</b> was executed, in the format used by the <i>prs</i> <b>:D:</b> data keyword.</dd> 
<dt>&lt;<i>time</i>&gt;</dt> 
<dd>Contains the time that <i>get</i> <b>-e</b> was executed, in the format used by the <i>prs</i> <b>:T:</b> data keyword.</dd>
</dl>
<p>If there is more than one named file or if a directory or standard input is named, each pathname shall be written before each of the preceding lines:</p>
 <pre>&quot;\n%s:\n&quot;, &lt;<i>pathname</i>&gt;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for optional informative messages concerning SCCS files with no impending deltas, and for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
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
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>delta</i></i>, <i><i>get</i></i>, <i><i>sccs</i></i>, <i><i>unget</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
