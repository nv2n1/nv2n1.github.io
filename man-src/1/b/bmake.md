---

title: "bmake(1)"
name: "bmake"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bmake/"
description: "bmake – maintain program dependencies"
---

<p><code>bmake</code> – maintain program dependencies</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bmake</code></td> <td>[<code>-BeikNnqrstWwX</code>] [<code>-C</code> <var>directory</var>] [<code>-D</code> <var>variable</var>] [<code>-d</code> <var>flags</var>] [<code>-f</code> <var>makefile</var>] [<code>-I</code> <var>directory</var>] [<code>-J</code> <var>private</var>] [<code>-j</code> <var>max_jobs</var>] [<code>-m</code> <var>directory</var>] [<code>-T</code> <var>file</var>] [<code>-V</code> <var>variable</var>] [<code>-v</code> <var>variable</var>] [<var>variable=value</var>] [<var>target ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bmake</code> is a program designed to simplify the maintenance of other programs. Its input is a list of specifications as to the files upon which programs and other files depend. If no <code>-f</code> <var>makefile</var> makefile option is given, <code>bmake</code> will try to open ‘<code>makefile</code>’ then ‘<code>Makefile</code>’ in order to find the specifications. If the file ‘<code>.depend</code>’ exists, it is read (see mkdep(1)).</p>
<p>This manual page is intended as a reference document only. For a more thorough description of <code>bmake</code> and makefiles, please refer to PMake - A Tutorial.</p>
<p><code>bmake</code> will prepend the contents of the <var>MAKEFLAGS</var> environment variable to the command line arguments before parsing them.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code></dt> 
<dd>Try to be backwards compatible by executing a single shell per command and by executing the commands to make the sources of a dependency line in sequence.</dd> 
<dt><code>-C</code> <var>directory</var></dt> 
<dd>Change to <var>directory</var> before reading the makefiles or doing anything else. If multiple <code>-C</code> options are specified, each is interpreted relative to the previous one: <code>-C</code> / <code>-C</code> etc is equivalent to <code>-C</code> /etc.</dd> 
<dt><code>-D</code> <var>variable</var></dt> 
<dd>Define <var>variable</var> to be 1, in the global context.</dd> 
<dt><code>-d</code> <var>[-]flags</var></dt> 
<dd>Turn on debugging, and specify which portions of <code>bmake</code> are to print debugging information. Unless the flags are preceded by ‘<code>-</code>’ they are added to the <var>MAKEFLAGS</var> environment variable and will be processed by any child make processes. By default, debugging information is printed to standard error, but this can be changed using the <var>F</var> debugging flag. The debugging output is always unbuffered; in addition, if debugging is enabled but debugging output is not directed to standard output, then the standard output is line buffered. <var>Flags</var> is one or more of the following: <dl> 
<dt><var>A</var></dt> 
<dd>Print all possible debugging information; equivalent to specifying all of the debugging flags.</dd> 
<dt><var>a</var></dt> 
<dd>Print debugging information about archive searching and caching.</dd> 
<dt><var>C</var></dt> 
<dd>Print debugging information about current working directory.</dd> 
<dt><var>c</var></dt> 
<dd>Print debugging information about conditional evaluation.</dd> 
<dt><var>d</var></dt> 
<dd>Print debugging information about directory searching and caching.</dd> 
<dt><var>e</var></dt> 
<dd>Print debugging information about failed commands and targets.</dd> 
<dt><var>F</var>[<b>+</b>]<var>filename</var></dt> 
<dd>Specify where debugging output is written. This must be the last flag, because it consumes the remainder of the argument. If the character immediately after the ‘<code>F</code>’ flag is ‘<code>+</code>’, then the file will be opened in append mode; otherwise the file will be overwritten. If the file name is ‘<code>stdout</code>’ or ‘<code>stderr</code>’ then debugging output will be written to the standard output or standard error output file descriptors respectively (and the ‘<code>+</code>’ option has no effect). Otherwise, the output will be written to the named file. If the file name ends ‘<code>.%d</code>’ then the ‘<code>%d</code>’ is replaced by the pid.</dd> 
<dt><var>f</var></dt> 
<dd>Print debugging information about loop evaluation.</dd> 
<dt><var>g1</var></dt> 
<dd>Print the input graph before making anything.</dd> 
<dt><var>g2</var></dt> 
<dd>Print the input graph after making everything, or before exiting on error.</dd> 
<dt><var>g3</var></dt> 
<dd>Print the input graph before exiting on error.</dd> 
<dt><var>j</var></dt> 
<dd>Print debugging information about running multiple shells.</dd> 
<dt><var>l</var></dt> 
<dd>Print commands in Makefiles regardless of whether or not they are prefixed by ‘<code>@</code>’ or other &quot;quiet&quot; flags. Also known as &quot;loud&quot; behavior.</dd> 
<dt><var>M</var></dt> 
<dd>Print debugging information about &quot;meta&quot; mode decisions about targets.</dd> 
<dt><var>m</var></dt> 
<dd>Print debugging information about making targets, including modification dates.</dd> 
<dt><var>n</var></dt> 
<dd>Don't delete the temporary command scripts created when running commands. These temporary scripts are created in the directory referred to by the <code>TMPDIR</code> environment variable, or in /tmp if <code>TMPDIR</code> is unset or set to the empty string. The temporary scripts are created by <a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3), and have names of the form makeXXXXXX. <i>NOTE</i>: This can create many files in <code>TMPDIR</code> or /tmp, so use with care.</dd> 
<dt><var>p</var></dt> 
<dd>Print debugging information about makefile parsing.</dd> 
<dt><var>s</var></dt> 
<dd>Print debugging information about suffix-transformation rules.</dd> 
<dt><var>t</var></dt> 
<dd>Print debugging information about target list maintenance.</dd> 
<dt><var>V</var></dt> 
<dd>Force the <code>-V</code> option to print raw values of variables, overriding the default behavior set via <var>.MAKE.EXPAND_VARIABLES</var>.</dd> 
<dt><var>v</var></dt> 
<dd>Print debugging information about variable assignment.</dd> 
<dt><var>x</var></dt> 
<dd>Run shell commands with <code>-x</code> so the actual commands are printed as they are executed.</dd> </dl> </dd> 
<dt><code>-e</code></dt> 
<dd>Specify that environment variables override macro assignments within makefiles.</dd> 
<dt><code>-f</code> <var>makefile</var></dt> 
<dd>Specify a makefile to read instead of the default ‘<code>makefile</code>’. If <var>makefile</var> is ‘<code><code>-</code></code>’, standard input is read. Multiple makefiles may be specified, and are read in the order specified.</dd> 
<dt><code>-I</code> <var>directory</var></dt> 
<dd>Specify a directory in which to search for makefiles and included makefiles. The system makefile directory (or directories, see the <code>-m</code> option) is automatically included as part of this list.</dd> 
<dt><code>-i</code></dt> 
<dd>Ignore non-zero exit of shell commands in the makefile. Equivalent to specifying ‘<code><code>-</code></code>’ before each command line in the makefile.</dd> 
<dt><code>-J</code> <var>private</var></dt> 
<dd>This option should <i>not</i> be specified by the user. <p>When the <var>j</var> option is in use in a recursive build, this option is passed by a make to child makes to allow all the make processes in the build to cooperate to avoid overloading the system.</p> </dd> 
<dt><code>-j</code> <var>max_jobs</var></dt> 
<dd>Specify the maximum number of jobs that <code>bmake</code> may have running at any one time. The value is saved in <var>.MAKE.JOBS</var>. Turns compatibility mode off, unless the <var>B</var> flag is also specified. When compatibility mode is off, all commands associated with a target are executed in a single shell invocation as opposed to the traditional one shell invocation per line. This can break traditional scripts which change directories on each command invocation and then expect to start with a fresh environment on the next line. It is more efficient to correct the scripts rather than turn backwards compatibility on.</dd> 
<dt><code>-k</code></dt> 
<dd>Continue processing after errors are encountered, but only on those targets that do not depend on the target whose creation caused the error.</dd> 
<dt><code>-m</code> <var>directory</var></dt> 
<dd>Specify a directory in which to search for sys.mk and makefiles included via the <code>&lt;</code><var>file</var><code>&gt;</code>-style include statement. The <code>-m</code> option can be used multiple times to form a search path. This path will override the default system include path: /usr/share/mk. Furthermore the system include path will be appended to the search path used for <code>&quot;</code><var>file</var><code>&quot;</code>-style include statements (see the <code>-I</code> option). <p>If a file or directory name in the <code>-m</code> argument (or the <code>MAKESYSPATH</code> environment variable) starts with the string &quot;.../&quot; then <code>bmake</code> will search for the specified file or directory named in the remaining part of the argument string. The search starts with the current directory of the Makefile and then works upward towards the root of the file system. If the search is successful, then the resulting directory replaces the &quot;.../&quot; specification in the <code>-m</code> argument. If used, this feature allows <code>bmake</code> to easily search in the current source tree for customized sys.mk files (e.g., by using &quot;.../mk/sys.mk&quot; as an argument).</p> </dd> 
<dt><code>-n</code></dt> 
<dd>Display the commands that would have been executed, but do not actually execute them unless the target depends on the .MAKE special source (see below).</dd> 
<dt><code>-N</code></dt> 
<dd>Display the commands which would have been executed, but do not actually execute any of them; useful for debugging top-level makefiles without descending into subdirectories.</dd> 
<dt><code>-q</code></dt> 
<dd>Do not execute any commands, but exit 0 if the specified targets are up-to-date and 1, otherwise.</dd> 
<dt><code>-r</code></dt> 
<dd>Do not use the built-in rules specified in the system makefile.</dd> 
<dt><code>-s</code></dt> 
<dd>Do not echo any commands as they are executed. Equivalent to specifying ‘<code><code>@</code></code>’ before each command line in the makefile.</dd> 
<dt><code>-T</code> <var>tracefile</var></dt> 
<dd>When used with the <code>-j</code> flag, append a trace record to <var>tracefile</var> for each job started and completed.</dd> 
<dt><code>-t</code></dt> 
<dd>Rather than re-building a target as specified in the makefile, create it or update its modification time to make it appear up-to-date.</dd> 
<dt><code>-V</code> <var>variable</var></dt> 
<dd>Print the value of <var>variable</var>. Do not build any targets. Multiple instances of this option may be specified; the variables will be printed one per line, with a blank line for each null or undefined variable. The value printed is extracted from the global context after all makefiles have been read. By default, the raw variable contents (which may include additional unexpanded variable references) are shown. If <var>variable</var> contains a ‘<code>$</code>’ then the value will be recursively expanded to its complete resultant text before printing. The expanded value will also be printed if <var>.MAKE.EXPAND_VARIABLES</var> is set to true and the <code>-dV</code> option has not been used to override it. Note that loop-local and target-local variables, as well as values taken temporarily by global variables during makefile processing, are not accessible via this option. The <code>-dv</code> debug mode can be used to see these at the cost of generating substantial extraneous output.</dd> 
<dt><code>-v</code> <var>variable</var></dt> 
<dd>Like <code>-V</code> but the variable is always expanded to its complete value.</dd> 
<dt><code>-W</code></dt> 
<dd>Treat any warnings during makefile parsing as errors.</dd> 
<dt><code>-w</code></dt> 
<dd>Print entering and leaving directory messages, pre and post processing.</dd> 
<dt><code>-X</code></dt> 
<dd>Don't export variables passed on the command line to the environment individually. Variables passed on the command line are still exported via the <var>MAKEFLAGS</var> environment variable. This option may be useful on systems which have a small limit on the size of command arguments.</dd> 
<dt><var>variable=value</var></dt> 
<dd>Set the value of the variable <var>variable</var> to <var>value</var>. Normally, all values passed on the command line are also exported to sub-makes in the environment. The <code>-X</code> flag disables this behavior. Variable assignments should follow options for POSIX compatibility but no ordering is enforced.</dd>
</dl>
<p>There are seven different types of lines in a makefile: file dependency specifications, shell commands, variable assignments, include statements, conditional directives, for loops, and comments.</p>
<p>In general, lines may be continued from one line to the next by ending them with a backslash (‘<code>\</code>’). The trailing newline character and initial whitespace on the following line are compressed into a single space.</p> <h2>FILE DEPENDENCY SPECIFICATIONS</h2>
<p>Dependency lines consist of one or more targets, an operator, and zero or more sources. This creates a relationship where the targets “depend” on the sources and are usually created from them. The exact relationship between the target and the source is determined by the operator that separates them. The three operators are as follows:</p>
<dl> 
<dt><code>:</code></dt> 
<dd>A target is considered out-of-date if its modification time is less than those of any of its sources. Sources for a target accumulate over dependency lines when this operator is used. The target is removed if <code>bmake</code> is interrupted.</dd> 
<dt><code>!</code></dt> 
<dd>Targets are always re-created, but not until all sources have been examined and re-created as necessary. Sources for a target accumulate over dependency lines when this operator is used. The target is removed if <code>bmake</code> is interrupted.</dd> 
<dt><code>::</code></dt> 
<dd>If no sources are specified, the target is always re-created. Otherwise, a target is considered out-of-date if any of its sources has been modified more recently than the target. Sources for a target do not accumulate over dependency lines when this operator is used. The target will not be removed if <code>bmake</code> is interrupted.</dd>
</dl>
<p>Targets and sources may contain the shell wildcard values ‘<code>?</code>’, ‘<code>*</code>’, ‘<code>[]</code>’, and ‘<code>{}</code>’. The values ‘<code>?</code>’, ‘<code>*</code>’, and ‘<code>[]</code>’ may only be used as part of the final component of the target or source, and must be used to describe existing files. The value ‘<code>{}</code>’ need not necessarily be used to describe existing files. Expansion is in directory order, not alphabetically as done in the shell.</p> <h2>SHELL COMMANDS</h2>
<p>Each target may have associated with it one or more lines of shell commands, normally used to create the target. Each of the lines in this script <i>must</i> be preceded by a tab. (For historical reasons, spaces are not accepted.) While targets can appear in many dependency lines if desired, by default only one of these rules may be followed by a creation script. If the ‘<code><code>::</code></code>’ operator is used, however, all rules may include scripts and the scripts are executed in the order found.</p>
<p>Each line is treated as a separate shell command, unless the end of line is escaped with a backslash (‘<code>\</code>’) in which case that line and the next are combined. If the first characters of the command are any combination of ‘<code><code>@</code></code>’, ‘<code><code>+</code></code>’, or ‘<code><code>-</code></code>’, the command is treated specially. A ‘<code><code>@</code></code>’ causes the command not to be echoed before it is executed. A ‘<code><code>+</code></code>’ causes the command to be executed even when <code>-n</code> is given. This is similar to the effect of the .MAKE special source, except that the effect can be limited to a single line of a script. A ‘<code><code>-</code></code>’ in compatibility mode causes any non-zero exit status of the command line to be ignored.</p>
<p>When <code>bmake</code> is run in jobs mode with <code>-j</code> <var>max_jobs</var>, the entire script for the target is fed to a single instance of the shell. In compatibility (non-jobs) mode, each command is run in a separate process. If the command contains any shell meta characters (‘<code>#=|^(){};&amp;&lt;&gt;*?[]:$`\\n</code>’) it will be passed to the shell; otherwise <code>bmake</code> will attempt direct execution. If a line starts with ‘<code><code>-</code></code>’ and the shell has ErrCtl enabled then failure of the command line will be ignored as in compatibility mode. Otherwise ‘<code><code>-</code></code>’ affects the entire job; the script will stop at the first command line that fails, but the target will not be deemed to have failed.</p>
<p>Makefiles should be written so that the mode of <code>bmake</code> operation does not change their behavior. For example, any command which needs to use “cd” or “chdir” without potentially changing the directory for subsequent commands should be put in parentheses so it executes in a subshell. To force the use of one shell, escape the line breaks so as to make the whole script one command. For example:</p> <pre>avoid-chdir-side-effects:
	@echo Building $@ in `pwd`
	@(cd ${.CURDIR} &amp;&amp; ${MAKE} $@)
	@echo Back in `pwd`

ensure-one-shell-regardless-of-mode:
	@echo Building $@ in `pwd`; \
	(cd ${.CURDIR} &amp;&amp; ${MAKE} $@); \
	echo Back in `pwd`</pre> <p>Since <code>bmake</code> will <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to ‘<code><var>.OBJDIR</var></code>’ before executing any targets, each child process starts with that as its current working directory.</p> <h2>VARIABLE ASSIGNMENTS</h2>
<p>Variables in make are much like variables in the shell, and, by tradition, consist of all upper-case letters.</p> <h3>Variable assignment modifiers</h3>
<p>The five operators that can be used to assign values to variables are as follows:</p>
<dl> 
<dt><code>=</code></dt> 
<dd>Assign the value to the variable. Any previous value is overridden.</dd> 
<dt><code>+=</code></dt> 
<dd>Append the value to the current value of the variable.</dd> 
<dt><code>?=</code></dt> 
<dd>Assign the value to the variable if it is not already defined.</dd> 
<dt><code>:=</code></dt> 
<dd>Assign with expansion, i.e. expand the value before assigning it to the variable. Normally, expansion is not done until the variable is referenced. <i>NOTE</i>: References to undefined variables are <i>not</i> expanded. This can cause problems when variable modifiers are used.</dd> 
<dt><code>!=</code></dt> 
<dd>Expand the value and pass it to the shell for execution and assign the result to the variable. Any newlines in the result are replaced with spaces.</dd>
</dl>
<p>Any white-space before the assigned <var>value</var> is removed; if the value is being appended, a single space is inserted between the previous contents of the variable and the appended value.</p>
<p>Variables are expanded by surrounding the variable name with either curly braces (‘<code>{}</code>’) or parentheses (‘<code>()</code>’) and preceding it with a dollar sign (‘<code>$</code>’). If the variable name contains only a single letter, the surrounding braces or parentheses are not required. This shorter form is not recommended.</p>
<p>If the variable name contains a dollar, then the name itself is expanded first. This allows almost arbitrary variable names, however names containing dollar, braces, parenthesis, or whitespace are really best avoided!</p>
<p>If the result of expanding a variable contains a dollar sign (‘<code>$</code>’) the string is expanded again.</p>
<p>Variable substitution occurs at three distinct times, depending on where the variable is being used.</p>
<ol> <li>Variables in dependency lines are expanded as the line is read.</li> <li>Variables in shell commands are expanded when the shell command is executed.</li> <li>“.for” loop index variables are expanded on each loop iteration. Note that other variables are not expanded inside loops so the following example code: <pre><code>.for i in 1 2 3</code>
a+=     ${i}
j=      ${i}
b+=     ${j}
<code>.endfor</code>

all:
	@echo ${a}
	@echo ${b}

    </pre> will print: <pre>1 2 3
3 3 3

    </pre> Because while ${a} contains “1 2 3” after the loop is executed, ${b} contains “${j} ${j} ${j}” which expands to “3 3 3” since after the loop completes ${j} contains “3”.</li>
</ol> <h3>Variable classes</h3>
<p>The four different classes of variables (in order of increasing precedence) are:</p>
<dl> 
<dt>Environment variables</dt> 
<dd>Variables defined as part of <code>bmake</code>'s environment.</dd> 
<dt>Global variables</dt> 
<dd>Variables defined in the makefile or in included makefiles.</dd> 
<dt>Command line variables</dt> 
<dd>Variables defined as part of the command line.</dd> 
<dt>Local variables</dt> 
<dd>Variables that are defined specific to a certain target.</dd>
</dl>
<p>Local variables are all built in and their values vary magically from target to target. It is not currently possible to define new local variables. The seven local variables are as follows:</p> <dl> 
<dt><var>.ALLSRC</var></dt> 
<dd>The list of all sources for this target; also known as ‘<code><var>&gt;</var></code>’.</dd> 
<dt><var>.ARCHIVE</var></dt> 
<dd>The name of the archive file; also known as ‘<code><var>!</var></code>’.</dd> 
<dt><var>.IMPSRC</var></dt> 
<dd>In suffix-transformation rules, the name/path of the source from which the target is to be transformed (the “implied” source); also known as ‘<code><var>&lt;</var></code>’. It is not defined in explicit rules.</dd> 
<dt><var>.MEMBER</var></dt> 
<dd>The name of the archive member; also known as ‘<code><var>%</var></code>’.</dd> 
<dt><var>.OODATE</var></dt> 
<dd>The list of sources for this target that were deemed out-of-date; also known as ‘<code><var>?</var></code>’.</dd> 
<dt><var>.PREFIX</var></dt> 
<dd>The file prefix of the target, containing only the file portion, no suffix or preceding directory components; also known as ‘<code><var>*</var></code>’. The suffix must be one of the known suffixes declared with <code>.SUFFIXES</code> or it will not be recognized.</dd> 
<dt><var>.TARGET</var></dt> 
<dd>The name of the target; also known as ‘<code><var>@</var></code>’. For compatibility with other makes this is an alias for <code>.ARCHIVE</code> in archive member rules.</dd>
</dl> <p>The shorter forms (‘<code><var>&gt;</var></code>’, ‘<code><var>!</var></code>’, ‘<code><var>&lt;</var></code>’, ‘<code><var>%</var></code>’, ‘<code><var>?</var></code>’, ‘<code><var>*</var></code>’, and ‘<code><var>@</var></code>’) are permitted for backward compatibility with historical makefiles and legacy POSIX make and are not recommended.</p>
<p>Variants of these variables with the punctuation followed immediately by ‘<code>D</code>’ or ‘<code>F</code>’, e.g. ‘<code><var>$(@D)</var></code>’, are legacy forms equivalent to using the ‘<code>:H</code>’ and ‘<code>:T</code>’ modifiers. These forms are accepted for compatibility with AT&amp;T System V UNIX makefiles and POSIX but are not recommended.</p>
<p>Four of the local variables may be used in sources on dependency lines because they expand to the proper value for each target on the line. These variables are ‘<code><var>.TARGET</var></code>’, ‘<code><var>.PREFIX</var></code>’, ‘<code><var>.ARCHIVE</var></code>’, and ‘<code><var>.MEMBER</var></code>’.</p> <h3>Additional built-in variables</h3>
<p>In addition, <code>bmake</code> sets or knows about the following variables:</p>
<dl> 
<dt><var>$</var></dt> 
<dd>A single dollar sign ‘<code>$</code>’, i.e. ‘<code>$$</code>’ expands to a single dollar sign.</dd> 
<dt><var>.ALLTARGETS</var></dt> 
<dd>The list of all targets encountered in the Makefile. If evaluated during Makefile parsing, lists only those targets encountered thus far.</dd> 
<dt><var>.CURDIR</var></dt> 
<dd>A path to the directory where <code>bmake</code> was executed. Refer to the description of ‘<code><code>PWD</code></code>’ for more details.</dd> 
<dt><var>.INCLUDEDFROMDIR</var></dt> 
<dd>The directory of the file this Makefile was included from.</dd> 
<dt><var>.INCLUDEDFROMFILE</var></dt> 
<dd>The filename of the file this Makefile was included from.</dd> 
<dt><code>MAKE</code></dt> 
<dd>The name that <code>bmake</code> was executed with (<var>argv[0]</var>). For compatibility <code>bmake</code> also sets <var>.MAKE</var> with the same value. The preferred variable to use is the environment variable <code>MAKE</code> because it is more compatible with other versions of <code>bmake</code> and cannot be confused with the special target with the same name.</dd> 
<dt><var>.MAKE.DEPENDFILE</var></dt> 
<dd>Names the makefile (default ‘<code>.depend</code>’) from which generated dependencies are read.</dd> 
<dt><var>.MAKE.EXPAND_VARIABLES</var></dt> 
<dd>A boolean that controls the default behavior of the <code>-V</code> option. If true, variable values printed with <code>-V</code> are fully expanded; if false, the raw variable contents (which may include additional unexpanded variable references) are shown.</dd> 
<dt><var>.MAKE.EXPORTED</var></dt> 
<dd>The list of variables exported by <code>bmake</code>.</dd> 
<dt><var>.MAKE.JOBS</var></dt> 
<dd>The argument to the <code>-j</code> option.</dd> 
<dt><var>.MAKE.JOB.PREFIX</var></dt> 
<dd>If <code>bmake</code> is run with <var>j</var> then output for each target is prefixed with a token ‘<code>--- target ---</code>’ the first part of which can be controlled via <var>.MAKE.JOB.PREFIX</var>. If <var>.MAKE.JOB.PREFIX</var> is empty, no token is printed. <br/> For example: <code>.MAKE.JOB.PREFIX=${.newline}---${.MAKE:T}[${.MAKE.PID}]</code> would produce tokens like ‘<code>---make[1234] target ---</code>’ making it easier to track the degree of parallelism being achieved.</dd> 
<dt><code>MAKEFLAGS</code></dt> 
<dd>The environment variable ‘<code><code>MAKEFLAGS</code></code>’ may contain anything that may be specified on <code>bmake</code>'s command line. Anything specified on <code>bmake</code>'s command line is appended to the ‘<code><code>MAKEFLAGS</code></code>’ variable which is then entered into the environment for all programs which <code>bmake</code> executes.</dd> 
<dt><var>.MAKE.LEVEL</var></dt> 
<dd>The recursion depth of <code>bmake</code>. The initial instance of <code>bmake</code> will be 0, and an incremented value is put into the environment to be seen by the next generation. This allows tests like: <code>.if ${.MAKE.LEVEL} == 0</code> to protect things which should only be evaluated in the initial instance of <code>bmake</code>.</dd> 
<dt><var>.MAKE.MAKEFILE_PREFERENCE</var></dt> 
<dd>The ordered list of makefile names (default ‘<code>makefile</code>’, ‘<code>Makefile</code>’) that <code>bmake</code> will look for.</dd> 
<dt><var>.MAKE.MAKEFILES</var></dt> 
<dd>The list of makefiles read by <code>bmake</code>, which is useful for tracking dependencies. Each makefile is recorded only once, regardless of the number of times read.</dd> 
<dt><var>.MAKE.MODE</var></dt> 
<dd>Processed after reading all makefiles. Can affect the mode that <code>bmake</code> runs in. It can contain a number of keywords: <dl> 
<dt>compat</dt> 
<dd>Like <code>-B</code>, puts <code>bmake</code> into &quot;compat&quot; mode.</dd> 
<dt>meta</dt> 
<dd>Puts <code>bmake</code> into &quot;meta&quot; mode, where meta files are created for each target to capture the command run, the output generated and if filemon(4) is available, the system calls which are of interest to <code>bmake</code>. The captured output can be very useful when diagnosing errors.</dd> 
<dt>curdirOk= <var>bf</var></dt> 
<dd>Normally <code>bmake</code> will not create .meta files in ‘<code><var>.CURDIR</var></code>’. This can be overridden by setting <var>bf</var> to a value which represents True.</dd> 
<dt>missing-meta= <var>bf</var></dt> 
<dd>If <var>bf</var> is True, then a missing .meta file makes the target out-of-date.</dd> 
<dt>missing-filemon= <var>bf</var></dt> 
<dd>If <var>bf</var> is True, then missing filemon data makes the target out-of-date.</dd> 
<dt>nofilemon</dt> 
<dd>Do not use filemon(4).</dd> 
<dt>env</dt> 
<dd>For debugging, it can be useful to include the environment in the .meta file.</dd> 
<dt>verbose</dt> 
<dd>If in &quot;meta&quot; mode, print a clue about the target being built. This is useful if the build is otherwise running silently. The message printed the value of: <var>.MAKE.META.PREFIX</var>.</dd> 
<dt>ignore-cmd</dt> 
<dd>Some makefiles have commands which are simply not stable. This keyword causes them to be ignored for determining whether a target is out of date in &quot;meta&quot; mode. See also <code>.NOMETA_CMP</code>.</dd> 
<dt>silent= <var>bf</var></dt> 
<dd>If <var>bf</var> is True, when a .meta file is created, mark the target <code>.SILENT</code>.</dd> </dl> </dd> 
<dt><var>.MAKE.META.BAILIWICK</var></dt> 
<dd>In &quot;meta&quot; mode, provides a list of prefixes which match the directories controlled by <code>bmake</code>. If a file that was generated outside of <var>.OBJDIR</var> but within said bailiwick is missing, the current target is considered out-of-date.</dd> 
<dt><var>.MAKE.META.CREATED</var></dt> 
<dd>In &quot;meta&quot; mode, this variable contains a list of all the meta files updated. If not empty, it can be used to trigger processing of <var>.MAKE.META.FILES</var>.</dd> 
<dt><var>.MAKE.META.FILES</var></dt> 
<dd>In &quot;meta&quot; mode, this variable contains a list of all the meta files used (updated or not). This list can be used to process the meta files to extract dependency information.</dd> 
<dt><var>.MAKE.META.IGNORE_PATHS</var></dt> 
<dd>Provides a list of path prefixes that should be ignored; because the contents are expected to change over time. The default list includes: ‘<code>/dev /etc /proc /tmp /var/run /var/tmp</code>’</dd> 
<dt><var>.MAKE.META.IGNORE_PATTERNS</var></dt> 
<dd>Provides a list of patterns to match against pathnames. Ignore any that match.</dd> 
<dt><var>.MAKE.META.IGNORE_FILTER</var></dt> 
<dd>Provides a list of variable modifiers to apply to each pathname. Ignore if the expansion is an empty string.</dd> 
<dt><var>.MAKE.META.PREFIX</var></dt> 
<dd>Defines the message printed for each meta file updated in &quot;meta verbose&quot; mode. The default value is: <p><code>Building ${.TARGET:H:tA}/${.TARGET:T}</code></p> </dd> 
<dt><var>.MAKEOVERRIDES</var></dt> 
<dd>This variable is used to record the names of variables assigned to on the command line, so that they may be exported as part of ‘<code><code>MAKEFLAGS</code></code>’. This behavior can be disabled by assigning an empty value to ‘<code><var>.MAKEOVERRIDES</var></code>’ within a makefile. Extra variables can be exported from a makefile by appending their names to ‘<code><var>.MAKEOVERRIDES</var></code>’. ‘<code><code>MAKEFLAGS</code></code>’ is re-exported whenever ‘<code><var>.MAKEOVERRIDES</var></code>’ is modified.</dd> 
<dt><var>.MAKE.PATH_FILEMON</var></dt> 
<dd>If <code>bmake</code> was built with filemon(4) support, this is set to the path of the device node. This allows makefiles to test for this support.</dd> 
<dt><var>.MAKE.PID</var></dt> 
<dd>The process-id of <code>bmake</code>.</dd> 
<dt><var>.MAKE.PPID</var></dt> 
<dd>The parent process-id of <code>bmake</code>.</dd> 
<dt><var>.MAKE.SAVE_DOLLARS</var></dt> 
<dd>value should be a boolean that controls whether ‘<code>$$</code>’ are preserved when doing ‘<code>:=</code>’ assignments. The default is false, for backwards compatibility. Set to true for compatability with other makes. If set to false, ‘<code>$$</code>’ becomes ‘<code>$</code>’ per normal evaluation rules.</dd> 
<dt><var>MAKE_PRINT_VAR_ON_ERROR</var></dt> 
<dd>When <code>bmake</code> stops due to an error, it sets ‘<code><var>.ERROR_TARGET</var></code>’ to the name of the target that failed, ‘<code><var>.ERROR_CMD</var></code>’ to the commands of the failed target, and in &quot;meta&quot; mode, it also sets ‘<code><var>.ERROR_CWD</var></code>’ to the <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3), and ‘<code><var>.ERROR_META_FILE</var></code>’ to the path of the meta file (if any) describing the failed target. It then prints its name and the value of ‘<code><var>.CURDIR</var></code>’ as well as the value of any variables named in ‘<code><var>MAKE_PRINT_VAR_ON_ERROR</var></code>’.</dd> 
<dt><var>.newline</var></dt> 
<dd>This variable is simply assigned a newline character as its value. This allows expansions using the <code>:@</code> modifier to put a newline between iterations of the loop rather than a space. For example, the printing of ‘<code><var>MAKE_PRINT_VAR_ON_ERROR</var></code>’ could be done as ${MAKE_PRINT_VAR_ON_ERROR:@v@$v='${$v}'${.newline}@}.</dd> 
<dt><var>.OBJDIR</var></dt> 
<dd>A path to the directory where the targets are built. Its value is determined by trying to <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to the following directories in order and using the first match: <ol> <li><code>${MAKEOBJDIRPREFIX}${.CURDIR}</code> <p>(Only if ‘<code><code>MAKEOBJDIRPREFIX</code></code>’ is set in the environment or on the command line.)</p> </li> <li><code>${MAKEOBJDIR}</code> <p>(Only if ‘<code><code>MAKEOBJDIR</code></code>’ is set in the environment or on the command line.)</p> </li> <li><code>${.CURDIR}</code>/obj.<code>${MACHINE}</code></li> <li><code>${.CURDIR}</code>/obj</li> <li>/usr/obj/<code>${.CURDIR}</code></li> <li><code>${.CURDIR}</code></li> </ol> <p>Variable expansion is performed on the value before it's used, so expressions such as</p> <p><code>${.CURDIR:S,^/usr/src,/var/obj,}</code></p> may be used. This is especially useful with ‘<code><code>MAKEOBJDIR</code></code>’. <p>‘<code><var>.OBJDIR</var></code>’ may be modified in the makefile via the special target ‘<code><code>.OBJDIR</code></code>’. In all cases, <code>bmake</code> will <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to the specified directory if it exists, and set ‘<code><var>.OBJDIR</var></code>’ and ‘<code><code>PWD</code></code>’ to that directory before executing any targets.</p> </dd> 
<dt><var>.PARSEDIR</var></dt> 
<dd>A path to the directory of the current ‘<code>Makefile</code>’ being parsed.</dd> 
<dt><var>.PARSEFILE</var></dt> 
<dd>The basename of the current ‘<code>Makefile</code>’ being parsed. This variable and ‘<code><var>.PARSEDIR</var></code>’ are both set only while the ‘<code>Makefiles</code>’ are being parsed. If you want to retain their current values, assign them to a variable using assignment with expansion: (‘<code><code>:=</code></code>’).</dd> 
<dt><var>.PATH</var></dt> 
<dd>A variable that represents the list of directories that <code>bmake</code> will search for files. The search list should be updated using the target ‘<code><var>.PATH</var></code>’ rather than the variable.</dd> 
<dt><code>PWD</code></dt> 
<dd>Alternate path to the current directory. <code>bmake</code> normally sets ‘<code><var>.CURDIR</var></code>’ to the canonical path given by <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3). However, if the environment variable ‘<code><code>PWD</code></code>’ is set and gives a path to the current directory, then <code>bmake</code> sets ‘<code><var>.CURDIR</var></code>’ to the value of ‘<code><code>PWD</code></code>’ instead. This behavior is disabled if ‘<code><code>MAKEOBJDIRPREFIX</code></code>’ is set or ‘<code><code>MAKEOBJDIR</code></code>’ contains a variable transform. ‘<code><code>PWD</code></code>’ is set to the value of ‘<code><var>.OBJDIR</var></code>’ for all programs which <code>bmake</code> executes.</dd> 
<dt><code>.TARGETS</code></dt> 
<dd>The list of targets explicitly specified on the command line, if any.</dd> 
<dt><code>VPATH</code></dt> 
<dd>Colon-separated (“:”) lists of directories that <code>bmake</code> will search for files. The variable is supported for compatibility with old make programs only, use ‘<code><var>.PATH</var></code>’ instead.</dd>
</dl> <h3>Variable modifiers</h3>
<p>Variable expansion may be modified to select or modify each word of the variable (where a “word” is white-space delimited sequence of characters). The general format of a variable expansion is as follows:</p>

