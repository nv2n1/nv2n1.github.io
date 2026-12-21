---

title: "getconf(1)"
name: "getconf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getconf/"
description: "getconf – get configuration values"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getconf – get configuration values</p> <h2>SYNOPSIS</h2>
<pre><code>getconf [-v specification] system_var
getconf [-v specification] path_var pathname</code></pre><h2>DESCRIPTION</h2>
<p>In the first synopsis form, the <i>getconf</i> utility shall write to the standard output the value of the variable specified by the <i>system_var</i> operand.</p>
<p>In the second synopsis form, the <i>getconf</i> utility shall write to the standard output the value of the variable specified by the <i>path_var</i> operand for the path specified by the <i>pathname</i> operand.</p>
<p>The value of each configuration variable shall be determined as if it were obtained by calling the function from which it is defined to be available by this volume of POSIX.1‐2017 or by the System Interfaces volume of POSIX.1‐2017 (see the OPERANDS section). The value shall reflect conditions in the current operating environment.</p> <h2>OPTIONS</h2>
<p>The <i>getconf</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following option shall be supported:</p>
<dl> 
<dt><b>-v </b><i>specification</i></dt> 
<dd>Indicate a specific specification and version for which configuration variables shall be determined. If this option is not specified, the values returned correspond to an implementation default conforming compilation environment.</dd>
</dl> <p>If the command:</p>
 <pre>getconf _POSIX_V7_ILP32_OFF32</pre> <p>does not write <b>&quot;-1\n&quot;</b> or <b>&quot;undefined\n&quot;</b> to standard output, then commands of the form:</p>
 <pre>getconf -v POSIX_V7_ILP32_OFF32 ...</pre> <p>determine values for configuration variables corresponding to the POSIX_V7_ILP32_OFF32 compilation environment specified in <i><i>c99</i></i>, the EXTENDED DESCRIPTION.</p>
<p>If the command:</p>
 <pre>getconf _POSIX_V7_ILP32_OFFBIG</pre> <p>does not write <b>&quot;-1\n&quot;</b> or <b>&quot;undefined\n&quot;</b> to standard output, then commands of the form:</p>
 <pre>getconf -v POSIX_V7_ILP32_OFFBIG ...</pre> <p>determine values for configuration variables corresponding to the POSIX_V7_ILP32_OFFBIG compilation environment specified in <i><i>c99</i></i>, the EXTENDED DESCRIPTION.</p>
<p>If the command:</p>
 <pre>getconf _POSIX_V7_LP64_OFF64</pre> <p>does not write <b>&quot;-1\n&quot;</b> or <b>&quot;undefined\n&quot;</b> to standard output, then commands of the form:</p>
 <pre>getconf -v POSIX_V7_LP64_OFF64 ...</pre> <p>determine values for configuration variables corresponding to the POSIX_V7_LP64_OFF64 compilation environment specified in <i><i>c99</i></i>, the EXTENDED DESCRIPTION.</p>
<p>If the command:</p>
 <pre>getconf _POSIX_V7_LPBIG_OFFBIG</pre> <p>does not write <b>&quot;-1\n&quot;</b> or <b>&quot;undefined\n&quot;</b> to standard output, then commands of the form:</p>
 <pre>getconf -v POSIX_V7_LPBIG_OFFBIG ...</pre> <p>determine values for configuration variables corresponding to the POSIX_V7_LPBIG_OFFBIG compilation environment specified in <i><i>c99</i></i>, the EXTENDED DESCRIPTION.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>path_var</i></dt> 
