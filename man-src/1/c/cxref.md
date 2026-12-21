---
title: "cxref(1)"
name: "cxref"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxref/"
description: "cxref – generate a C-language program cross-reference table (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>cxref – generate a C-language program cross-reference table (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>cxref [-cs] [-o file] [-w num] [-D name[=def]]... [-I dir]...
    [-U name]... file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cxref</i> utility shall analyze a collection of C-language <i>file</i>s and attempt to build a cross-reference table. Information from <b>#define</b> lines shall be included in the symbol table. A sorted listing shall be written to standard output of all symbols (auto, static, and global) in each <i>file</i> separately, or with the <b>-c</b> option, in combination. Each symbol shall contain an &lt;asterisk&gt; before the declaring reference.</p> <h2>OPTIONS</h2>
<p>The <i>cxref</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that the order of the <b>-D</b>, <b>-I</b>, and <b>-U</b> options (which are identical to their interpretation by <i>c99</i>) is significant. The following options shall be supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Write a combined cross-reference of all input files.</dd> 
<dt><b>-s</b></dt> 
<dd>Operate silently; do not print input filenames.</dd> 
<dt><b>-o </b><i>file</i></dt> 
<dd>Direct output to named <i>file</i>.</dd> 
<dt><b>-w </b><i>num</i></dt> 
<dd>Format output no wider than <i>num</i> (decimal) columns. This option defaults to 80 if <i>num</i> is not specified or is less than 51.</dd> 
<dt><b>-D</b></dt> 
<dd>Equivalent to <i>c99</i>.</dd> 
<dt><b>-I</b></dt> 
<dd>Equivalent to <i>c99</i>.</dd> 
<dt><b>-U</b></dt> 
<dd>Equivalent to <i>c99</i>.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of a C-language source file.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>The input files are C-language source files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>cxref</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_COLLATE</i></dt> 
<dd>Determine the locale for the ordering of the output.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The standard output shall be used for the cross-reference listing, unless the <b>-o</b> option is used to select a different output file.</p>
<p>The format of standard output is unspecified, except that the following information shall be included:</p>
<dl> 
<dt> *</dt> 
<dd>If the <b>-c</b> option is not specified, each portion of the listing shall start with the name of the input file on a separate line.</dd> 
<dt> *</dt> 
<dd>The name line shall be followed by a sorted list of symbols, each with its associated location pathname, the name of the function in which it appears (if it is not a function name itself), and line number references.</dd> 
<dt> *</dt> 
<dd>Each line number may be preceded by an &lt;asterisk&gt; (<b>'*'</b>) flag, meaning that this is the declaring reference. Other single-character flags, with implementation-defined meanings, may be included.</dd>
</dl> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>The output file named by the <b>-o</b> option shall be used instead of standard output.</p> <h2>EXTENDED DESCRIPTION</h2>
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
<p><i><i>c99</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
