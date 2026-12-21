---
title: "val(1)"
name: "val"
section: "1"
letter: "v"
url: "/docs/linux/man/1-val/"
description: "val – validate SCCS files (DEVELOPMENT)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>val – validate SCCS files (<b>DEVELOPMENT</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>val -
val [-s] [-m name] [-r SID] [-y type] file...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>val</i> utility shall determine whether the specified <i>file</i> is an SCCS file meeting the characteristics specified by the options.</p> <h2>OPTIONS</h2>
<p>The <i>val</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except that the usage of the <b>'-'</b> operand is not strictly as intended by the guidelines (that is, reading options and operands from standard input).</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-m </b><i>name</i></dt> 
<dd>Specify a <i>name</i>, which is compared with the SCCS %<b>M</b>% keyword in <i>file</i>; see <i><i>get</i></i>.</dd> 
<dt><b>-r </b><i>SID</i></dt> 
<dd>Specify a <i>SID</i> (SCCS Identification String), an SCCS delta number. A check shall be made to determine whether the <i>SID</i> is ambiguous (for example, <b>-r 1</b> is ambiguous because it physically does not exist but implies 1.1, 1.2, and so on, which may exist) or invalid (for example, <b>-r 1.0</b> or <b>-r 1.1.0</b> are invalid because neither case can exist as a valid delta number). If the <i>SID</i> is valid and not ambiguous, a check shall be made to determine whether it actually exists.</dd> 
<dt><b>-s</b></dt> 
<dd>Silence the diagnostic message normally written to standard output for any error that is detected while processing each named file on a given command line.</dd> 
<dt><b>-y </b><i>type</i></dt> 
<dd>Specify a <i>type</i>, which shall be compared with the SCCS %<b>Y</b>% keyword in <i>file</i>; see <i><i>get</i></i>.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of an existing SCCS file. If exactly one <i>file</i> operand appears, and it is <b>'-'</b>, the standard input shall be read: each line shall be independently processed as if it were a command line argument list. (However, the line is not subjected to any of the shell word expansions, such as parameter expansion or quote removal.)</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall be a text file used only when the <i>file</i> operand is specified as <b>'-'</b>.</p> <h2>INPUT FILES</h2>
<p>Any SCCS files processed shall be files of an unspecified format.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>val</i>:</p>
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
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The standard output shall consist of informative messages about either:</p>
<dl> 
<dt> 1.</dt> 
<dd>Each file processed</dd> 
<dt> 2.</dt> 
<dd>Each command line read from standard input</dd>
</dl>
<p>If the standard input is not used, for each <i>file</i> operand yielding a discrepancy, the output line shall have the following format:</p>
 <pre>&quot;%s: %s\n&quot;, &lt;<i>pathname</i>&gt;, &lt;<i>unspecified string</i>&gt;</pre> <p>If the standard input is used, for each input line yielding a discrepancy, the output shall have the following format:</p>
 <pre>&quot;%s\n\n %s: %s\n&quot;, &lt;<i>input</i>&gt;, &lt;<i>pathname</i>&gt;, &lt;<i>unspecified string</i>&gt;</pre> <p>where &lt;<i>input</i>&gt; is the input line minus its terminating &lt;newline&gt;.</p> <h2>STDERR</h2>
<p>Not used.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The 8-bit code returned by <i>val</i> shall be a disjunction of the possible errors; that is, it can be interpreted as a bit string where set bits are interpreted as follows:</p>
<table> <tr> <td>0x80</td> <td style="text-align: center;">=</td> <td>Missing file argument.</td> </tr> <tr> <td>0x40</td> <td style="text-align: center;">=</td> <td>Unknown or duplicate option.</td> </tr> <tr> <td>0x20</td> <td style="text-align: center;">=</td> <td>Corrupted SCCS file.</td> </tr> <tr> <td>0x10</td> <td style="text-align: center;">=</td> <td>Cannot open file or file not SCCS.</td> </tr> <tr> <td>0x08</td> <td style="text-align: center;">=</td> <td><i>SID</i> is invalid or ambiguous.</td> </tr> <tr> <td>0x04</td> <td style="text-align: center;">=</td> <td><i>SID</i> does not exist.</td> </tr> <tr> <td>0x02</td> <td style="text-align: center;">=</td> <td>%<b>Y</b>%, <b>-y</b> mismatch.</td> </tr> <tr> <td>0x01</td> <td style="text-align: center;">=</td> <td>%<b>M</b>%, <b>-m</b> mismatch.</td> </tr>
</table>
<p>Note that <i>val</i> can process two or more files on a given command line and can process multiple command lines (when reading the standard input). In these cases an aggregate code shall be returned: a logical OR of the codes generated for each command line and file processed.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Since the <i>val</i> exit status sets the 0x80 bit, shell applications checking <b>&quot;$?&quot;</b> cannot tell if it terminated due to a missing file argument or receipt of a signal.</p> <h2>EXAMPLES</h2>
<p>In a directory with three SCCS files—<b>s.x</b> (of <b>t</b> type ``text''), <b>s.y</b>, and <b>s.z</b> (a corrupted file)—the following command could produce the output shown:</p>
 <pre>val - &lt;&lt;EOF
-y source s.x
-m y s.y
s.z
EOF
-y source s.x</pre>
<pre>    s.x: %Y%, -y mismatch
s.z</pre>
<pre>    s.z: corrupted SCCS file</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>admin</i></i>, <i><i>delta</i></i>, <i><i>get</i></i>, <i><i>prs</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