<p><code>${variable[:modifier[:...]]}</code></p>
<p>Each modifier begins with a colon, which may be escaped with a backslash (‘<code>\</code>’).</p>
<p>A set of modifiers can be specified via a variable, as follows:</p>

<p><code>modifier_variable=modifier[:...]</code></p>
<p><code>${variable:${modifier_variable}[:...]}</code></p>
<p>In this case the first modifier in the modifier_variable does not start with a colon, since that must appear in the referencing variable. If any of the modifiers in the modifier_variable contain a dollar sign (‘<code>$</code>’), these must be doubled to avoid early expansion.</p>
<p>The supported modifiers are:</p>
<dl> 
<dt><code>:E</code></dt> 
<dd>Replaces each word in the variable with its suffix.</dd> 
<dt><code>:H</code></dt> 
<dd>Replaces each word in the variable with everything but the last component.</dd> 
<dt><code>:M</code><var>pattern</var></dt> 
<dd>Select only those words that match <var>pattern</var>. The standard shell wildcard characters (‘<code>*</code>’, ‘<code>?</code>’, and ‘<code>[]</code>’) may be used. The wildcard characters may be escaped with a backslash (‘<code>\</code>’). As a consequence of the way values are split into words, matched, and then joined, a construct like <p><code>${VAR:M*}</code></p> will normalize the inter-word spacing, removing all leading and trailing space, and converting multiple consecutive spaces to single spaces.</dd> 
<dt><code>:N</code><var>pattern</var></dt> 
<dd>This is identical to ‘<code><code>:M</code></code>’, but selects all words which do not match <var>pattern</var>.</dd> 
<dt><code>:O</code></dt> 
<dd>Order every word in variable alphabetically.</dd> 
<dt><code>:Or</code></dt> 
<dd>Order every word in variable in reverse alphabetical order.</dd> 
<dt><code>:Ox</code></dt> 
<dd>Randomize words in variable. The results will be different each time you are referring to the modified variable; use the assignment with expansion (‘<code><code>:=</code></code>’) to prevent such behavior. For example, <pre>LIST=			uno due tre quattro
RANDOM_LIST=		${LIST:Ox}
STATIC_RANDOM_LIST:=	${LIST:Ox}

