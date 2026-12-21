---

title: "getopts(1)"
name: "getopts"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getopts/"
description: "getopts – parse utility options"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getopts – parse utility options</p> <h2>SYNOPSIS</h2>
<pre><code>getopts optstring name [arg...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getopts</i> utility shall retrieve options and option-arguments from a list of parameters. It shall support the Utility Syntax Guidelines 3 to 10, inclusive, described in the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>Each time it is invoked, the <i>getopts</i> utility shall place the value of the next option in the shell variable specified by the <i>name</i> operand and the index of the next argument to be processed in the shell variable <i>OPTIND</i>. Whenever the shell is invoked, <i>OPTIND</i> shall be initialized to 1.</p>
<p>When the option requires an option-argument, the <i>getopts</i> utility shall place it in the shell variable <i>OPTARG</i>. If no option was found, or if the option that was found does not have an option-argument, <i>OPTARG</i> shall be unset.</p>
<p>If an option character not contained in the <i>optstring</i> operand is found where an option character is expected, the shell variable specified by <i>name</i> shall be set to the &lt;question-mark&gt; (<b>'?'</b>) character. In this case, if the first character in <i>optstring</i> is a &lt;colon&gt; (<b>':'</b>), the shell variable <i>OPTARG</i> shall be set to the option character found, but no output shall be written to standard error; otherwise, the shell variable <i>OPTARG</i> shall be unset and a diagnostic message shall be written to standard error. This condition shall be considered to be an error detected in the way arguments were presented to the invoking application, but shall not be an error in <i>getopts</i> processing.</p>
<p>If an option-argument is missing:</p>
<dl> 
<dt> *</dt> 
<dd>If the first character of <i>optstring</i> is a &lt;colon&gt;, the shell variable specified by <i>name</i> shall be set to the &lt;colon&gt; character and the shell variable <i>OPTARG</i> shall be set to the option character found.</dd> 
<dt> *</dt> 
<dd>Otherwise, the shell variable specified by <i>name</i> shall be set to the &lt;question-mark&gt; character, the shell variable <i>OPTARG</i> shall be unset, and a diagnostic message shall be written to standard error. This condition shall be considered to be an error detected in the way arguments were presented to the invoking application, but shall not be an error in <i>getopts</i> processing; a diagnostic message shall be written as stated, but the exit status shall be zero.</dd>
</dl>
<p>When the end of options is encountered, the <i>getopts</i> utility shall exit with a return value greater than zero; the shell variable <i>OPTIND</i> shall be set to the index of the first operand, or the value <b>&quot;$#&quot;</b>+1 if there are no operands; the <i>name</i> variable shall be set to the &lt;question-mark&gt; character. Any of the following shall identify the end of options: the first <b>&quot;--&quot;</b> argument that is not an option-argument, finding an argument that is not an option-argument and does not begin with a <b>'-'</b>, or encountering an error.</p>
<p>The shell variables <i>OPTIND</i> and <i>OPTARG</i> shall be local to the caller of <i>getopts</i> and shall not be exported by default.</p>
<p>The shell variable specified by the <i>name</i> operand, <i>OPTIND</i>, and <i>OPTARG</i> shall affect the current shell execution environment; see <i>Section 2.12</i>, <i>Shell Execution Environment</i>.</p>
<p>If the application sets <i>OPTIND</i> to the value 1, a new set of parameters can be used: either the current positional parameters or new <i>arg</i> values. Any other attempt to invoke <i>getopts</i> multiple times in a single shell execution environment with parameters (positional parameters or <i>arg</i> operands) that are not the same in all invocations, or with an <i>OPTIND</i> value modified to be a value other than 1, produces unspecified results.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>optstring</i></dt> 
<dd>A string containing the option characters recognized by the utility invoking <i>getopts</i>. If a character is followed by a &lt;colon&gt;, the option shall be expected to have an argument, which should be supplied as a separate argument. Applications should specify an option character and its option-argument as separate arguments, but <i>getopts</i> shall interpret the characters following an option character requiring arguments as an argument whether or not this is done. An explicit null option-argument need not be recognized if it is not supplied as a separate argument when <i>getopts</i> is invoked. (See also the <i>getopt</i>() function defined in the System Interfaces volume of POSIX.1‐2017.) The characters &lt;question-mark&gt; and &lt;colon&gt; shall not be used as option characters by an application. The use of other option characters that are not alphanumeric produces unspecified results. If the option-argument is not supplied as a separate argument from the option character, the value in <i>OPTARG</i> shall be stripped of the option character and the <b>'-'</b>. The first character in <i>optstring</i> determines how <i>getopts</i> behaves if an option character is not known or an option-argument is missing.</dd> 
<dt><i>name</i></dt> 
<dd>The name of a shell variable that shall be set by the <i>getopts</i> utility to the option character that was found.</dd>
</dl>
<p>The <i>getopts</i> utility by default shall parse positional parameters passed to the invoking shell procedure. If <i>arg</i>s are given, they shall be parsed instead of the positional parameters.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>getopts</i>:</p>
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
<dt><i>OPTIND</i></dt> 
<dd>This variable shall be used by the <i>getopts</i> utility as the index of the next argument to be processed.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>Whenever an error is detected and the first character in the <i>optstring</i> operand is not a &lt;colon&gt; (<b>':'</b>), a diagnostic message shall be written to standard error with the following information in an unspecified format:</p>
<dl> 
<dt> *</dt> 
<dd>The invoking program name shall be identified in the message. The invoking program name shall be the value of the shell special parameter 0 (see <i>Section 2.5.2</i>, <i>Special Parameters</i>) at the time the <i>getopts</i> utility is invoked. A name equivalent to:</dd>
</dl>  <pre>basename &quot;$0&quot;</pre> <p>may be used.</p> <dl> 
<dt> *</dt> 
<dd>If an option is found that was not specified in <i>optstring</i>, this error is identified and the invalid option character shall be identified in the message.</dd> 
<dt> *</dt> 
<dd>If an option requiring an option-argument is found, but an option-argument is not found, this error shall be identified and the invalid option character shall be identified in the message.</dd>
</dl> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>An option, specified or unspecified by <i>optstring</i>, was found.</dd> 
<dt>&gt;0</dt> 
<dd>The end of options was encountered or an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Since <i>getopts</i> affects the current shell execution environment, it is generally provided as a shell regular built-in. If it is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(getopts abc value &quot;$@&quot;)
nohup getopts ...
find . -exec getopts ... \;</pre> <p>it does not affect the shell variables in the caller's environment.</p>
<p>Note that shell functions share <i>OPTIND</i> with the calling shell even though the positional parameters are changed. If the calling shell and any of its functions uses <i>getopts</i> to parse arguments, the results are unspecified.</p> <h2>EXAMPLES</h2>
<p>The following example script parses and displays its arguments:</p>
 <pre>aflag=
bflag=
while getopts ab: name
do
    case $name in
    a)    aflag=1;;
    b)    bflag=1
          bval=&quot;$OPTARG&quot;;;
    ?)   printf &quot;Usage: %s: [-a] [-b value] args\n&quot; $0
          exit 2;;
    esac
