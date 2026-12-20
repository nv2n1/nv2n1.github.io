---
title: "command(1)"
name: "command"
section: "1"
letter: "c"
url: "/docs/linux/man/1-command/"
description: "command – execute a simple command"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>command — execute a simple command</p> <h2>SYNOPSIS</h2>
<pre><code>command [-p] command_name [argument...]
command [-p][-v|-V] command_name</code></pre><h2>DESCRIPTION</h2>
<p>The <i>command</i> utility shall cause the shell to treat the arguments as a simple command, suppressing the shell function lookup that is described in <i>Section 2.9.1.1</i>, <i>Command Search and Execution</i>, item 1b.</p>
<p>If the <i>command_name</i> is the same as the name of one of the special built-in utilities, the special properties in the enumerated list at the beginning of <i>Section 2.14</i>, <i>Special Built-In Utilities</i> shall not occur. In every other respect, if <i>command_name</i> is not the name of a function, the effect of <i>command</i> (with no options) shall be the same as omitting <i>command</i>.</p>
<p>When the <b>-v</b> or <b>-V</b> option is used, the <i>command</i> utility shall provide information concerning how a command name is interpreted by the shell.</p> <h2>OPTIONS</h2>
<p>The <i>command</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>Perform the command search using a default value for <i>PATH</i> that is guaranteed to find all of the standard utilities.</dd> 
<dt><b>-v</b></dt> 
<dd>Write a string to standard output that indicates the pathname or command that will be used by the shell, in the current shell execution environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>), to invoke <i>command_name</i>, but do not invoke <i>command_name</i>.</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Utilities, regular built-in utilities, <i>command_name</i>s including a &lt;slash&gt; character, and any implementation-defined functions that are found using the <i>PATH</i> variable (as described in <i>Section 2.9.1.1</i>, <i>Command Search and Execution</i>), shall be written as absolute pathnames.</dd> 
<dt> *</dt> 
<dd>Shell functions, special built-in utilities, regular built-in utilities not associated with a <i>PATH</i> search, and shell reserved words shall be written as just their names.</dd> 
<dt> *</dt> 
<dd>An alias shall be written as a command line that represents its alias definition.</dd> 
<dt> *</dt> 
<dd>Otherwise, no output shall be written and the exit status shall reflect that the name was not found.</dd>
</dl> <dl> 
<dt><b>-V</b></dt> 
<dd>Write a string to standard output that indicates how the name given in the <i>command_name</i> operand will be interpreted by the shell, in the current shell execution environment (see <i>Section 2.12</i>, <i>Shell Execution Environment</i>), but do not invoke <i>command_name</i>. Although the format of this string is unspecified, it shall indicate in which of the following categories <i>command_name</i> falls and shall include the information stated:</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Utilities, regular built-in utilities, and any implementation-defined functions that are found using the <i>PATH</i> variable (as described in <i>Section 2.9.1.1</i>, <i>Command Search and Execution</i>), shall be identified as such and include the absolute pathname in the string.</dd> 
<dt> *</dt> 
<dd>Other shell functions shall be identified as functions.</dd> 
<dt> *</dt> 
<dd>Aliases shall be identified as aliases and their definitions included in the string.</dd> 
<dt> *</dt> 
<dd>Special built-in utilities shall be identified as special built-in utilities.</dd> 
<dt> *</dt> 
<dd>Regular built-in utilities not associated with a <i>PATH</i> search shall be identified as regular built-in utilities. (The term ``regular'' need not be used.)</dd> 
<dt> *</dt> 
<dd>Shell reserved words shall be identified as reserved words.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>argument</i></dt> 
<dd>One of the strings treated as an argument to <i>command_name</i>.</dd> 
<dt><i>command_name</i></dt> 
<dd> <br/> The name of a utility or a special built-in utility.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>command</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd> <br/> Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error and informative messages written to standard output.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd> 
<dt><i>PATH</i></dt> 
<dd>Determine the search path used during the command search described in <i>Section 2.9.1.1</i>, <i>Command Search and Execution</i>, except as described under the <b>-p</b> option.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>When the <b>-v</b> option is specified, standard output shall be formatted as:</p>
 <pre>&quot;%s\n&quot;, &lt;<i>pathname or command</i>&gt;</pre> <p>When the <b>-V</b> option is specified, standard output shall be formatted as:</p>
 <pre>&quot;%s\n&quot;, &lt;<i>unspecified</i>&gt;</pre> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>When the <b>-v</b> or <b>-V</b> options are specified, the following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>The <i>command_name</i> could not be found or an error occurred.</dd>