all:
	@echo &quot;${RANDOM_LIST}&quot;
	@echo &quot;${RANDOM_LIST}&quot;
	@echo &quot;${STATIC_RANDOM_LIST}&quot;
	@echo &quot;${STATIC_RANDOM_LIST}&quot;</pre> may produce output similar to: <pre>quattro due tre uno
tre due quattro uno
due uno quattro tre
due uno quattro tre</pre> </dd> 
<dt><code>:Q</code></dt> 
<dd>Quotes every shell meta-character in the variable, so that it can be passed safely to the shell.</dd> 
<dt><code>:q</code></dt> 
<dd>Quotes every shell meta-character in the variable, and also doubles ‘$’ characters so that it can be passed safely through recursive invocations of <code>bmake</code>. This is equivalent to: ‘:S/\$/&amp;&amp;/g:Q’.</dd> 
<dt><code>:R</code></dt> 
<dd>Replaces each word in the variable with everything but its suffix.</dd> 
<dt><code>:range[=count]</code></dt> 
<dd>The value is an integer sequence representing the words of the original value, or the supplied <var>count</var>.</dd> 
<dt><code>:gmtime[=utc]</code></dt> 
<dd>The value is a format string for <a href="/docs/linux/man/3-strftime/">strftime</a>(3), using <a href="/docs/linux/man/3-gmtime/">gmtime</a>(3). If a <var>utc</var> value is not provided or is 0, the current time is used.</dd> 
<dt><code>:hash</code></dt> 
<dd>Compute a 32-bit hash of the value and encode it as hex digits.</dd> 
<dt><code>:localtime[=utc]</code></dt> 
<dd>The value is a format string for <a href="/docs/linux/man/3-strftime/">strftime</a>(3), using <a href="/docs/linux/man/3-localtime/">localtime</a>(3). If a <var>utc</var> value is not provided or is 0, the current time is used.</dd> 
<dt><code>:tA</code></dt> 
<dd>Attempt to convert variable to an absolute path using <a href="/docs/linux/man/3-realpath/">realpath</a>(3), if that fails, the value is unchanged.</dd> 
<dt><code>:tl</code></dt> 
<dd>Converts variable to lower-case letters.</dd> 
<dt><code>:ts</code><var>c</var></dt> 
<dd>Words in the variable are normally separated by a space on expansion. This modifier sets the separator to the character <var>c</var>. If <var>c</var> is omitted, then no separator is used. The common escapes (including octal numeric codes), work as expected.</dd> 
<dt><code>:tu</code></dt> 
<dd>Converts variable to upper-case letters.</dd> 
<dt><code>:tW</code></dt> 
<dd>Causes the value to be treated as a single word (possibly containing embedded white space). See also ‘<code><code>:[*]</code></code>’.</dd> 
<dt><code>:tw</code></dt> 
<dd>Causes the value to be treated as a sequence of words delimited by white space. See also ‘<code><code>:[@]</code></code>’.</dd> 
<dt><code>:S</code>/<var>old_string</var>/<var>new_string</var>/[<code>1gW</code>]</dt> 
<dd> Modify the first occurrence of <var>old_string</var> in the variable's value, replacing it with <var>new_string</var>. If a ‘<code>g</code>’ is appended to the last slash of the pattern, all occurrences in each word are replaced. If a ‘<code>1</code>’ is appended to the last slash of the pattern, only the first word is affected. If a ‘<code>W</code>’ is appended to the last slash of the pattern, then the value is treated as a single word (possibly containing embedded white space). If <var>old_string</var> begins with a caret (‘<code>^</code>’), <var>old_string</var> is anchored at the beginning of each word. If <var>old_string</var> ends with a dollar sign (‘<code>$</code>’), it is anchored at the end of each word. Inside <var>new_string</var>, an ampersand (‘<code>&amp;</code>’) is replaced by <var>old_string</var> (without any ‘<code>^</code>’ or ‘<code>$</code>’). Any character may be used as a delimiter for the parts of the modifier string. The anchoring, ampersand and delimiter characters may be escaped with a backslash (‘<code>\</code>’). <p>Variable expansion occurs in the normal fashion inside both <var>old_string</var> and <var>new_string</var> with the single exception that a backslash is used to prevent the expansion of a dollar sign (‘<code>$</code>’), not a preceding dollar sign as is usual.</p> </dd> 
<dt><code>:C</code>/<var>pattern</var>/<var>replacement</var>/[<code>1gW</code>]</dt> 
<dd> The <code>:C</code> modifier is just like the <code>:S</code> modifier except that the old and new strings, instead of being simple strings, are an extended regular expression (see <a href="/docs/linux/man/3-regex/">regex</a>(3)) string <var>pattern</var> and an <a href="/docs/linux/man/1-ed/">ed</a>(1)-style string <var>replacement</var>. Normally, the first occurrence of the pattern <var>pattern</var> in each word of the value is substituted with <var>replacement</var>. The ‘<code>1</code>’ modifier causes the substitution to apply to at most one word; the ‘<code>g</code>’ modifier causes the substitution to apply to as many instances of the search pattern <var>pattern</var> as occur in the word or words it is found in; the ‘<code>W</code>’ modifier causes the value to be treated as a single word (possibly containing embedded white space). Note that ‘<code>1</code>’ and ‘<code>g</code>’ are orthogonal; the former specifies whether multiple words are potentially affected, the latter whether multiple substitutions can potentially occur within each affected word. <p>As for the <code>:S</code> modifier, the <var>pattern</var> and <var>replacement</var> are subjected to variable expansion before being parsed as regular expressions.</p> </dd> 
<dt><code>:T</code></dt> 
<dd>Replaces each word in the variable with its last component.</dd> 
<dt><code>:u</code></dt> 
<dd>Remove adjacent duplicate words (like <a href="/docs/linux/man/1-uniq/">uniq</a>(1)).</dd> 
<dt><code>:?</code><var>true_string</var><code>:</code><var>false_string</var></dt> 
<dd> If the variable name (not its value), when parsed as a .if conditional expression, evaluates to true, return as its value the <var>true_string</var>, otherwise return the <var>false_string</var>. Since the variable name is used as the expression, :? must be the first modifier after the variable name itself - which will, of course, usually contain variable expansions. A common error is trying to use expressions like <p><code>${NUMBERS:M42:?match:no}</code></p> which actually tests defined(NUMBERS), to determine is any words match &quot;42&quot; you need to use something like: <p><code>${&quot;${NUMBERS:M42}&quot; != &quot;&quot;:?match:no}</code></p> .</dd> 
<dt><var>:old_string=new_string</var></dt> 
<dd>This is the AT&amp;T System V UNIX style variable substitution. It must be the last modifier specified. If <var>old_string</var> or <var>new_string</var> do not contain the pattern matching character <var>%</var> then it is assumed that they are anchored at the end of each word, so only suffixes or entire words may be replaced. Otherwise <var>%</var> is the substring of <var>old_string</var> to be replaced in <var>new_string</var>. If only <var>old_string</var> contains the pattern matching character <var>%</var>, and <var>old_string</var> matches, then the result is the <var>new_string</var>. If only the <var>new_string</var> contains the pattern matching character <var>%</var>, then it is not treated specially and it is printed as a literal <var>%</var> on match. If there is more than one pattern matching character (<var>%</var>) in either the <var>new_string</var> or <var>old_string</var>, only the first instance is treated specially (as the pattern character); all subsequent instances are treated as regular characters <p>Variable expansion occurs in the normal fashion inside both <var>old_string</var> and <var>new_string</var> with the single exception that a backslash is used to prevent the expansion of a dollar sign (‘<code>$</code>’), not a preceding dollar sign as is usual.</p> </dd> 
<dt><code>:@</code><var>temp</var><code>@</code><var>string</var><code>@</code></dt> 
<dd> This is the loop expansion mechanism from the OSF Development Environment (ODE) make. Unlike <code>.for</code> loops expansion occurs at the time of reference. Assign <var>temp</var> to each word in the variable and evaluate <var>string</var>. The ODE convention is that <var>temp</var> should start and end with a period. For example. <p><code>${LINKS:@.LINK.@${LN} ${TARGET} ${.LINK.}@}</code></p> <p>However a single character variable is often more readable:</p> <p><code>${MAKE_PRINT_VAR_ON_ERROR:@v@$v='${$v}'${.newline}@}</code></p> </dd> 
<dt><code>:_[=var]</code></dt> 
<dd>Save the current variable value in ‘<code>$_</code>’ or the named <var>var</var> for later reference. Example usage: <pre>M_cmpv.units = 1 1000 1000000
M_cmpv = S,., ,g:_:range:@i@+ $${_:[-$$i]} \
\* $${M_cmpv.units:[$$i]}@:S,^,expr 0 ,1:sh

