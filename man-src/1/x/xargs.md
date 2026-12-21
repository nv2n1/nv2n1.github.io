---

title: "xargs(1)"
name: "xargs"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xargs/"
description: "xargs – build and execute command lines from standard input"
---

<p>xargs – build and execute command lines from standard input</p> <h2>SYNOPSIS</h2>
<pre><code>xargs [option ...] [command]
    [initial-argument ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>xargs</b>. <b>xargs</b> reads items from the standard input, delimited by blanks (which can be protected with double or single quotes or a backslash) or newlines, and executes the <i>command</i> (default is <i>echo</i>) one or more times with any <i>initial-arguments</i> followed by items read from standard input. Blank lines on the standard input are ignored.</p>
<p>The command line for <i>command</i> is built up until it reaches a system-defined limit (unless the <b>-n</b> and <b>-L</b> options are used). The specified <i>command</i> will be invoked as many times as necessary to use up the list of input items. In general, there will be many fewer invocations of <i>command</i> than there were items in the input. This will normally have significant performance benefits. Some commands can usefully be executed in parallel too; see the <b>-P</b> option.</p>
<p>Because Unix filenames can contain blanks and newlines, this default behaviour is often problematic; filenames containing blanks and/or newlines are incorrectly processed by <b>xargs</b>. In these situations it is better to use the <b>-0</b> option, which prevents such problems. When using this option you will need to ensure that the program which produces the input for <b>xargs</b> also uses a null character as a separator. If that program is GNU <b>find</b> for example, the <b>-print0</b> option does this for you.</p>
<p>If any invocation of the command exits with a status of 255, <b>xargs</b> will stop immediately without reading any further input. An error message is issued on standard error when this happens.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b></dt> 
<dd></dd> 
<dt><b>--null</b></dt> 
<dd>Input items are terminated by a null character instead of by whitespace, and the quotes and backslash are not special (every character is taken literally). Disables the end-of-file string, which is treated like any other argument. Useful when input items might contain white space, quote marks, or backslashes. The GNU <b>find</b> (and from POSIX Issue 8, IEEE Std 1003.1, 2024) <b>-print0</b> option produces input suitable for this mode.</dd> 
<dt><b>-a </b><i>file</i></dt> 
<dd></dd> 
<dt><b>--arg-file=</b><i>file</i></dt> 
<dd>Read items from <i>file</i> instead of standard input. If you use this option, standard input remains unchanged when commands are run. Otherwise, standard input is redirected from <i>/dev/null</i>.</dd> 
<dt><b>--delimiter=</b><i>delim</i></dt> 
<dd></dd> 
<dt><b>-d </b><i>delim</i></dt> 
<dd>Input items are terminated by the specified character. The specified delimiter may be a single character, a C-style character escape such as <b>\n</b>, or an octal or hexadecimal escape code. Octal and hexadecimal escape codes are understood as for the <b>printf</b> command. Multibyte characters are not supported. When processing the input, quotes and backslash are not special; every character in the input is taken literally. The <b>-d</b> option disables any end-of-file string, which is treated like any other argument. You can use this option when the input consists of simply newline-separated items, although it is almost always better to design your program to use <b>--null</b> where this is possible.</dd> 
<dt><b>-E </b><i>eof-str</i></dt> 
<dd>Set the end-of-file string to <i>eof-str</i>. If the end-of-file string occurs as a line of input, the rest of the input is ignored. If neither <b>-E</b> nor <b>-e</b> is used, no end-of-file string is used. Other implementations of <b>xargs</b> may have a default logical end-of-file string, so if you want to portably ensure that no logical end-of-file string is in use, use <b>-E &quot;&quot;</b> to disable the logical end-of-file string. See also STANDARDS CONFORMANCE.</dd> 
<dt><b>-e</b>[<i>eof-str</i>]</dt> 
<dd></dd> 
<dt><b>--eof</b>[<b>=<i>eof-str</i></b><i>]</i></dt> 
<dd>This option is a synonym for the <b>-E</b> option. Use <b>-E</b> instead, because it is still POSIX-compliant whereas the <b>-e</b> option was removed from the POSIX standard (IEEE Std 1003.1, 2004 Edition).</dd> 
<dt><b>-I </b><i>replace-str</i></dt> 
<dd>Replace occurrences of <i>replace-str</i> in the initial-arguments with names read from standard input. Also, unquoted blanks do not terminate input items; instead the separator is the newline character. Implies <b>-x</b> and “<b>-L 1</b>”.</dd> 
<dt><b>-i</b>[<i>replace-str</i>]</dt> 
<dd></dd> 
<dt><b>--replace</b>[<b>=<i>replace-str</i></b><i>]</i></dt> 
<dd>This option is a synonym for <b>-I</b><i>replace-str</i> if <i>replace-str</i> is specified. If the <i>replace-str</i> argument is missing, the effect is the same as “<b>-I{}</b>”. The <b>-i</b> option was removed from the POSIX standard (IEEE Std 1003.1, 2004 Edition). Use <b>-I</b> instead.</dd> 
<dt><b>-L </b><i>max-lines</i></dt> 
<dd>Use at most <i>max-lines</i> nonblank input lines per command line. Trailing blanks cause an input line to be logically continued on the next input line. Implies <b>-x</b>.</dd> 
<dt><b>-l</b>[<i>max-lines</i>]</dt> 
<dd></dd> 
<dt><b>--max-lines</b>[<b>=<i>max-lines</i></b><i>]</i></dt> 
<dd>Synonym for the <b>-L</b> option. Unlike <b>-L</b>, the <i>max-lines</i> argument is optional. If <i>max-lines</i> is not specified, it defaults to one. The <b>-l</b> option is deprecated since the POSIX standard specifies <b>-L</b> instead.</dd> 
<dt><b>-n </b><i>max-args</i></dt> 
<dd></dd> 
<dt><b>--max-args=</b><i>max-args</i></dt> 
<dd>Use at most <i>max-args</i> arguments per command line. Fewer than <i>max-args</i> arguments will be used if the size (see the <b>-s</b> option) is exceeded, unless the <b>-x</b> option is given, in which case <b>xargs</b> will exit.</dd> 
<dt><b>-P </b><i>max-procs</i></dt> 
<dd></dd> 
<dt><b>--max-procs=</b><i>max-procs</i></dt> 
<dd>Run up to <i>max-procs</i> processes at a time; the default is 1. If <i>max-procs</i> is 0, <b>xargs</b> will run as many processes as possible at a time. Use the <b>-n</b> option or the <b>-L</b> option with <b>-P</b>; otherwise chances are that only one exec will be done. While <b>xargs</b> is running, you can send its process a SIGUSR1 signal to increase the number of commands to run simultaneously, or a SIGUSR2 to decrease the number. You cannot increase it above an implementation-defined limit (which is shown with --show-limits). You cannot decrease it below 1. <b>xargs</b> never terminates its commands; when asked to decrease, it merely waits for more than one existing command to terminate before starting another. <b>xargs</b> always waits for all child processes to exit before exiting itself (but see BUGS).</dd>
<dd>If you do not use the <b>-P</b> option, <b>xargs</b> will not handle the SIGUSR1 and SIGUSR2 signals, meaning that they will terminate the program (unless they were blocked in the parent process before <b>xargs</b> was started).</dd> 
 
<dd><b>Please note</b> that it is up to the called processes to properly manage parallel access to shared resources. For example, if more than one of them tries to print to standard output, the output will be produced in an indeterminate order (and very likely mixed up) unless the processes collaborate in some way to prevent this. Using some kind of locking scheme is one way to prevent such problems. In general, using a locking scheme will help ensure correct output but reduce performance. If you don't want to tolerate the performance difference, simply arrange for each process to produce a separate output file (or otherwise use separate resources).</dd></dl>
<dl> 
<dt><b>-o</b></dt> 
<dd></dd> 
<dt><b>--open-tty</b></dt> 
<dd>Reopen standard input as <i>/dev/tty</i> in the child process before executing the command. This is useful if you want <b>xargs</b> to run an interactive application.</dd> 
<dt><b>-p</b></dt> 
<dd></dd> 
<dt><b>--interactive</b></dt> 
<dd>Prompt the user about whether to run each command line and read a line from the terminal. Only run the command line if the response starts with `y' or `Y'. Implies <b>-t</b>.</dd> 
<dt><b>--process-slot-var=</b><i>name</i></dt> 
<dd>Set the environment variable <i>name</i> to a unique value in each running child process. Values are reused once child processes exit. This can be used in a rudimentary load distribution scheme, for example.</dd> 
<dt><b>-r</b></dt> 
<dd></dd> 
<dt><b>--no-run-if-empty</b></dt> 
<dd>If the standard input does not contain any nonblanks, do not run the command. Normally, the command is run once even if there is no input.</dd> 
<dt><b>-s </b><i>max-chars</i></dt> 
<dd></dd> 
<dt><b>--max-chars=</b><i>max-chars</i></dt> 
<dd>Use at most <i>max-chars</i> characters per command line, including the command and initial-arguments and the terminating nulls at the ends of the argument strings. The largest allowed value is system-dependent, and is calculated as the argument length limit for exec, less the size of your environment, less 2048 bytes of headroom. If this value is more than 128 KiB, 128 KiB is used as the default value; otherwise, the default value is the maximum. 1 KiB is 1024 bytes. <b>xargs</b> automatically adapts to tighter constraints.</dd> 
<dt><b>--show-limits</b></dt> 
<dd>Display the limits on the command-line length which are imposed by the operating system, <b>xargs</b>' choice of buffer size and the <b>-s</b> option. Pipe the input from <i>/dev/null</i> (and perhaps specify <b>--no-run-if-empty</b>) if you don't want <b>xargs</b> to do anything.</dd> 
<dt><b>-t</b></dt> 
<dd></dd> 
<dt><b>--verbose</b></dt> 
<dd>Print the command line on the standard error output before executing it.</dd> 
<dt><b>-x</b></dt> 
<dd></dd> 
<dt><b>--exit</b></dt> 
<dd>Exit if the size (see the <b>-s</b> option) is exceeded.</dd> 
<dt><b>--</b></dt> 
<dd>Delimit the option list. Later arguments, if any, are treated as operands even if they begin with “-”. For example, “<b>xargs -- --help</b>” runs the command <i>--help</i> (found in <i>PATH</i>) instead of printing the usage text, and “<b>xargs -- --mycommand</b>” runs the command <i>--mycommand</i> instead of rejecting this as unrecognized option.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a summary of the options to <b>xargs</b> and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>xargs</b> and exit.</dd>
</dl>
<p>The options <b>--max-lines</b> (<b>-L</b>, <b>-l</b>), <b>--replace</b> (<b>-I</b>, <b>-i</b>), and <b>--max-args</b> (<b>-n</b>) are mutually exclusive. If some of them are specified at the same time, then <b>xargs</b> will generally use the option specified last on the command line, i.e., it will reset the value of the offending option (given before) to its default value. Additionally, <b>xargs</b> will issue a warning diagnostic on standard error. The exception to this rule is that the special <i>max-args</i> value “1” (as in “<b>-n1</b>”) is ignored after the <b>--replace</b> option and its aliases <b>-I</b> and <b>-i</b>, because it would not actually conflict.</p> <h2>EXAMPLES</h2>
<pre><b>find /tmp -name core -type f -print | xargs /bin/rm -f</b></pre>
<p>Find files named <i>core</i> in or below the directory <i>/tmp</i> and delete them. Note that this will work incorrectly if there are any filenames containing newlines or spaces.</p>
<p><b>find /tmp -name core -type f -print0 | xargs -0 /bin/rm -f</b></p>
<p>Find files named <i>core</i> in or below the directory <i>/tmp</i> and delete them, processing filenames in such a way that file or directory names containing spaces or newlines are correctly handled.</p>
<p><b>find /tmp -depth -name core -type f -delete</b></p>
<p>Find files named <i>core</i> in or below the directory <i>/tmp</i> and delete them, but more efficiently than in the previous example (because we avoid the need to use <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b>exec</b>(2) to launch <b>rm</b> and we don't need the extra <b>xargs</b> process).</p>

<pre><b>cut -d: -f1 &lt; /etc/passwd | sort | xargs echo</b></pre><p>Generates a compact listing of all the users on the system.</p><h2>EXIT STATUS</h2>
<p><b>xargs</b> exits with the following status:</p> <dl> 
<dt>0</dt> 
<dd>if it succeeds (and any commands run by <b>xargs</b>, if there were any, exited normally with exit status 0).</dd> 
<dt>123</dt> 
<dd>if any invocation of the command exited with status other than 0 or 255 (though see below).</dd> 
<dt>124</dt> 
<dd>if the command exited with status 255</dd> 
<dt>125</dt> 
<dd>if the command is killed by a signal</dd> 
<dt>126</dt> 
<dd>if the command cannot be run</dd> 
<dt>127</dt> 
<dd>if the command is not found</dd> 
<dt>1</dt> 
<dd>if some other error occurred.</dd>
</dl> <p>It is possible that future versions of <b>xargs</b> may exit with a status in the range 1–125 when the command it launched fails in some specific way not listed above. Nevertheless, <b>xargs</b> will comply with POSIX. The STANDARDS CONFORMANCE section explains the POSIX rules about the exit status of <b>xargs</b>.</p>
<p>The commands run by <b>xargs</b> are run directly (with <b>execvp</b>(2)) rather than being invoked via the shell. The shell's (128 + signal) convention for reporting that a process had been killed by a signal is not used by <b>xargs</b>.</p> <h2>STANDARDS CONFORMANCE</h2>
<p>This section describes the relationship between GNU <b>xargs</b> and the standards with which it complies. Some portability considerations are mentioned.</p> <h3>OPTIONS</h3>
<p>Options specified in IEEE Std 1003.1, 2024 are <b>-E</b>, <b>-I</b>, <b>-L</b>, <b>-n</b>, <b>-p</b>, <b>-r</b>, <b>-s</b>, <b>-t</b>, <b>-x</b> and <b>-0</b>.</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Since findutils 4.2.9 (2004), GNU <b>xargs</b> has had no default logical end-of-file string. This may not be true of other implementations, so you should use <b>-E &quot;&quot;</b> to be certain.</dd> 
<dt><b>-e</b></dt> 
<dd>Removed from POSIX in IEEE Std 1003.1, 2004. GNU <b>xargs</b> still supports this, but you should use <b>-E</b> instead.</dd> 
<dt>-i</dt> 
<dd>Removed from POSIX in IEEE Std 1003.1, 2004. GNU <b>xargs</b> still supports this but you should use <b>-I</b> instead.</dd> 
<dt><b>-l</b></dt> 
<dd>Removed from POSIX in IEEE Std 1003.1, 2004. GNU <b>xargs</b> still supports this but you should use <b>-L</b> instead.</dd> 
<dt><b>-o</b></dt> 
<dd>An extension to the POSIX standard for better compatibility with BSD. Not in POSIX.</dd> 
<dt><b>-p</b></dt> 
<dd>A GNU extension since before 1994. Added to POSIX in IEEE Std 1003.1, 2004.</dd> 
<dt><b>-r</b></dt> 
<dd>A GNU extension since before 1994. Added to POSIX in IEEE Std 1003.1, 2024.</dd> 
<dt><b>-0</b></dt> 
<dd>A GNU extension since before 1994. Added to POSIX in IEEE Std 1003.1, 2024.</dd>
</dl> <h3>EXEC SYSTEM CALL LIMITS</h3>
<p>The POSIX standard allows implementations to have a limit on the size of arguments to the <b>exec</b> functions. This limit could be as low as 4096 bytes including the size of the environment. For scripts to be portable, they must not rely on a larger value. However, I know of no implementation whose actual limit is that small. The <b>--show-limits</b> option can be used to discover the actual limits in force on the current system.</p> <h3>POSIX EXIT STATUS REQUIREMENTS</h3>
<p>The POSIX standard specifies that certain kinds of problem must result in particular <b>xargs</b> return values. The table below summarizes how these requirements relate to the values listed in the EXIT STATUS section.</p>
<table style="border-style: solid;"> <tr> <td colspan="2" style="text-align: center; border-right-style: solid;"><b>POSIX requirement</b></td> <td colspan="2" style="text-align: center;"><b>GNU xargs behavior</b></td> </tr> <tr> <td><b>Situation</b></td> <td style="border-right-style: solid;"><b>Exit status</b></td> <td><b>Exit status</b></td> <td><b>Details</b></td> </tr> <tr> <td style="vertical-align: top;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right;"></td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">Utility not found</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">127</td> <td style="vertical-align: top; text-align: right;">127</td> <td style="vertical-align: top;">execvp (2) failed with errno value ENOENT</td> </tr> <tr> <td style="vertical-align: top;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right;"></td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">Utility could not be invoked</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">126</td> <td style="vertical-align: top; text-align: right;">126</td> <td style="vertical-align: top;">execvp (2) failed with any other error</td> </tr> <tr> <td style="vertical-align: top;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right;"></td> <td style="vertical-align: top;"></td> </tr> <tr> <td rowspan="5" style="vertical-align: top;">Any other non-success case</td> <td rowspan="5" style="vertical-align: top; text-align: right; border-right-style: solid;">1 - 125</td> <td style="vertical-align: top; text-align: right;">125</td> <td style="vertical-align: top;">Utility killed by a fatal signal</td> </tr> <tr> <td style="vertical-align: top; text-align: right;">124</td> <td style="vertical-align: top;">Utility exited with status 255</td> </tr> <tr> <td style="vertical-align: top; text-align: right;">123</td> <td style="vertical-align: top;">Utility exited with a status other than 0 or 255</td> </tr> <tr> <td style="vertical-align: top; text-align: right;">2 - 122</td> <td style="vertical-align: top;">May be used in the future</td> </tr> <tr> <td style="vertical-align: top; text-align: right;">1</td> <td style="vertical-align: top;">Any other kind of error (such as a usage error)</td> </tr> <tr> <td style="vertical-align: top;"></td> <td style="vertical-align: top; text-align: right; border-right-style: solid;"></td> <td style="vertical-align: top; text-align: right;"></td> <td style="vertical-align: top;"></td> </tr> <tr> <td style="vertical-align: top;">Successful completion</td> <td style="vertical-align: top; text-align: right; border-right-style: solid;">0</td> <td style="vertical-align: top; text-align: right;">0</td> </tr>
</table> <h3>CONFORMANCE BUGS</h3>
<table> <tr> <td><b>Introduced</b></td> <td><b>Fixed</b></td> <td><b>Description</b></td> </tr> <tr> <td>4.5.10 (2011)</td> <td>4.10.0 (2024)</td> <td>SIGUSR1 should be a fatal signal by default, but SIGUSR1 would not kill xargs even if the -P option was not in use.</td> </tr>
</table> <h2>HISTORY</h2>
<p>The <b>xargs</b> program was invented by Herb Gellis at Bell Labs. See the Texinfo manual for <i>findutils</i>, chapter “Finding Files”, for more information.</p> <h2>BUGS</h2> <h3>SECURITY</h3>
<p>It is not possible for <b>xargs</b> to be used securely, since there will always be a time gap between the production of the list of input files and their use in the commands that <b>xargs</b> issues. If other users have access to the system, they can manipulate the filesystem during this time window to force the action of the commands <b>xargs</b> runs to apply to files that you didn't intend. For a more detailed discussion of this and related problems, please refer to the “Security Considerations” chapter in the <i>findutils</i> Texinfo documentation. The <b>-execdir</b> option of <b>find</b> can often be used as a more secure alternative.</p> <h3>IMPLEMENTATION LIMITS</h3>
<p>When you use the <b>-I</b> option, each line read from the input is buffered internally. This means that there is an upper limit on the length of input line that <b>xargs</b> will accept when used with the <b>-I</b> option. To work around this limitation, you can use the <b>-s</b> option to increase the amount of buffer space that <b>xargs</b> uses, and you can also use an extra invocation of <b>xargs</b> to ensure that very long lines do not occur. For example:</p>
<p><b>somecommand | xargs -s 50000 echo | xargs -I &quot;{}&quot; -s 100000 rm &quot;{}&quot;</b></p>
<p>Here, the first invocation of <b>xargs</b> has no input line length limit because it doesn't use the <b>-i</b> option. The second invocation of <b>xargs</b> does have such a limit, but we have ensured that it never encounters a line which is longer than it can handle. This is not an ideal solution. Instead, the <b>-i</b> option should not impose a line length limit, which is why this discussion appears in the BUGS section. The problem doesn't occur with the output of <b><a href="/docs/linux/man/1-find/">find</a></b>(1) because it emits just one filename per line.</p> <h2>REPORTING BUGS</h2>
<p>GNU <i>findutils</i> online help: &lt;https://www.gnu.org/software/findutils/#get-help&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p>
<p>Report any other issue via the form at the GNU Savannah bug tracker:</p>
<p>&lt;https://savannah.gnu.org/bugs/?group=findutils&gt;</p><p>General topics about the GNU <i>findutils</i> package are discussed at the <i>bug-findutils</i> mailing list:</p><p>&lt;https://lists.gnu.org/mailman/listinfo/bug-findutils&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1990–2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-locate/">locate</a></b>(1), <b>updatedb</b>(1), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-execvp/">execvp</a></b>(3), <b>locatedb</b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
<p>Full documentation &lt;https://www.gnu.org/software/findutils/xargs&gt; <br/> or available locally via: <b>info xargs</b></p>
