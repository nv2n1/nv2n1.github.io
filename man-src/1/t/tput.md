---

title: "tput(1)"
name: "tput"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tput/"
description: "tput – change terminal characteristics"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>tput – change terminal characteristics</p> <h2>SYNOPSIS</h2>
<pre><code>tput [-T type] operand...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>tput</i> utility shall display terminal-dependent information. The manner in which this information is retrieved is unspecified. The information displayed shall clear the terminal screen, initialize the user's terminal, or reset the user's terminal, depending on the operand given. The exact consequences of displaying this information are unspecified.</p> <h2>OPTIONS</h2>
<p>The <i>tput</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported:</p>
<dl> 
<dt><b>-T </b><i>type</i></dt> 
<dd>Indicate the type of terminal. If this option is not supplied and the <i>TERM</i> variable is unset or null, an unspecified default terminal type shall be used. The setting of <i>type</i> shall take precedence over the value in <i>TERM</i>.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following strings shall be supported as operands by the implementation in the POSIX locale:</p>
<dl> 
<dt><b>clear</b></dt> 
<dd>Display the clear-screen sequence.</dd> 
<dt><b>init</b></dt> 
<dd>Display the sequence that initializes the user's terminal in an implementation-defined manner.</dd> 
<dt><b>reset</b></dt> 
<dd>Display the sequence that resets the user's terminal in an implementation-defined manner.</dd>
</dl>
<p>If a terminal does not support any of the operations described by these operands, this shall not be considered an error condition.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>tput</i>:</p>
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
<dt><i>TERM</i></dt> 
<dd>Determine the terminal type. If this variable is unset or null, and if the <b>-T</b> option is not specified, an unspecified default terminal type shall be used.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>If standard output is a terminal device, it may be used for writing the appropriate sequence to clear the screen or reset or initialize the terminal. If standard output is not a terminal device, undefined results occur.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>The requested string was written successfully.</dd> 
<dt> 1</dt> 
<dd>Unspecified.</dd> 
<dt> 2</dt> 
<dd>Usage error.</dd> 
<dt> 3</dt> 
<dd>No information is available about the specified terminal type.</dd> 
<dt> 4</dt> 
<dd>The specified operand is invalid.</dd> 
<dt>&gt;4</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>If one of the operands is not available for the terminal, <i>tput</i> continues processing the remaining operands.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The difference between resetting and initializing a terminal is left unspecified, as they vary greatly based on hardware types. In general, resetting is a more severe action.</p>
<p>Some terminals use control characters to perform the stated functions, and on such terminals it might make sense to use <i>tput</i> to store the initialization strings in a file or environment variable for later use. However, because other terminals might rely on system calls to do this work, the standard output cannot be used in a portable manner, such as the following non-portable constructs:</p>
 <pre>ClearVar=`tput clear`
tput reset | mailx -s &quot;Wake Up&quot; ddg</pre> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Initialize the terminal according to the type of terminal in the environmental variable <i>TERM</i>. This command can be included in a <b>.profile</b> file.</dd>
</dl>  <pre>tput init</pre> <dl> 
<dt> 2.</dt> 
<dd>Reset a 450 terminal.</dd>
</dl>  <pre>tput -T 450 reset</pre> <h2>RATIONALE</h2>
<p>The list of operands was reduced to a minimum for the following reasons:</p>
<dl> 
<dt> *</dt> 
<dd>The only features chosen were those that were likely to be used by human users interacting with a terminal.</dd> 
<dt> *</dt> 
<dd>Specifying the full <i>terminfo</i> set was not considered desirable, but the standard developers did not want to select among operands.</dd> 
<dt> *</dt> 
<dd>This volume of POSIX.1‐2017 does not attempt to provide applications with sophisticated terminal handling capabilities, as that falls outside of its assigned scope and intersects with the responsibilities of other standards bodies.</dd>
</dl>
<p>The difference between resetting and initializing a terminal is left unspecified as this varies greatly based on hardware types. In general, resetting is a more severe action.</p>
<p>The exit status of 1 is historically reserved for finding out if a Boolean operand is not set. Although the operands were reduced to a minimum, the exit status of 1 should still be reserved for the Boolean operands, for those sites that wish to support them.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>stty</i></i>, <i><i>tabs</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