<code>.if ${VERSION:${M_cmpv}} &lt; ${3.1.12:L:${M_cmpv}}</code>

    </pre> Here ‘<code>$_</code>’ is used to save the result of the ‘<code>:S</code>’ modifier which is later referenced using the index values from ‘<code>:range</code>’.</dd> 
<dt><code>:U</code><var>newval</var></dt> 
<dd>If the variable is undefined <var>newval</var> is the value. If the variable is defined, the existing value is returned. This is another ODE make feature. It is handy for setting per-target CFLAGS for instance: <p><code>${_${.TARGET:T}_CFLAGS:U${DEF_CFLAGS}}</code></p> If a value is only required if the variable is undefined, use: <p><code>${VAR:D:Unewval}</code></p> </dd> 
<dt><code>:D</code><var>newval</var></dt> 
<dd>If the variable is defined <var>newval</var> is the value.</dd> 
<dt><code>:L</code></dt> 
<dd>The name of the variable is the value.</dd> 
<dt><code>:P</code></dt> 
<dd>The path of the node which has the same name as the variable is the value. If no such node exists or its path is null, then the name of the variable is used. In order for this modifier to work, the name (node) must at least have appeared on the rhs of a dependency.</dd> 
<dt><code>:!</code><var>cmd</var><code>!</code></dt> 
<dd> The output of running <var>cmd</var> is the value.</dd> 
<dt><code>:sh</code></dt> 
<dd>If the variable is non-empty it is run as a command and the output becomes the new value.</dd> 
<dt><code>::=</code><var>str</var></dt> 
<dd>The variable is assigned the value <var>str</var> after substitution. This modifier and its variations are useful in obscure situations such as wanting to set a variable when shell commands are being parsed. These assignment modifiers always expand to nothing, so if appearing in a rule line by themselves should be preceded with something to keep <code>bmake</code> happy. <p>The ‘<code><code>::</code></code>’ helps avoid false matches with the AT&amp;T System V UNIX style <code>:=</code> modifier and since substitution always occurs the <code>::=</code> form is vaguely appropriate.</p> </dd> 
<dt><code>::?=</code><var>str</var></dt> 
<dd>As for <code>::=</code> but only if the variable does not already have a value.</dd> 
<dt><code>::+=</code><var>str</var></dt> 
<dd>Append <var>str</var> to the variable.</dd> 
<dt><code>::!=</code><var>cmd</var></dt> 
<dd>Assign the output of <var>cmd</var> to the variable.</dd> 
<dt><code>:[</code><var>range</var><code>]</code></dt> 
<dd>Selects one or more words from the value, or performs other operations related to the way in which the value is divided into words. <p>Ordinarily, a value is treated as a sequence of words delimited by white space. Some modifiers suppress this behavior, causing a value to be treated as a single word (possibly containing embedded white space). An empty value, or a value that consists entirely of white-space, is treated as a single word. For the purposes of the ‘<code><code>:[]</code></code>’ modifier, the words are indexed both forwards using positive integers (where index 1 represents the first word), and backwards using negative integers (where index -1 represents the last word).</p> <p>The <var>range</var> is subjected to variable expansion, and the expanded result is then interpreted as follows:</p> <dl> 
<dt><var>index</var></dt> 
<dd>Selects a single word from the value.</dd> 
<dt><var>start</var><code>..</code><var>end</var></dt> 
<dd>Selects all words from <var>start</var> to <var>end</var>, inclusive. For example, ‘<code><code>:[2..-1]</code></code>’ selects all words from the second word to the last word. If <var>start</var> is greater than <var>end</var>, then the words are output in reverse order. For example, ‘<code><code>:[-1..1]</code></code>’ selects all the words from last to first. If the list is already ordered, then this effectively reverses the list, but it is more efficient to use ‘<code><code>:Or</code></code>’ instead of ‘<code><code>:O:[-1..1]</code></code>’.</dd> 
<dt><code>*</code></dt> 
<dd>Causes subsequent modifiers to treat the value as a single word (possibly containing embedded white space). Analogous to the effect of &quot;$*&quot; in Bourne shell.</dd> 
<dt>0</dt> 
<dd>Means the same as ‘<code><code>:[*]</code></code>’.</dd> 
<dt><code>@</code></dt> 
<dd>Causes subsequent modifiers to treat the value as a sequence of words delimited by white space. Analogous to the effect of &quot;$@&quot; in Bourne shell.</dd> 
<dt><code>#</code></dt> 
<dd>Returns the number of words in the value.</dd> </dl> </dd>
</dl> <h2>INCLUDE STATEMENTS, CONDITIONALS AND FOR LOOPS</h2>
<p>Makefile inclusion, conditional structures and for loops reminiscent of the C programming language are provided in <code>bmake</code>. All such structures are identified by a line beginning with a single dot (‘<code>.</code>’) character. Files are included with either <code>.include &lt;</code><var>file</var><code>&gt;</code> or <code>.include &quot;</code><var>file</var><code>&quot;</code>. Variables between the angle brackets or double quotes are expanded to form the file name. If angle brackets are used, the included makefile is expected to be in the system makefile directory. If double quotes are used, the including makefile's directory and any directories specified using the <code>-I</code> option are searched before the system makefile directory. For compatibility with other versions of <code>bmake</code> ‘<code>include file ...</code>’ is also accepted.</p>
<p>If the include statement is written as <code>.-include</code> or as <code>.sinclude</code> then errors locating and/or opening include files are ignored.</p>
<p>If the include statement is written as <code>.dinclude</code> not only are errors locating and/or opening include files ignored, but stale dependencies within the included file will be ignored just like <var>.MAKE.DEPENDFILE</var>.</p>
<p>Conditional expressions are also preceded by a single dot as the first character of a line. The possible conditionals are as follows:</p>
<dl> 
<dt><code>.error</code> <var>message</var></dt> 
<dd>The message is printed along with the name of the makefile and line number, then <code>bmake</code> will exit.</dd> 
<dt><code>.export</code> <var>variable ...</var></dt> 
<dd>Export the specified global variable. If no variable list is provided, all globals are exported except for internal variables (those that start with ‘<code>.</code>’). This is not affected by the <code>-X</code> flag, so should be used with caution. For compatibility with other <code>bmake</code> programs ‘<code>export variable=value</code>’ is also accepted. <p>Appending a variable name to <var>.MAKE.EXPORTED</var> is equivalent to exporting a variable.</p> </dd> 
<dt><code>.export-env</code> <var>variable ...</var></dt> 
<dd>The same as ‘<code>.export</code>’, except that the variable is not appended to <var>.MAKE.EXPORTED</var>. This allows exporting a value to the environment which is different from that used by <code>bmake</code> internally.</dd> 
<dt><code>.export-literal</code> <var>variable ...</var></dt> 
<dd>The same as ‘<code>.export-env</code>’, except that variables in the value are not expanded.</dd> 
<dt><code>.info</code> <var>message</var></dt> 
<dd>The message is printed along with the name of the makefile and line number.</dd> 
<dt><code>.undef</code> <var>variable</var></dt> 
<dd>Un-define the specified global variable. Only global variables may be un-defined.</dd> 
<dt><code>.unexport</code> <var>variable ...</var></dt> 
<dd>The opposite of ‘<code>.export</code>’. The specified global <var>variable</var> will be removed from <var>.MAKE.EXPORTED</var>. If no variable list is provided, all globals are unexported, and <var>.MAKE.EXPORTED</var> deleted.</dd> 
<dt><code>.unexport-env</code></dt> 
<dd>Unexport all globals previously exported and clear the environment inherited from the parent. This operation will cause a memory leak of the original environment, so should be used sparingly. Testing for <var>.MAKE.LEVEL</var> being 0, would make sense. Also note that any variables which originated in the parent environment should be explicitly preserved if desired. For example: <pre><code>.if ${.MAKE.LEVEL} == 0</code>
PATH := ${PATH}
<code>.unexport-env</code>
<code>.export PATH</code>
<code>.endif</code>

    </pre> Would result in an environment containing only ‘<code><code>PATH</code></code>’, which is the minimal useful environment. Actually ‘<code><code>.MAKE.LEVEL</code></code>’ will also be pushed into the new environment.</dd> 
