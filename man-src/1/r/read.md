---

title: "read(1)"
name: "read"
section: "1"
letter: "r"
url: "/docs/linux/man/1-read/"
description: "read – read from standard input into shell variables"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>read – read from standard input into shell variables</p> <h2>SYNOPSIS</h2>
<pre><code>read [-r] var...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>read</i> utility shall read a single logical line from standard input into one or more shell variables.</p>
<p>By default, unless the <b>-r</b> option is specified, &lt;backslash&gt; shall act as an escape character. An unescaped &lt;backslash&gt; shall preserve the literal value of the following character, with the exception of a &lt;newline&gt;. If a &lt;newline&gt; follows the &lt;backslash&gt;, the <i>read</i> utility shall interpret this as line continuation. The &lt;backslash&gt; and &lt;newline&gt; shall be removed before splitting the input into fields. All other unescaped &lt;backslash&gt; characters shall be removed after splitting the input into fields.</p>
<p>If standard input is a terminal device and the invoking shell is interactive, <i>read</i> shall prompt for a continuation line when it reads an input line ending with a &lt;backslash&gt; &lt;newline&gt;, unless the <b>-r</b> option is specified.</p>
<p>The terminating &lt;newline&gt; (if any) shall be removed from the input and the results shall be split into fields as in the shell for the results of parameter expansion (see <i>Section 2.6.5</i>, <i>Field Splitting</i>); the first field shall be assigned to the first variable <i>var</i>, the second field to the second variable <i>var</i>, and so on. If there are fewer fields than there are <i>var</i> operands, the remaining <i>var</i>s shall be set to empty strings. If there are fewer <i>var</i>s than fields, the last <i>var</i> shall be set to a value comprising the following elements:</p>
<dl> 
<dt> *</dt> 
<dd>The field that corresponds to the last <i>var</i> in the normal assignment sequence described above</dd> 
<dt> *</dt> 
<dd>The delimiter(s) that follow the field corresponding to the last <i>var</i></dd> 
<dt> *</dt> 
<dd>The remaining fields and their delimiters, with trailing <i>IFS</i> white space ignored</dd>
</dl>
<p>The setting of variables specified by the <i>var</i> operands shall affect the current shell execution environment; see <i>Section 2.12</i>, <i>Shell Execution Environment</i>. If it is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(read foo)
nohup read ...
find . -exec read ... \;</pre> <p>it shall not affect the shell variables in the caller's environment.</p> <h2>OPTIONS</h2>
<p>The <i>read</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option is supported:</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Do not treat a &lt;backslash&gt; character in any special way. Consider each &lt;backslash&gt; to be part of the input line.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>var</i></dt> 
<dd>The name of an existing or nonexisting shell variable.</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall be a text file.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>read</i>:</p>
<dl> 
<dt><i>IFS</i></dt> 
<dd>Determine the internal field separators used to delimit fields; see <i>Section 2.5.3</i>, <i>Shell Variables</i>.</dd> 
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
<dt><i>PS2</i></dt> 
<dd>Provide the prompt string that an interactive shell shall write to standard error when a line ending with a &lt;backslash&gt; &lt;newline&gt; is read and the <b>-r</b> option was not specified.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used for diagnostic messages and prompts for continued input.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>End-of-file was detected or an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <b>-r</b> option is included to enable <i>read</i> to subsume the purpose of the <i>line</i> utility, which is not included in POSIX.1‐2008.</p> <h2>EXAMPLES</h2>
<p>The following command:</p>
 <pre>while read -r xx yy
do
    printf &quot;%s %s\n$yy$xx&quot;
done &lt; <i>input_file</i></pre> <p>prints a file with the first field of each line moved to the end of the line.</p> <h2>RATIONALE</h2>
<p>The <i>read</i> utility historically has been a shell built-in. It was separated off into its own utility to take advantage of the richer description of functionality introduced by this volume of POSIX.1‐2017.</p>
<p>Since <i>read</i> affects the current shell execution environment, it is generally provided as a shell regular built-in. If it is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(read foo)
nohup read ...
find . -exec read ... \;</pre> <p>it does not affect the shell variables in the environment of the caller.</p>
<p>Although the standard input is required to be a text file, and therefore will always end with a &lt;newline&gt; (unless it is an empty file), the processing of continuation lines when the <b>-r</b> option is not used can result in the input not ending with a &lt;newline&gt;. This occurs if the last line of the input file ends with a &lt;backslash&gt; &lt;newline&gt;. It is for this reason that ``if any'' is used in ``The terminating &lt;newline&gt; (if any) shall be removed from the input'' in the description. It is not a relaxation of the requirement for standard input to be a text file.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 2</i>, <i>Shell Command Language</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