<dd>A name of a configuration variable. All of the variables in the Variable column of the table in the DESCRIPTION of the <i>fpathconf</i>() function defined in the System Interfaces volume of POSIX.1‐2017, without the enclosing braces, shall be supported. The implementation may add other local variables.</dd> 
<dt><i>pathname</i></dt> 
<dd>A pathname for which the variable specified by <i>path_var</i> is to be determined.</dd> 
<dt><i>system_var</i></dt> 
<dd>A name of a configuration variable. All of the following variables shall be supported:</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>The names in the Variable column of the table in the DESCRIPTION of the <i>sysconf</i>() function in the System Interfaces volume of POSIX.1‐2017, except for the entries corresponding to _SC_CLK_TCK, _SC_GETGR_R_SIZE_MAX, and _SC_GETPW_R_SIZE_MAX, without the enclosing braces.</dd>
</dl> <p>For compatibility with earlier versions, the following variable names shall also be supported: POSIX2_C_BIND POSIX2_C_DEV POSIX2_CHAR_TERM POSIX2_FORT_DEV POSIX2_FORT_RUN POSIX2_LOCALEDEF POSIX2_SW_DEV POSIX2_UPE POSIX2_VERSION</p>
<p>and shall be equivalent to the same name prefixed with an &lt;underscore&gt;. This requirement may be removed in a future version.</p> <dl> 
<dt> *</dt> 
<dd>The names of the symbolic constants used as the <i>name</i> argument of the <i>confstr</i>() function in the System Interfaces volume of POSIX.1‐2017, without the _CS_ prefix.</dd> 
<dt> *</dt> 
<dd>The names of the symbolic constants listed under the headings ``Maximum Values'' and ``Minimum Values'' in the description of the <i>&lt;limits.h&gt;</i> header in the Base Definitions volume of POSIX.1‐2017, without the enclosing braces.</dd>
</dl> <p>For compatibility with earlier versions, the following variable names shall also be supported: POSIX2_BC_BASE_MAX POSIX2_BC_DIM_MAX POSIX2_BC_SCALE_MAX POSIX2_BC_STRING_MAX POSIX2_COLL_WEIGHTS_MAX POSIX2_EXPR_NEST_MAX POSIX2_LINE_MAX POSIX2_RE_DUP_MAX</p>
<p>and shall be equivalent to the same name prefixed with an &lt;underscore&gt;. This requirement may be removed in a future version.</p> <p>The implementation may add other local values.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>getconf</i>:</p>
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
<p>If the specified variable is defined on the system and its value is described to be available from the <i>confstr</i>() function defined in the System Interfaces volume of POSIX.1‐2017, its value shall be written in the following format:</p>
 <pre>&quot;%s\n&quot;, &lt;<i>value</i>&gt;</pre> <p>Otherwise, if the specified variable is defined on the system, its value shall be written in the following format:</p>
 <pre>&quot;%d\n&quot;, &lt;<i>value</i>&gt;</pre> <p>If the specified variable is valid, but is undefined on the system, <i>getconf</i> shall write using the following format:</p>
 <pre>&quot;undefined\n&quot;</pre> <p>If the variable name is invalid or an error occurs, nothing shall be written to standard output.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>The specified variable is valid and information about its current state was written successfully.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>The following example illustrates the value of {NGROUPS_MAX}:</p>
 <pre>getconf NGROUPS_MAX</pre> <p>The following example illustrates the value of {NAME_MAX} for a specific directory:</p>
 <pre>getconf NAME_MAX /usr</pre> <p>The following example shows how to deal more carefully with results that might be unspecified:</p>
 <pre>if value=$(getconf PATH_MAX /usr); then
    if [ &quot;$value&quot; = &quot;undefined&quot; ]; then
        echo PATH_MAX in /usr is indeterminate.
    else
        echo PATH_MAX in /usr is $value.
    fi
else
    echo Error in getconf.
fi</pre> <h2>RATIONALE</h2>
<p>The original need for this utility, and for the <i>confstr</i>() function, was to provide a way of finding the configuration-defined default value for the <i>PATH</i> environment variable. Since <i>PATH</i> can be modified by the user to include directories that could contain utilities replacing the standard utilities, shell scripts need a way to determine the system-supplied <i>PATH</i> environment variable value that contains the correct search path for the standard utilities. It was later suggested that access to the other variables described in this volume of POSIX.1‐2017 could also be useful to applications.</p>
<p>This functionality of <i>getconf</i> would not be adequately subsumed by another command such as:</p>
 <pre>grep <i>var</i> /etc/conf</pre> <p>because such a strategy would provide correct values for neither those variables that can vary at runtime, nor those that can vary depending on the path.</p>
<p>Early proposal versions of <i>getconf</i> specified exit status 1 when the specified variable was valid, but not defined on the system. The output string <b>&quot;undefined&quot;</b> is now used to specify this case with exit code 0 because so many things depend on an exit code of zero when an invoked utility is successful.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>c99</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, <i><b>&lt;limits.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>confstr</i>()</i>, <i><i>fpathconf</i>()</i>, <i><i>sysconf</i>()</i>, <i><i>system</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