<dt><code>.warning</code> <var>message</var></dt> 
<dd>The message prefixed by ‘<code>warning:</code>’ is printed along with the name of the makefile and line number.</dd> 
<dt><code>.if</code> [!]<var>expression</var> [<var>operator expression ...</var>]</dt> 
<dd>Test the value of an expression.</dd> 
<dt><code>.ifdef</code> [!]<var>variable</var> [<var>operator variable ...</var>]</dt> 
<dd>Test the value of a variable.</dd> 
<dt><code>.ifndef</code> [!]<var>variable</var> [<var>operator variable ...</var>]</dt> 
<dd>Test the value of a variable.</dd> 
<dt><code>.ifmake</code> [!]<var>target</var> [<var>operator target ...</var>]</dt> 
<dd>Test the target being built.</dd> 
<dt><code>.ifnmake</code> [!] <var>target</var> [<var>operator target ...</var>]</dt> 
<dd>Test the target being built.</dd> 
<dt><code>.else</code></dt> 
<dd>Reverse the sense of the last conditional.</dd> 
<dt><code>.elif</code> [!] <var>expression</var> [<var>operator expression ...</var>]</dt> 
<dd>A combination of ‘<code><code>.else</code></code>’ followed by ‘<code><code>.if</code></code>’.</dd> 
<dt><code>.elifdef</code> [!]<var>variable</var> [<var>operator variable ...</var>]</dt> 
<dd>A combination of ‘<code><code>.else</code></code>’ followed by ‘<code><code>.ifdef</code></code>’.</dd> 
<dt><code>.elifndef</code> [!]<var>variable</var> [<var>operator variable ...</var>]</dt> 
<dd>A combination of ‘<code><code>.else</code></code>’ followed by ‘<code><code>.ifndef</code></code>’.</dd> 
<dt><code>.elifmake</code> [!]<var>target</var> [<var>operator target ...</var>]</dt> 
<dd>A combination of ‘<code><code>.else</code></code>’ followed by ‘<code><code>.ifmake</code></code>’.</dd> 
<dt><code>.elifnmake</code> [!]<var>target</var> [<var>operator target ...</var>]</dt> 
<dd>A combination of ‘<code><code>.else</code></code>’ followed by ‘<code><code>.ifnmake</code></code>’.</dd> 
<dt><code>.endif</code></dt> 
<dd>End the body of the conditional.</dd>
</dl>
<p>The <var>operator</var> may be any one of the following:</p>
<dl> 
<dt><code>||</code></dt> 
<dd>Logical OR.</dd> 
<dt><code>&amp;&amp;</code></dt> 
<dd>Logical AND; of higher precedence than “||”.</dd>
</dl>
<p>As in C, <code>bmake</code> will only evaluate a conditional as far as is necessary to determine its value. Parentheses may be used to change the order of evaluation. The boolean operator ‘<code><code>!</code></code>’ may be used to logically negate an entire conditional. It is of higher precedence than ‘<code><code>&amp;&amp;</code></code>’.</p>
<p>The value of <var>expression</var> may be any of the following:</p>
<dl> 
<dt><code>defined</code></dt> 
<dd>Takes a variable name as an argument and evaluates to true if the variable has been defined.</dd> 
<dt><code>make</code></dt> 
<dd>Takes a target name as an argument and evaluates to true if the target was specified as part of <code>bmake</code>'s command line or was declared the default target (either implicitly or explicitly, see <var>.MAIN</var>) before the line containing the conditional.</dd> 
<dt><code>empty</code></dt> 
<dd>Takes a variable, with possible modifiers, and evaluates to true if the expansion of the variable would result in an empty string.</dd> 
<dt><code>exists</code></dt> 
<dd>Takes a file name as an argument and evaluates to true if the file exists. The file is searched for on the system search path (see <var>.PATH</var>).</dd> 
<dt><code>target</code></dt> 
<dd>Takes a target name as an argument and evaluates to true if the target has been defined.</dd> 
<dt><code>commands</code></dt> 
<dd>Takes a target name as an argument and evaluates to true if the target has been defined and has commands associated with it.</dd>
</dl>
<p><var>Expression</var> may also be an arithmetic or string comparison. Variable expansion is performed on both sides of the comparison, after which the integral values are compared. A value is interpreted as hexadecimal if it is preceded by 0x, otherwise it is decimal; octal numbers are not supported. The standard C relational operators are all supported. If after variable expansion, either the left or right hand side of a ‘<code><code>==</code></code>’ or ‘<code><code>!=</code></code>’ operator is not an integral value, then string comparison is performed between the expanded variables. If no relational operator is given, it is assumed that the expanded variable is being compared against 0 or an empty string in the case of a string comparison.</p>
<p>When <code>bmake</code> is evaluating one of these conditional expressions, and it encounters a (white-space separated) word it doesn't recognize, either the “make” or “defined” expression is applied to it, depending on the form of the conditional. If the form is ‘<code><code>.ifdef</code></code>’, ‘<code><code>.ifndef</code></code>’, or ‘<code><code>.if</code></code>’ the “defined” expression is applied. Similarly, if the form is ‘<code><code>.ifmake</code></code>’ or ‘<code><code>.ifnmake</code></code>’, the “make” expression is applied.</p>
<p>If the conditional evaluates to true the parsing of the makefile continues as before. If it evaluates to false, the following lines are skipped. In both cases this continues until a ‘<code><code>.else</code></code>’ or ‘<code><code>.endif</code></code>’ is found.</p>
<p>For loops are typically used to apply a set of rules to a list of files. The syntax of a for loop is:</p>

