---

title: "umask(1)"
name: "umask"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umask/"
description: "umask – get or set the file mode creation mask"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>umask – get or set the file mode creation mask</p> <h2>SYNOPSIS</h2>
<pre><code>umask [-S] [mask]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>umask</i> utility shall set the file mode creation mask of the current shell execution environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>) to the value specified by the <i>mask</i> operand. This mask shall affect the initial value of the file permission bits of subsequently created files. If <i>umask</i> is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(umask 002)
nohup umask ...
find . -exec umask ... \;</pre> <p>it shall not affect the file mode creation mask of the caller's environment.</p>
<p>If the <i>mask</i> operand is not specified, the <i>umask</i> utility shall write to standard output the value of the file mode creation mask of the invoking process.</p> <h2>OPTIONS</h2>
<p>The <i>umask</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported:</p>
<dl> 
<dt><b>-S</b></dt> 
<dd>Produce symbolic output.</dd>
</dl>
<p>The default output style is unspecified, but shall be recognized on a subsequent invocation of <i>umask</i> on the same system as a <i>mask</i> operand to restore the previous file mode creation mask.</p> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>mask</i></dt> 
<dd>A string specifying the new file mode creation mask. The string is treated in the same way as the <i>mode</i> operand described in the EXTENDED DESCRIPTION section for <i>chmod</i>.</dd>
</dl> <p>For a <i>symbolic_mode</i> value, the new value of the file mode creation mask shall be the logical complement of the file permission bits portion of the file mode specified by the <i>symbolic_mode</i> string.</p>
<p>In a <i>symbolic_mode</i> value, the permissions <i>op</i> characters <b>'+'</b> and <b>'-'</b> shall be interpreted relative to the current file mode creation mask; <b>'+'</b> shall cause the bits for the indicated permissions to be cleared in the mask; <b>'-'</b> shall cause the bits for the indicated permissions to be set in the mask.</p>
<p>The interpretation of <i>mode</i> values that specify file mode bits other than the file permission bits is unspecified.</p>
<p>In the octal integer form of <i>mode</i>, the specified bits are set in the file mode creation mask.</p>
<p>The file mode creation mask shall be set to the resulting numeric value.</p>
<p>The default output of a prior invocation of <i>umask</i> on the same system with no operand also shall be recognized as a <i>mask</i> operand.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>umask</i>:</p>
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
<p>When the <i>mask</i> operand is not specified, the <i>umask</i> utility shall write a message to standard output that can later be used as a <i>umask</i> <i>mask</i> operand.</p>
<p>If <b>-S</b> is specified, the message shall be in the following format:</p>
 <pre>&quot;u=%s,g=%s,o=%s\n&quot;, &lt;<i>owner permissions</i>&gt;, &lt;<i>group permissions</i>&gt;,
    &lt;<i>other permissions</i>&gt;</pre> <p>where the three values shall be combinations of letters from the set {<i>r</i>, <i>w</i>, <i>x</i>}; the presence of a letter shall indicate that the corresponding bit is clear in the file mode creation mask.</p>
<p>If a <i>mask</i> operand is specified, there shall be no output written to standard output.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>The file mode creation mask was successfully changed, or no <i>mask</i> operand was supplied.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Since <i>umask</i> affects the current shell execution environment, it is generally provided as a shell regular built-in.</p>
<p>In contrast to the negative permission logic provided by the file mode creation mask and the octal number form of the <i>mask</i> argument, the symbolic form of the <i>mask</i> argument specifies those permissions that are left alone.</p> <h2>EXAMPLES</h2>
<p>Either of the commands:</p>
 <pre>umask a=rx,ug+w</pre>
<pre>umask 002</pre> <p>sets the mode mask so that subsequently created files have their S_IWOTH bit cleared.</p>
<p>After setting the mode mask with either of the above commands, the <i>umask</i> command can be used to write out the current value of the mode mask:</p>
 <pre><b>$ </b>umask
<b>0002</b></pre> <p>(The output format is unspecified, but historical implementations use the octal integer mode format.)</p>
 <pre><b>$ </b>umask -S
<b>u=rwx,g=rwx,o=rx</b></pre> <p>Either of these outputs can be used as the mask operand to a subsequent invocation of the <i>umask</i> utility.</p>
<p>Assuming the mode mask is set as above, the command:</p>
 <pre>umask g-w</pre> <p>sets the mode mask so that subsequently created files have their S_IWGRP and S_IWOTH bits cleared.</p>
<p>The command:</p>
 <pre>umask -- -w</pre> <p>sets the mode mask so that subsequently created files have all their write bits cleared. Note that <i>mask</i> operands <b>-r</b>, <b>-w</b>, <b>-x</b> or anything beginning with a &lt;hyphen-minus&gt;, must be preceded by <b>&quot;--&quot;</b> to keep it from being interpreted as an option.</p> <h2>RATIONALE</h2>
<p>Since <i>umask</i> affects the current shell execution environment, it is generally provided as a shell regular built-in. If it is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(umask 002)
nohup umask ...
find . -exec umask ... \;</pre> <p>it does not affect the file mode creation mask of the environment of the caller.</p>
<p>The description of the historical utility was modified to allow it to use the symbolic modes of <i>chmod</i>. The <b>-s</b> option used in early proposals was changed to <b>-S</b> because <b>-s</b> could be confused with a <i>symbolic_mode</i> form of mask referring to the S_ISUID and S_ISGID bits.</p>
<p>The default output style is unspecified to permit implementors to provide migration to the new symbolic style at the time most appropriate to their users. A <b>-o</b> flag to force octal mode output was omitted because the octal mode may not be sufficient to specify all of the information that may be present in the file mode creation mask when more secure file access permission checks are implemented.</p>
<p>It has been suggested that trusted systems developers might appreciate ameliorating the requirement that the mode mask ``affects'' the file access permissions, since it seems access control lists might replace the mode mask to some degree. The wording has been changed to say that it affects the file permission bits, and it leaves the details of the behavior of how they affect the file access permissions to the description in the System Interfaces volume of POSIX.1‐2017.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Chapter 2</i>, <i>Shell Command Language</i>, <i><i>chmod</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>umask</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