done
if [ ! -z &quot;$aflag&quot; ]; then
    printf &quot;Option -a specified\n&quot;
fi
if [ ! -z &quot;$bflag&quot; ]; then
    printf 'Option -b &quot;%s&quot; specified\n' &quot;$bval&quot;
fi
shift $(($OPTIND - 1))
printf &quot;Remaining arguments are: %s\n$*&quot;</pre> <h2>RATIONALE</h2>
<p>The <i>getopts</i> utility was chosen in preference to the System V <i>getopt</i> utility because <i>getopts</i> handles option-arguments containing &lt;blank&gt; characters.</p>
<p>The <i>OPTARG</i> variable is not mentioned in the ENVIRONMENT VARIABLES section because it does not affect the execution of <i>getopts</i>; it is one of the few ``output-only'' variables used by the standard utilities.</p>
<p>The &lt;colon&gt; is not allowed as an option character because that is not historical behavior, and it violates the Utility Syntax Guidelines. The &lt;colon&gt; is now specified to behave as in the KornShell version of the <i>getopts</i> utility; when used as the first character in the <i>optstring</i> operand, it disables diagnostics concerning missing option-arguments and unexpected option characters. This replaces the use of the <i>OPTERR</i> variable that was specified in an early proposal.</p>
<p>The formats of the diagnostic messages produced by the <i>getopts</i> utility and the <i>getopt</i>() function are not fully specified because implementations with superior (``friendlier'') formats objected to the formats used by some historical implementations. The standard developers considered it important that the information in the messages used be uniform between <i>getopts</i> and <i>getopt</i>(). Exact duplication of the messages might not be possible, particularly if a utility is built on another system that has a different <i>getopt</i>() function, but the messages must have specific information included so that the program name, invalid option character, and type of error can be distinguished by a user.</p>
<p>Only a rare application program intercepts a <i>getopts</i> standard error message and wants to parse it. Therefore, implementations are free to choose the most usable messages they can devise. The following formats are used by many historical implementations:</p>
 <pre>&quot;%s: illegal option -- %c\n&quot;, &lt;<i>program name</i>&gt;, &lt;<i>option character</i>&gt;</pre>
<pre>&quot;%s: option requires an argument -- %c\n&quot;, &lt;<i>program name</i>&gt;, \
    &lt;<i>option character</i>&gt;</pre> <p>Historical shells with built-in versions of <i>getopt</i>() or <i>getopts</i> have used different formats, frequently not even indicating the option character found in error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.5.2</i>, <i>Special Parameters</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>getopt</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