<dl> 
<dt><code>.for</code> <var>variable</var> [<var>variable ...</var>] <code>in</code> <var>expression</var></dt> <dd style="width: auto;"> </dd> 
<dt>⟨make-rules⟩</dt> <dd style="width: auto;"> </dd> 
<dt><code>.endfor</code></dt> <dd style="width: auto;"> </dd>
</dl>
<p>After the for <code>expression</code> is evaluated, it is split into words. On each iteration of the loop, one word is taken and assigned to each <code>variable</code>, in order, and these <code>variables</code> are substituted into the <code>make-rules</code> inside the body of the for loop. The number of words must come out even; that is, if there are three iteration variables, the number of words provided must be a multiple of three.</p> <h2>COMMENTS</h2>
<p>Comments begin with a hash (‘<code>#</code>’) character, anywhere but in a shell command line, and continue to the end of an unescaped new line.</p> <h2>SPECIAL SOURCES (ATTRIBUTES)</h2>
<dl> 
<dt><code>.EXEC</code></dt> 
<dd>Target is never out of date, but always execute commands anyway.</dd> 
<dt><code>.IGNORE</code></dt> 
<dd>Ignore any errors from the commands associated with this target, exactly as if they all were preceded by a dash (‘<code>-</code>’).</dd> 
<dt><code>.MADE</code></dt> 
<dd>Mark all sources of this target as being up-to-date.</dd> 
<dt><code>.MAKE</code></dt> 
<dd>Execute the commands associated with this target even if the <code>-n</code> or <code>-t</code> options were specified. Normally used to mark recursive <code>bmake</code>s.</dd> 
<dt><code>.META</code></dt> 
<dd>Create a meta file for the target, even if it is flagged as <code>.PHONY</code>, <code>.MAKE</code>, or <code>.SPECIAL</code>. Usage in conjunction with <code>.MAKE</code> is the most likely case. In &quot;meta&quot; mode, the target is out-of-date if the meta file is missing.</dd> 
<dt><code>.NOMETA</code></dt> 
<dd>Do not create a meta file for the target. Meta files are also not created for <code>.PHONY</code>, <code>.MAKE</code>, or <code>.SPECIAL</code> targets.</dd> 
<dt><code>.NOMETA_CMP</code></dt> 
<dd>Ignore differences in commands when deciding if target is out of date. This is useful if the command contains a value which always changes. If the number of commands change, though, the target will still be out of date. The same effect applies to any command line that uses the variable <var>.OODATE</var>, which can be used for that purpose even when not otherwise needed or desired: <pre>skip-compare-for-some:
	@echo this will be compared
	@echo this will not ${.OODATE:M.NOMETA_CMP}
	@echo this will also be compared

    </pre> The <code>:M</code> pattern suppresses any expansion of the unwanted variable.</dd> 
<dt><code>.NOPATH</code></dt> 
<dd>Do not search for the target in the directories specified by <code>.PATH</code>.</dd> 
<dt><code>.NOTMAIN</code></dt> 
<dd>Normally <code>bmake</code> selects the first target it encounters as the default target to be built if no target was specified. This source prevents this target from being selected.</dd> 
<dt><code>.OPTIONAL</code></dt> 
<dd>If a target is marked with this attribute and <code>bmake</code> can't figure out how to create it, it will ignore this fact and assume the file isn't needed or already exists.</dd> 
<dt><code>.PHONY</code></dt> 
<dd>The target does not correspond to an actual file; it is always considered to be out of date, and will not be created with the <code>-t</code> option. Suffix-transformation rules are not applied to <code>.PHONY</code> targets.</dd> 
<dt><code>.PRECIOUS</code></dt> 
<dd>When <code>bmake</code> is interrupted, it normally removes any partially made targets. This source prevents the target from being removed.</dd> 
<dt><code>.RECURSIVE</code></dt> 
<dd>Synonym for <code>.MAKE</code>.</dd> 
<dt><code>.SILENT</code></dt> 
<dd>Do not echo any of the commands associated with this target, exactly as if they all were preceded by an at sign (‘<code>@</code>’).</dd> 
<dt><code>.USE</code></dt> 
<dd>Turn the target into <code>bmake</code>'s version of a macro. When the target is used as a source for another target, the other target acquires the commands, sources, and attributes (except for <code>.USE</code>) of the source. If the target already has commands, the <code>.USE</code> target's commands are appended to them.</dd> 
<dt><code>.USEBEFORE</code></dt> 
<dd>Exactly like <code>.USE</code>, but prepend the <code>.USEBEFORE</code> target commands to the target.</dd> 
<dt><code>.WAIT</code></dt> 
<dd>If <code>.WAIT</code> appears in a dependency line, the sources that precede it are made before the sources that succeed it in the line. Since the dependents of files are not made until the file itself could be made, this also stops the dependents being built unless they are needed for another branch of the dependency tree. So given: <pre>x: a .WAIT b
	echo x
a:
	echo a
b: b1
	echo b
b1:
	echo b1

    </pre> the output is always ‘<code>a</code>’, ‘<code>b1</code>’, ‘<code>b</code>’, ‘<code>x</code>’. <br/> The ordering imposed by <code>.WAIT</code> is only relevant for parallel makes.</dd>
</dl> <h2>SPECIAL TARGETS</h2>
<p>Special targets may not be included with other targets, i.e. they must be the only target specified.</p>
<dl> 
<dt><code>.BEGIN</code></dt> 
<dd>Any command lines attached to this target are executed before anything else is done.</dd> 
<dt><code>.DEFAULT</code></dt> 
<dd>This is sort of a <code>.USE</code> rule for any target (that was used only as a source) that <code>bmake</code> can't figure out any other way to create. Only the shell script is used. The <code>.IMPSRC</code> variable of a target that inherits <code>.DEFAULT</code>'s commands is set to the target's own name.</dd> 
<dt><code>.DELETE_ON_ERROR</code></dt> 
<dd>If this target is present in the makefile, it globally causes make to delete targets whose commands fail. (By default, only targets whose commands are interrupted during execution are deleted. This is the historical behavior.) This setting can be used to help prevent half-finished or malformed targets from being left around and corrupting future rebuilds.</dd> 
<dt><code>.END</code></dt> 
<dd>Any command lines attached to this target are executed after everything else is done.</dd> 
<dt><code>.ERROR</code></dt> 
<dd>Any command lines attached to this target are executed when another target fails. The <code>.ERROR_TARGET</code> variable is set to the target that failed. See also <code>MAKE_PRINT_VAR_ON_ERROR</code>.</dd> 
<dt><code>.IGNORE</code></dt> 
<dd>Mark each of the sources with the <code>.IGNORE</code> attribute. If no sources are specified, this is the equivalent of specifying the <code>-i</code> option.</dd> 
<dt><code>.INTERRUPT</code></dt> 
<dd>If <code>bmake</code> is interrupted, the commands for this target will be executed.</dd> 
<dt><code>.MAIN</code></dt> 
<dd>If no target is specified when <code>bmake</code> is invoked, this target will be built.</dd> 
<dt><code>.MAKEFLAGS</code></dt> 
<dd>This target provides a way to specify flags for <code>bmake</code> when the makefile is used. The flags are as if typed to the shell, though the <code>-f</code> option will have no effect.</dd> 
<dt><code>.NOPATH</code></dt> 
<dd>Apply the <code>.NOPATH</code> attribute to any specified sources.</dd> 
<dt><code>.NOTPARALLEL</code></dt> 
<dd>Disable parallel mode.</dd> 
<dt><code>.NO_PARALLEL</code></dt> 
<dd>Synonym for <code>.NOTPARALLEL</code>, for compatibility with other pmake variants.</dd> 
<dt><code>.OBJDIR</code></dt> 
<dd>The source is a new value for ‘<code><var>.OBJDIR</var></code>’. If it exists, <code>bmake</code> will <a href="/docs/linux/man/2-chdir/">chdir</a>(2) to it and update the value of ‘<code><var>.OBJDIR</var></code>’.</dd> 
<dt><code>.ORDER</code></dt> 
<dd>The named targets are made in sequence. This ordering does not add targets to the list of targets to be made. Since the dependents of a target do not get built until the target itself could be built, unless ‘<code>a</code>’ is built by another part of the dependency graph, the following is a dependency loop: <pre>.ORDER: b a
b: a</pre> <p>The ordering imposed by <code>.ORDER</code> is only relevant for parallel makes.</p> </dd> 
<dt><code>.PATH</code></dt> 
<dd>The sources are directories which are to be searched for files not found in the current directory. If no sources are specified, any previously specified directories are deleted. If the source is the special <code>.DOTLAST</code> target, then the current working directory is searched last.</dd> 
<dt><code>.PATH.</code><var>suffix</var></dt> 
<dd>Like <code>.PATH</code> but applies only to files with a particular suffix. The suffix must have been previously declared with <code>.SUFFIXES</code>.</dd> 
<dt><code>.PHONY</code></dt> 
<dd>Apply the <code>.PHONY</code> attribute to any specified sources.</dd> 
<dt><code>.PRECIOUS</code></dt> 
<dd>Apply the <code>.PRECIOUS</code> attribute to any specified sources. If no sources are specified, the <code>.PRECIOUS</code> attribute is applied to every target in the file.</dd> 
<dt><code>.SHELL</code></dt> 
<dd>Sets the shell that <code>bmake</code> will use to execute commands. The sources are a set of <var>field=value</var> pairs. <dl> 
<dt><var>name</var></dt> 
<dd>This is the minimal specification, used to select one of the built-in shell specs; <var>sh</var>, <var>ksh</var>, and <var>csh</var>.</dd> 
<dt><var>path</var></dt> 
<dd>Specifies the path to the shell.</dd> 
<dt><var>hasErrCtl</var></dt> 
<dd>Indicates whether the shell supports exit on error.</dd> 
<dt><var>check</var></dt> 
<dd>The command to turn on error checking.</dd> 
<dt><var>ignore</var></dt> 
<dd>The command to disable error checking.</dd> 
<dt><var>echo</var></dt> 
<dd>The command to turn on echoing of commands executed.</dd> 
<dt><var>quiet</var></dt> 
<dd>The command to turn off echoing of commands executed.</dd> 
<dt><var>filter</var></dt> 
<dd>The output to filter after issuing the <var>quiet</var> command. It is typically identical to <var>quiet</var>.</dd> 
<dt><var>errFlag</var></dt> 
<dd>The flag to pass the shell to enable error checking.</dd> 
<dt><var>echoFlag</var></dt> 
<dd>The flag to pass the shell to enable command echoing.</dd> 
<dt><var>newline</var></dt> 
<dd>The string literal to pass the shell that results in a single newline character when used outside of any quoting characters.</dd> </dl> Example: <pre>.SHELL: name=ksh path=/bin/ksh hasErrCtl=true \
	check=&quot;set -e&quot; ignore=&quot;set +e&quot; \
	echo=&quot;set -v&quot; quiet=&quot;set +v&quot; filter=&quot;set +v&quot; \
	echoFlag=v errFlag=e newline=&quot;'\n'&quot;</pre> </dd> 
<dt><code>.SILENT</code></dt> 
<dd>Apply the <code>.SILENT</code> attribute to any specified sources. If no sources are specified, the <code>.SILENT</code> attribute is applied to every command in the file.</dd> 
<dt><code>.STALE</code></dt> 
<dd>This target gets run when a dependency file contains stale entries, having <var>.ALLSRC</var> set to the name of that dependency file.</dd> 
<dt><code>.SUFFIXES</code></dt> 
<dd>Each source specifies a suffix to <code>bmake</code>. If no sources are specified, any previously specified suffixes are deleted. It allows the creation of suffix-transformation rules. <p>Example:</p> <pre>.SUFFIXES: .o
.c.o:
	cc -o ${.TARGET} -c ${.IMPSRC}</pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>bmake</code> uses the following environment variables, if they exist: <code>MACHINE</code>, <code>MACHINE_ARCH</code>, <code>MACHINE_MULTIARCH</code>, <code>MAKE</code>, <code>MAKEFLAGS</code>, <code>MAKEOBJDIR</code>, <code>MAKEOBJDIRPREFIX</code>, <code>MAKESYSPATH</code>, <code>PWD</code>, and <code>TMPDIR</code>.</p>
<p><code>MAKEOBJDIRPREFIX</code> and <code>MAKEOBJDIR</code> may only be set in the environment or on the command line to <code>bmake</code> and not as makefile variables; see the description of ‘<code><var>.OBJDIR</var></code>’ for more details.</p> <h2>FILES</h2>
<dl> 
<dt>.depend</dt> 
<dd>list of dependencies</dd> 
<dt>Makefile</dt> 
<dd>list of dependencies</dd> 
<dt>makefile</dt> 
<dd>list of dependencies</dd> 
<dt>sys.mk</dt> 
<dd>system makefile</dd> 
<dt>/usr/share/mk</dt> 
<dd>system makefile directory</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>The basic make syntax is compatible between different versions of make; however the special variables, variable modifiers and conditionals are not.</p> <h3>Older versions</h3>
<p>An incomplete list of changes in older versions of <code>bmake</code>:</p>
<p>The way that .for loop variables are substituted changed after NetBSD 5.0 so that they still appear to be variable expansions. In particular this stops them being treated as syntax, and removes some obscure problems using them in .if statements.</p>
<p>The way that parallel makes are scheduled changed in NetBSD 4.0 so that .ORDER and .WAIT apply recursively to the dependent nodes. The algorithms used may change again in the future.</p> <h3>Other make dialects</h3>
<p>Other make dialects (GNU make, SVR4 make, POSIX make, etc.) do not support most of the features of <code>bmake</code> as described in this manual. Most notably:</p>
<ul> <li>The <code>.WAIT</code> and <code>.ORDER</code> declarations and most functionality pertaining to parallelization. (GNU make supports parallelization but lacks these features needed to control it effectively.)</li> <li>Directives, including for loops and conditionals and most of the forms of include files. (GNU make has its own incompatible and less powerful syntax for conditionals.)</li> <li>All built-in variables that begin with a dot.</li> <li>Most of the special sources and targets that begin with a dot, with the notable exception of <code>.PHONY</code>, <code>.PRECIOUS</code>, and <code>.SUFFIXES</code>.</li> <li>Variable modifiers, except for the <p><code>:old=new</code></p> string substitution, which does not portably support globbing with ‘<code>%</code>’ and historically only works on declared suffixes.</li> <li>The <code>$&gt;</code> variable even in its short form; most makes support this functionality but its name varies.</li>
</ul>
<p>Some features are somewhat more portable, such as assignment with <code>+=</code>, <code>?=</code>, and <code>!=</code>. The <code>.PATH</code> functionality is based on an older feature <code>VPATH</code> found in GNU make and many versions of SVR4 make; however, historically its behavior is too ill-defined (and too buggy) to rely upon.</p>
<p>The <code>$@</code> and <code>$&lt;</code> variables are more or less universally portable, as is the <code>$(MAKE)</code> variable. Basic use of suffix rules (for files only in the current directory, not trying to chain transformations together, etc.) is also reasonably portable.</p> <h2>SEE ALSO</h2>
<p>mkdep(1)</p> <h2>HISTORY</h2>
<p><code>bmake</code> is derived from NetBSD <a href="/docs/linux/man/1-make/">make</a>(1). It uses autoconf to facilitate portability to other platforms.</p>
<p>A make command appeared in Version 7 AT&amp;T UNIX. This make implementation is based on Adam De Boor's pmake program which was written for Sprite at Berkeley. It was designed to be a parallel distributed make running jobs on different machines using a daemon called “customs”.</p>
<p>Historically the target/dependency “FRC” has been used to FoRCe rebuilding (since the target/dependency does not exist... unless someone creates an “FRC” file).</p> <h2>BUGS</h2>
<p>The make syntax is difficult to parse without actually acting on the data. For instance, finding the end of a variable's use should involve scanning each of the modifiers, using the correct terminator for each field. In many places make just counts {} and () in order to find the end of a variable expansion.</p>
<p>There is no way of escaping a space character in a filename.</p>