</dl>
<p>Otherwise, the following exit values shall be returned:</p>
<dl> 
<dt>126</dt> 
<dd>The utility specified by <i>command_name</i> was found but could not be invoked.</dd> 
<dt>127</dt> 
<dd>An error occurred in the <i>command</i> utility or the utility specified by <i>command_name</i> could not be found.</dd>
</dl>
<p>Otherwise, the exit status of <i>command</i> shall be that of the simple command specified by the arguments to <i>command</i>.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The order for command search allows functions to override regular built-ins and path searches. This utility is necessary to allow functions that have the same name as a utility to call the utility (instead of a recursive call to the function).</p>
<p>The system default path is available using <i>getconf</i>; however, since <i>getconf</i> may need to have the <i>PATH</i> set up before it can be called itself, the following can be used:</p>
 <pre>command -p getconf PATH</pre> <p>There are some advantages to suppressing the special characteristics of special built-ins on occasion. For example:</p>
 <pre>command exec &gt; <i>unwritable-file</i></pre> <p>does not cause a non-interactive script to abort, so that the output status can be checked by the script.</p>
<p>The <i>command</i>, <i>env</i>, <i>nohup</i>, <i>time</i>, and <i>xargs</i> utilities have been specified to use exit code 127 if an error occurs so that applications can distinguish ``failure to find a utility'' from ``invoked utility exited with an error indication''. The value 127 was chosen because it is not commonly used for other meanings; most utilities use small values for ``normal error conditions'' and the values above 128 can be confused with termination due to receipt of a signal. The value 126 was chosen in a similar manner to indicate that the utility could be found, but not invoked. Some scripts produce meaningful error messages differentiating the 126 and 127 cases. The distinction between exit codes 126 and 127 is based on KornShell practice that uses 127 when all attempts to <i>exec</i> the utility fail with <b>[ENOENT]</b>, and uses 126 when any attempt to <i>exec</i> the utility fails for any other reason.</p>
<p>Since the <b>-v</b> and <b>-V</b> options of <i>command</i> produce output in relation to the current shell execution environment, <i>command</i> is generally provided as a shell regular built-in. If it is called in a subshell or separate utility execution environment, such as one of the following:</p>
 <pre>(PATH=foo command -v)
 nohup command -v</pre> <p>it does not necessarily produce correct results. For example, when called with <i>nohup</i> or an <i>exec</i> function, in a separate utility execution environment, most implementations are not able to identify aliases, functions, or special built-ins.</p>
