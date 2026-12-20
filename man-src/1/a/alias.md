---
title: "alias(1)"
name: "alias"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alias/"
description: "alias – define or display aliases"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>alias — define or display aliases</p> <h2>SYNOPSIS</h2>
<pre><code>alias [alias-name[=string]...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>alias</i> utility shall create or redefine alias definitions or write the values of existing alias definitions to standard output. An alias definition provides a string value that shall replace a command name when it is encountered; see <i>Section 2.3.1</i>, <i>Alias Substitution</i>.</p>
<p>An alias definition shall affect the current shell execution environment and the execution environments of the subshells of the current shell. When used as specified by this volume of POSIX.1‐2017, the alias definition shall not affect the parent process of the current shell nor any utility environment invoked by the shell; see <i>Section 2.12</i>, <i>Shell Execution Environment</i>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>alias-name</i></dt> 
<dd>Write the alias definition to standard output.</dd> 
<dt><i>alias-name</i>=<i>string</i></dt> 
<dd> <br/> Assign the value of <i>string</i> to the alias <i>alias-name</i>.</dd>
</dl>
<p>If no operands are given, all alias definitions shall be written to standard output.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>alias</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd> <br/> Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The format for displaying aliases (when no operands or only <i>name</i> operands are specified) shall be:</p>
 <pre>&quot;%s=%s\n&quot;, <i>name</i>, <i>value</i></pre> <p>The <i>value</i> string shall be written with appropriate quoting so that it is suitable for reinput to the shell. See the description of shell quoting in <i>Section 2.2</i>, <i>Quoting</i>.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>One of the <i>name</i> operands specified did not have an alias definition, or an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Create a short alias for a commonly used <i>ls</i> command:</dd>
</dl>  <pre>alias lf=&quot;ls -CF&quot;</pre> <dl> 
<dt> 2.</dt> 
<dd>Create a simple ``redo'' command to repeat previous entries in the command history file:</dd>
</dl>  <pre>alias r='fc -s'</pre> <dl> 
<dt> 3.</dt> 
<dd>Use 1K units for <i>du</i>:</dd>
</dl>  <pre>alias du=du\ -k</pre> <dl> 
<dt> 4.</dt> 
<dd>Set up <i>nohup</i> so that it can deal with an argument that is itself an alias name:</dd>
</dl>  <pre>alias nohup=&quot;nohup &quot;</pre> <h2>RATIONALE</h2>
<p>The <i>alias</i> description is based on historical KornShell implementations. Known differences exist between that and the C shell. The KornShell version was adopted to be consistent with all the other KornShell features in this volume of POSIX.1‐2017, such as command line editing.</p>
<p>Since <i>alias</i> affects the current shell execution environment, it is generally provided as a shell regular built-in.</p>
<p>Historical versions of the KornShell have allowed aliases to be exported to scripts that are invoked by the same shell. This is triggered by the <i>alias</i> <b>-x</b> flag; it is allowed by this volume of POSIX.1‐2017 only when an explicit extension such as <b>-x</b> is used. The standard developers considered that aliases were of use primarily to interactive users and that they should normally not affect shell scripts called by those users; functions are available to such scripts.</p>
<p>Historical versions of the KornShell had not written aliases in a quoted manner suitable for reentry to the shell, but this volume of POSIX.1‐2017 has made this a requirement for all similar output. Therefore, consistency was chosen over this detail of historical practice.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.9.5</i>, <i>Function Definition Command</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
