---
title: "delta(1)"
name: "delta"
section: "1"
letter: "d"
url: "/docs/linux/man/1-delta/"
description: "delta – make a delta (change) to an SCCS file (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>delta – make a delta (change) to an SCCS file (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>delta [-nps] [-g list] [-m mrlist] [-r SID] [-y[comment]] file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>delta</i> utility shall be used to permanently introduce into the named SCCS files changes that were made to the files retrieved by <i>get</i> (called the <i>g-files</i>, or generated files).</p> <h2>OPTIONS</h2>
<p>The <i>delta</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that the <b>-y</b> option has an optional option-argument. This optional option-argument shall not be presented as a separate argument.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-r </b><i>SID</i></dt> 
<dd>Uniquely identify which delta is to be made to the SCCS file. The use of this option shall be necessary only if two or more outstanding <i>get</i> commands for editing (<i>get</i> <b>-e</b>) on the same SCCS file were done by the same person (login name). The SID value specified with the <b>-r</b> option can be either the SID specified on the <i>get</i> command line or the SID to be made as reported by the <i>get</i> utility; see <i><i>get</i></i>.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress the report to standard output of the activity associated with each <i>file</i>. See the STDOUT section.</dd> 
<dt><b>-n</b></dt> 
<dd>Specify retention of the edited <i>g-file</i> (normally removed at completion of delta processing).</dd> 
<dt><b>-g </b><i>list</i></dt> 
<dd>Specify a <i>list</i> (see <i><i>get</i></i> for the definition of <i>list</i>) of deltas that shall be ignored when the file is accessed at the change level (SID) created by this delta.</dd> 
<dt><b>-m </b><i>mrlist</i></dt> 
<dd>Specify a modification request (MR) number that the application shall supply as the reason for creating the new delta. This shall be used if the SCCS file has the <b>v</b> flag set; see <i><i>admin</i></i>.</dd>
</dl> <p>If <b>-m</b> is not used and <b>'-'</b> is not specified as a file argument, and the standard input is a terminal, the prompt described in the STDOUT section shall be written to standard output before the standard input is read; if the standard input is not a terminal, no prompt shall be issued.</p>
<p>MRs in a list shall be separated by &lt;blank&gt; characters or escaped &lt;newline&gt; characters. An unescaped &lt;newline&gt; shall terminate the MR list. The escape character is &lt;backslash&gt;.</p>
<p>If the <b>v</b> flag has a value, it shall be taken to be the name of a program which validates the correctness of the MR numbers. If a non-zero exit status is returned from the MR number validation program, the <i>delta</i> utility shall terminate. (It is assumed that the MR numbers were not all valid.)</p> <dl> 
<dt><b>-y</b><b>[</b><i>comment</i><b>]</b></dt> 
<dd>Describe the reason for making the delta. The <i>comment</i> shall be an arbitrary group of lines that would meet the definition of a text file. Implementations shall support <i>comment</i>s from zero to 512 bytes and may support longer values. A null string (specified as either <b>-y</b>, <b>-y</b><b>&quot;&quot;</b>, or in response to a prompt for a comment) shall be considered a valid <i>comment</i>.</dd>
</dl> <p>If <b>-y</b> is not specified and <b>'-'</b> is not specified as a file argument, and the standard input is a terminal, the prompt described in the STDOUT section shall be written to standard output before the standard input is read; if the standard input is not a terminal, no prompt shall be issued. An unescaped &lt;newline&gt; shall terminate the comment text. The escape character is &lt;backslash&gt;.</p>
<p>The <b>-y</b> option shall be required if the <i>file</i> operand is specified as <b>'-'</b>.</p> <dl> 
<dt><b>-p</b></dt> 
<dd>Write (to standard output) the SCCS file differences before and after the delta is applied in <i>diff</i> format; see <i><i>diff</i></i>.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of an existing SCCS file or a directory. If <i>file</i> is a directory, the <i>delta</i> utility shall behave as though each file in the directory were specified as a named file, except that non-SCCS files (last component of the pathname does not begin with <b>s.</b>) and unreadable files shall be silently ignored.</dd>
</dl> <p>If exactly one <i>file</i> operand appears, and it is <b>'-'</b>, the standard input shall be read; each line of the standard input shall be taken to be the name of an SCCS file to be processed. Non-SCCS files and unreadable files shall be silently ignored.</p> <h2>STDIN</h2>
<p>The standard input shall be a text file used only in the following cases:</p>
<dl> 
<dt> *</dt> 
<dd>To read an <i>mrlist</i> or a <i>comment</i> (see the <b>-m</b> and <b>-y</b> options).</dd> 
<dt> *</dt> 
<dd>A <i>file</i> operand shall be specified as <b>'-'</b>. In this case, the <b>-y</b> option must be used to specify the comment, and if the SCCS file has the <b>v</b> flag set, the <b>-m</b> option must also be used to specify the MR list.</dd>
</dl> <h2>INPUT FILES</h2>
<p>Input files shall be text files whose data is to be included in the SCCS files. If the first character of any line of an input file is &lt;SOH&gt; in the POSIX locale, the results are unspecified. If this file contains more than 99999 lines, the number of lines recorded in the header for this file shall be 99999 for this delta.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>delta</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error, and informative messages written to standard output.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd> 
<dt><i>TZ</i></dt> 
<dd>Determine the timezone in which the time and date are written in the SCCS file. If the <i>TZ</i> variable is unset or NULL, an unspecified system default timezone is used.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>If SIGINT is caught, temporary files shall be cleaned up and <i>delta</i> shall exit with a non-zero exit code. The standard action shall be taken for all other signals; see <i>Section 1.4</i>, <i>Utility Description Defaults</i>.</p> <h2>STDOUT</h2>
<p>The standard output shall be used only for the following messages in the POSIX locale:</p>
<dl> 
<dt> *</dt> 
<dd>Prompts (see the <b>-m</b> and <b>-y</b> options) in the following formats:</dd>
</dl>  <pre>&quot;MRs? &quot;</pre>
<pre>&quot;comments? &quot;</pre> <p>The MR prompt, if written, shall always precede the comments prompt.</p> <dl> 
<dt> *</dt> 
<dd>A report of each file's activities (unless the <b>-s</b> option is specified) in the following format:</dd>
</dl>  <pre>&quot;%s\n%d inserted\n%d deleted\n%d unchanged\n&quot;, &lt;<i>New SID</i>&gt;,
    &lt;<i>number of lines inserted</i>&gt;, &lt;<i>number of lines deleted</i>&gt;,
    &lt;<i>number of lines unchanged</i>&gt;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>Any SCCS files updated shall be files of an unspecified format.</p> <h2>EXTENDED DESCRIPTION</h2> <h3>System Date and Time</h3>
<p>When a delta is added to an SCCS file, the system date and time shall be recorded for the new delta. If a <i>get</i> is performed using an SCCS file with a date recorded apparently in the future, the behavior is unspecified.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Problems can arise if the system date and time have been modified (for example, put forward and then back again, or unsynchronized clocks across a network) and can also arise when different values of the <i>TZ</i> environment variable are used.</p>
<p>Problems of a similar nature can also arise for the operation of the <i>get</i> utility, which records the date and time in the file body.</p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 1.4</i>, <i>Utility Description Defaults</i>, <i><i>admin</i></i>, <i><i>diff</i></i>, <i><i>get</i></i>, <i><i>prs</i></i>, <i><i>rmdel</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
