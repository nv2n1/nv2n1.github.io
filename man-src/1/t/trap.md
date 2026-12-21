---

title: "trap(1)"
name: "trap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trap/"
description: "trap – trap signals"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>trap – trap signals</p> <h2>SYNOPSIS</h2>
<pre><code>trap n [condition...]
trap [action condition...]</code></pre><h2>DESCRIPTION</h2>
<p>If the first operand is an unsigned decimal integer, the shell shall treat all operands as conditions, and shall reset each condition to the default value. Otherwise, if there are operands, the first is treated as an action and the remaining as conditions.</p>
<p>If <i>action</i> is <b>'-'</b>, the shell shall reset each <i>condition</i> to the default value. If <i>action</i> is null (<b>&quot;&quot;</b>), the shell shall ignore each specified <i>condition</i> if it arises. Otherwise, the argument <i>action</i> shall be read and executed by the shell when one of the corresponding conditions arises. The action of <i>trap</i> shall override a previous action (either default action or one explicitly set). The value of <b>&quot;$?&quot;</b> after the <i>trap</i> action completes shall be the value it had before <i>trap</i> was invoked.</p>
<p>The condition can be EXIT, 0 (equivalent to EXIT), or a signal specified using a symbolic name, without the SIG prefix, as listed in the tables of signal names in the <i>&lt;signal.h&gt;</i> header defined in the Base Definitions volume of POSIX.1‐2017, <i>Chapter 13</i>, <i>Headers</i>; for example, HUP, INT, QUIT, TERM. Implementations may permit names with the SIG prefix or ignore case in signal names as an extension. Setting a trap for SIGKILL or SIGSTOP produces undefined results.</p>
<p>The environment in which the shell executes a <i>trap</i> on EXIT shall be identical to the environment immediately after the last command executed before the <i>trap</i> on EXIT was taken.</p>
<p>Each time <i>trap</i> is invoked, the <i>action</i> argument shall be processed in a manner equivalent to:</p>
 <pre>eval <i>action</i></pre> <p>Signals that were ignored on entry to a non-interactive shell cannot be trapped or reset, although no error need be reported when attempting to do so. An interactive shell may reset or catch signals ignored on entry. Traps shall remain in place for a given shell until explicitly changed with another <i>trap</i> command.</p>
<p>When a subshell is entered, traps that are not being ignored shall be set to the default actions, except in the case of a command substitution containing only a single <i>trap</i> command, when the traps need not be altered. Implementations may check for this case using only lexical analysis; for example, if <i>`trap`</i> and <i>$( trap -- )</i> do not alter the traps in the subshell, cases such as assigning <i>var=trap</i> and then using <i>$($var)</i> may still alter them. This does not imply that the <i>trap</i> command cannot be used within the subshell to set new traps.</p>
<p>The <i>trap</i> command with no operands shall write to standard output a list of commands associated with each condition. If the command is executed in a subshell, the implementation does not perform the optional check described above for a command substitution containing only a single <i>trap</i> command, and no <i>trap</i> commands with operands have been executed since entry to the subshell, the list shall contain the commands that were associated with each condition immediately before the subshell environment was entered. Otherwise, the list shall contain the commands currently associated with each condition. The format shall be:</p>
 <pre>&quot;trap -- %s %s ...\n&quot;, &lt;<i>action</i>&gt;, &lt;<i>condition</i>&gt; ...</pre> <p>The shell shall format the output, including the proper use of quoting, so that it is suitable for reinput to the shell as commands that achieve the same trapping results. For example:</p>
 <pre>save_traps=$(trap)
...
eval &quot;$save_traps&quot;</pre> <p>XSI-conformant systems also allow numeric signal numbers for the conditions corresponding to the following signal names:</p>
<dl> 
<dt>1</dt> 
<dd>SIGHUP</dd> 
<dt>2</dt> 
<dd>SIGINT</dd> 
<dt>3</dt> 
<dd>SIGQUIT</dd> 
<dt>6</dt> 
<dd>SIGABRT</dd> 
<dt>9</dt> 
<dd>SIGKILL</dd> 
<dt>14</dt> 
<dd>SIGALRM</dd> 
<dt>15</dt> 
<dd>SIGTERM</dd>
</dl>
<p>The <i>trap</i> special built-in shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>OPERANDS</h2>
<p>See the DESCRIPTION.</p> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>None.</p> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>See the DESCRIPTION.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>If the trap name or number is invalid, a non-zero exit status shall be returned; otherwise, zero shall be returned. For both interactive and non-interactive shells, invalid signal names or numbers shall not be considered a syntax error and do not cause the shell to abort.</p> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>Write out a list of all traps and actions:</p>
 <pre>trap</pre> <p>Set a trap so the <i>logout</i> utility in the directory referred to by the <i>HOME</i> environment variable executes when the shell terminates:</p>
 <pre>trap '&quot;$HOME&quot;/logout' EXIT</pre> <p>or:</p>
 <pre>trap '&quot;$HOME&quot;/logout' 0</pre> <p>Unset traps on INT, QUIT, TERM, and EXIT:</p>
 <pre>trap - INT QUIT TERM EXIT</pre> <h2>RATIONALE</h2>
<p>Implementations may permit lowercase signal names as an extension. Implementations may also accept the names with the SIG prefix; no known historical shell does so. The <i>trap</i> and <i>kill</i> utilities in this volume of POSIX.1‐2017 are now consistent in their omission of the SIG prefix for signal names. Some <i>kill</i> implementations do not allow the prefix, and <i>kill</i> <b>-l</b> lists the signals without prefixes.</p>
<p>Trapping SIGKILL or SIGSTOP is syntactically accepted by some historical implementations, but it has no effect. Portable POSIX applications cannot attempt to trap these signals.</p>
<p>The output format is not historical practice. Since the output of historical <i>trap</i> commands is not portable (because numeric signal values are not portable) and had to change to become so, an opportunity was taken to format the output in a way that a shell script could use to save and then later reuse a trap if it wanted.</p>
<p>The KornShell uses an <b>ERR</b> trap that is triggered whenever <i>set</i> <b>-e</b> would cause an exit. This is allowable as an extension, but was not mandated, as other shells have not used it.</p>
<p>The text about the environment for the EXIT trap invalidates the behavior of some historical versions of interactive shells which, for example, close the standard input before executing a trap on 0. For example, in some historical interactive shell sessions the following trap on 0 would always print <b>&quot;--&quot;</b>:</p>
 <pre>trap 'read foo; echo &quot;-$foo-&quot;' 0</pre> <p>The command:</p>
 <pre>trap 'eval &quot; $cmd&quot;' 0</pre> <p>causes the contents of the shell variable <i>cmd</i> to be executed as a command when the shell exits. Using:</p>
 <pre>trap '$cmd' 0</pre> <p>does not work correctly if <i>cmd</i> contains any special characters such as quoting or redirections. Using:</p>
 <pre>trap &quot; $cmd&quot; 0</pre> <p>also works (the leading &lt;space&gt; character protects against unlikely cases where <i>cmd</i> is a decimal integer or begins with <b>'-'</b>), but it expands the <i>cmd</i> variable when the <i>trap</i> command is executed, not when the exit action is executed.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>Special Built-In Utilities</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, <i><b>&lt;signal.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
