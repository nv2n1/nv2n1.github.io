---
title: "asa(1)"
name: "asa"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asa/"
description: "asa – interpret carriage-control characters"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>asa — interpret carriage-control characters</p> <h2>SYNOPSIS</h2>
<pre><code>asa [file...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>asa</i> utility shall write its input files to standard output, mapping carriage-control characters from the text files to line-printer control sequences in an implementation-defined manner.</p>
<p>The first character of every line shall be removed from the input, and the following actions are performed.</p>
<p>If the character removed is:</p>
<dl> 
<dt>&lt;space&gt;</dt> 
<dd>The rest of the line is output without change.</dd> 
<dt>0</dt> 
<dd>A &lt;newline&gt; is output, then the rest of the input line.</dd> 
<dt>1</dt> 
<dd>One or more implementation-defined characters that causes an advance to the next page shall be output, followed by the rest of the input line.</dd> 
<dt>+</dt> 
<dd>The &lt;newline&gt; of the previous line shall be replaced with one or more implementation-defined characters that causes printing to return to column position 1, followed by the rest of the input line. If the <b>'+'</b> is the first character in the input, it shall be equivalent to &lt;space&gt;.</dd>
</dl>
<p>The action of the <i>asa</i> utility is unspecified upon encountering any character other than those listed above as the first character in a line.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of a text file used for input. If no <i>file</i> operands are specified, the standard input shall be used.</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall be used if no <i>file</i> operands are specified, and shall be used if a <i>file</i> operand is <b>'-'</b> and the implementation treats the <b>'-'</b> as meaning standard input. Otherwise, the standard input shall not be used. See the INPUT FILES section.</p> <h2>INPUT FILES</h2>
<p>The input files shall be text files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>asa</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd> <br/> Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The standard output shall be the text from the input file modified as described in the DESCRIPTION section.</p> <h2>STDERR</h2>
<p>None.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>All input files were output successfully.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The following command:</dd>
</dl>  <pre>asa <i>file</i></pre> <p>permits the viewing of <i>file</i> (created by a program using FORTRAN-style carriage-control characters) on a terminal.</p> <dl> 
<dt> 2.</dt> 
<dd>The following command:</dd>
</dl>  <pre>a.out | asa | lp</pre> <p>formats the FORTRAN output of <b>a.out</b> and directs it to the printer.</p> <h2>RATIONALE</h2>
<p>The <i>asa</i> utility is needed to map ``standard'' FORTRAN 77 output into a form acceptable to contemporary printers. Usually, <i>asa</i> is used to pipe data to the <i>lp</i> utility; see <i>lp</i>.</p>
<p>This utility is generally used only by FORTRAN programs. The standard developers decided to retain <i>asa</i> to avoid breaking the historical large base of FORTRAN applications that put carriage-control characters in their output files. There is no requirement that a system have a FORTRAN compiler in order to run applications that need <i>asa</i>.</p>
<p>Historical implementations have used an ASCII &lt;form-feed&gt; in response to a 1 and an ASCII &lt;carriage-return&gt; in response to a <b>'+'</b>. It is suggested that implementations treat characters other than 0, 1, and <b>'+'</b> as &lt;space&gt; in the absence of any compelling reason to do otherwise. However, the action is listed here as ``unspecified'', permitting an implementation to provide extensions to access fast multiple-line slewing and channel seeking in a non-portable manner.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>fort77</i></i>, <i><i>lp</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