<p>Two types of regular built-ins could be encountered on a system and these are described separately by <i>command</i>. The description of command search in <i>Section 2.9.1.1</i>, <i>Command Search and Execution</i> allows for a standard utility to be implemented as a regular built-in as long as it is found in the appropriate place in a <i>PATH</i> search. So, for example, <i>command</i> <b>-v</b> <i>true</i> might yield <b>/bin/true</b> or some similar pathname. Other implementation-defined utilities that are not defined by this volume of POSIX.1‐2017 might exist only as built-ins and have no pathname associated with them. These produce output identified as (regular) built-ins. Applications encountering these are not able to count on <i>exec</i>ing them, using them with <i>nohup</i>, overriding them with a different <i>PATH</i>, and so on.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Make a version of <i>cd</i> that always prints out the new working directory exactly once:</dd>
</dl>  <pre>cd() {
    command cd &quot;$@&quot; &gt;/dev/null
    pwd
}</pre> <dl> 
<dt> 2.</dt> 
<dd>Start off a ``secure shell script'' in which the script avoids being spoofed by its parent:</dd>
</dl>  <pre>IFS='
'
#    The preceding value should be &lt;space&gt;&lt;tab&gt;&lt;newline&gt;.
#    Set IFS to its default value.</pre>
<pre>\unalias -a
#    Unset all possible aliases.
#    Note that unalias is escaped to prevent an alias
#    being used for unalias.</pre>
<pre>unset -f command
#    Ensure command is not a user function.</pre>
<pre>PATH=&quot;$(command -p getconf PATH):$PATH&quot;
#    Put on a reliable PATH prefix.</pre>
<pre>#    ...</pre> <p>At this point, given correct permissions on the directories called by <i>PATH</i>, the script has the ability to ensure that any utility it calls is the intended one. It is being very cautious because it assumes that implementation extensions may be present that would allow user functions to exist when it is invoked; this capability is not specified by this volume of POSIX.1‐2017, but it is not prohibited as an extension. For example, the <i>ENV</i> variable precedes the invocation of the script with a user start-up script. Such a script could define functions to spoof the application.</p> <h2>RATIONALE</h2>
<p>Since <i>command</i> is a regular built-in utility it is always found prior to the <i>PATH</i> search.</p>
<p>There is nothing in the description of <i>command</i> that implies the command line is parsed any differently from that of any other simple command. For example:</p>
 <pre>command a | b ; c</pre> <p>is not parsed in any special way that causes <b>'|'</b> or <b>';'</b> to be treated other than a pipe operator or &lt;semicolon&gt; or that prevents function lookup on <b>b</b> or <b>c</b>.</p>
<p>The <i>command</i> utility is somewhat similar to the Eighth Edition shell <i>builtin</i> command, but since <i>command</i> also goes to the file system to search for utilities, the name <i>builtin</i> would not be intuitive.</p>
<p>The <i>command</i> utility is most likely to be provided as a regular built-in. It is not listed as a special built-in for the following reasons:</p>
<dl> 
<dt> *</dt> 
<dd>The removal of exportable functions made the special precedence of a special built-in unnecessary.</dd> 
<dt> *</dt> 
<dd>A special built-in has special properties (see <i>Section 2.14</i>, <i>Special Built-In Utilities</i>) that were inappropriate for invoking other utilities. For example, two commands such as:</dd>
</dl>  <pre>date &gt; <i>unwritable-file</i></pre>
<pre>command date &gt; <i>unwritable-file</i></pre> <p>would have entirely different results; in a non-interactive script, the former would continue to execute the next command, the latter would abort. Introducing this semantic difference along with suppressing functions was seen to be non-intuitive.</p> <p>The <b>-p</b> option is present because it is useful to be able to ensure a safe path search that finds all the standard utilities. This search might not be identical to the one that occurs through one of the <i>exec</i> functions (as defined in the System Interfaces volume of POSIX.1‐2017) when <i>PATH</i> is unset. At the very least, this feature is required to allow the script to access the correct version of <i>getconf</i> so that the value of the default path can be accurately retrieved.</p>
<p>The <i>command</i> <b>-v</b> and <b>-V</b> options were added to satisfy requirements from users that are currently accomplished by three different historical utilities: <i>type</i> in the System V shell, <i>whence</i> in the KornShell, and <i>which</i> in the C shell. Since there is no historical agreement on how and what to accomplish here, the POSIX <i>command</i> utility was enhanced and the historical utilities were left unmodified. The C shell <i>which</i> merely conducts a path search. The KornShell <i>whence</i> is more elaborate—in addition to the categories required by POSIX, it also reports on tracked aliases, exported aliases, and undefined functions.</p>
<p>The output format of <b>-V</b> was left mostly unspecified because human users are its only audience. Applications should not be written to care about this information; they can use the output of <b>-v</b> to differentiate between various types of commands, but the additional information that may be emitted by the more verbose <b>-V</b> is not needed and should not be arbitrarily constrained in its verbosity or localization for application parsing reasons.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.9.1.1</i>, <i>Command Search and Execution</i>, <i>Section 2.12</i>, <i>Shell Execution Environment</i>, <i>Section 2.14</i>, <i>Special Built-In Utilities</i>, <i><i>sh</i></i>, <i><i>type</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>exec</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
