---
title: "remind(1)"
name: "remind"
section: "1"
letter: "r"
url: "/docs/linux/man/1-remind/"
description: "remind – a sophisticated reminder service"
---

<p>remind – a sophisticated reminder service</p> <h2>THE BOOK OF REMIND</h2>
<p>This man page is a good <i>reference</i> for Remind. However, if you are a novice wishing to <i>learn</i> Remind, I suggest downloading &quot;The Book of Remind&quot; from the Remind home page at the following URL:</p>

<pre>        https://dianne.skoll.ca/projects/remind/</pre> <h2>SYNOPSIS</h2>
<pre><code>remind [options] filename [date] [*rep] [time]</code></pre><h2>DESCRIPTION</h2>
<p><b>Remind</b> reads the supplied <i>filename</i> and executes the commands found in it. The commands are used to issue reminders and alarms. Each reminder or alarm can consist of a message sent to standard output, or a program to be executed.</p>
<p>If <i>filename</i> is specified as a single dash '-', then <b>Remind</b> takes its input from standard input. In this case, if <b>Remind</b> has been compiled against the GNU Readline library, it will use Readline to give you an interactive line-editing interface.</p>
<p>If <i>filename</i> happens to be a directory rather than a plain file, then <b>Remind</b> reads all of the files (but not any subdirectories!) in that directory that match the pattern &quot;*.rem&quot;. The files are read in sorted order; the sort order may depend on your locale, but should match the sort order used by the shell to expand &quot;*.rem&quot;.</p>

<p><b>Remind</b> reads its files starting from the beginning to the end, or until it encounters a line whose sole content is &quot;__EOF__&quot; (without the quotes.) Anything after the __EOF__ marker is completely ignored.</p>
 <h2>MODES OF OPERATION</h2>
<p><b>Remind</b> has four major modes of operation:</p>
<dl> 
<dt><b>Agenda Mode</b></dt> 
<dd>Agenda mode is the default mode. In this mode, <b>Remind</b> prints today's reminders on standard output and exits. It may fork a background process to pop up queued reminders for later in the day.</dd> 
<dt><b>Calendar Mode</b></dt> 
<dd>In this mode, <b>Remind</b> generates a calendar either by drawing it in the terminal or by sending data in computer-readable format to a back-end program that actually draws the calendar.</dd> 
<dt><b>Daemon Mode</b></dt> 
<dd>This is a special mode of operation in which <b>Remind</b> is invoked by a front-end and runs as a daemon, accepting requests from the front-end and sending messages back to the front-end. <b>TkRemind</b> uses <b>Remind</b> in daemon mode.</dd> 
<dt><b>Purge Mode</b></dt> 
<dd>In this mode, <b>Remind</b> produces no output, but creates new versions of its input files with all expired reminders commented out.  </dd>
</dl> <h2>OPTIONS</h2>
<p><b>Remind</b> has a slew of options. If you're new to the program, ignore them for now and skip to the section &quot;REMINDER FILES&quot;.</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>The <b>-n</b> option causes <b>Remind</b> to print the <b>next</b> occurrence of each reminder in a simple calendar format. You can sort this by date by piping the output through <b><a href="/docs/linux/man/1-sort/">sort</a>(1)</b>. Note that the <b>-n</b> option causes any <b>-g</b> option to be <i>ignored</i> and also implicitly enables the <b>-o</b> option.</dd> 
<dt><b>-j[<i>n</i>]</b></dt> 
<dd>Runs <b>Remind</b> in &quot;purge&quot; mode to get rid of expired reminders. See the section PURGE MODE for details.</dd> 
<dt><b>-r</b></dt> 
<dd>The <b>-r</b> option disables <b>RUN</b> directives and the <b>shell()</b> function.</dd> 
<dt><b>-c<i>[flags]</i><i>n</i></b></dt> 
<dd>The <b>-c</b> option causes <b>Remind</b> to produce a calendar that is sent to standard output. If you supply a number <i>n</i>, then a calendar will be generated for <i>n</i> months, starting with the current month. By default, a calendar for only the current month is produced. This option implicitly enables the <b>-o</b> option.</dd>
</dl> <p>You can precede <i>n</i> (if any) with a set of flags. The flags are as follows:</p>
<dl> 
<dt><b>'+'</b></dt> 
<dd>causes a calendar for <i>n</i> weeks to be produced.</dd> 
<dt><b>'a'</b></dt> 
<dd>causes <b>Remind</b> to display reminders on the calendar on the day they actually occur <i>as well as</i> on any preceding days specified by the reminder's <i>delta</i>. This <i>also</i> causes <b>Remind</b> to include text outside %&quot;...%&quot; sequences that would otherwise be removed (though the actual %&quot; markers themselves are removed.)</dd> 
<dt><b>'l'</b></dt> 
<dd>causes <b>Remind</b> to use VT100 line-drawing characters to draw the calendar. The characters are hard-coded and will only work on terminals that emulate the VT00 line-drawing character set.</dd> 
<dt><b>'u'</b></dt> 
<dd>is similar to 'l', but causes <b>Remind</b> to use UNICODE line-drawing characters to draw the calendar. The characters are hard-coded and will only work on terminals that are set to UTF-8 character encoding. This flag also enables the use of the UNICODE &quot;left-to-right&quot; mark that can fix up formatting problems with right-to-left languages in the calendar display.</dd> 
<dt><b>'z'</b></dt> 
<dd>has the effect of setting the system variable <b>$TerminalHyperlinks</b> to 1. See the documentation of this variable in the section &quot;SYSTEM VARIABLES&quot;</dd> 
<dt><b>'c'</b></dt> 
<dd>causes <b>Remind</b> to use VT100 escape sequences to approximate SPECIAL COLOR reminders. Note that this flag is kept for backwards-compatibility; you should use the <b>-@</b><i>[n][,m][,b]</i> command-line option instead.</dd>
</dl>
<p>In a UTF-8 locale, <b>Remind</b> will use &quot;left-to-right marks&quot; when creating a calendar with the <b>-c</b> option. Some terminals don't handle this correctly and garble the rendering of the calendar; see the documentation of <b>$SuppressLRM</b> in the section &quot;SYSTEM VARIABLES&quot; for a workaround.</p> <dl> 
<dt><b>-@[<i>n</i>][,<i>m</i>][,<i>b</i>]</b></dt> 
<dd>Tells <b>Remind</b> to approximate SPECIAL COLOR and SHADE reminders using VT100 escape sequences. The approximation is (of necessity) very coarse, because the VT100 only has eight different color sequences, each with one of two brightnesses. A color component greater than 64 is considered &quot;on&quot;, and if any of the three color components is greater than 128, the color is considered &quot;bright&quot;.</dd>
</dl> <p>If you supply the optional numeric parameters, the have the following meanings: <i>n</i>=0 tells <b>Remind</b> to use the standard 16 VT100 colors. <i>n</i>=1 tells it to use an extended 256-color palette supported by many terminal emulators such as xterm. And <i>n</i>=2 tells it to use escape sequences that support true 24-bit colors, again supported by many terminal emulators such as xterm.</p>
<p>If the optional <i>m</i> parameter is supplied following a comma, then <i>m</i>=0 tells <b>Remind</b> that the terminal background is dark, and <b>Remind</b> will brighten up dark colors to make them visible. If <i>m</i>=1, then <b>Remind</b> assumes the terminal background is light and it will darken bright colors to make them visible. If <i>m</i> is specified as 2, then <b>Remind</b> does not perform any adjustments, and some reminders may be hard or impossible to see if the color is too close to the terminal background color. If you supply the letter <b>t</b> rather than a number, then <b>Remind</b> attempts to guess the background color of the terminal, <i>even if</i> stdout is not a terminal.</p>
<p>On startup, if the standard output is a terminal, <b>Remind</b> attempts to determine if the terminal background is dark or light by sending a special escape sequence to determine the background color. The <i>m</i> parameter can override this check (or force it if <i>m</i> is given as <b>t</b>.)</p>
<p>If the optional <i>b</i> parameter is supplied following a comma, then <i>b=0</i> tells <b>Remind</b> to ignore SPECIAL SHADE reminders (the default) and <i>b=1</i> tells <b>Remind</b> to respect SPECIAL SHADE reminders by emitting VT100 escape codes to color the background of the calendar cell. Note that SHADE does not work well unless you are using the extended 256-color palette (<i>n</i>=1) or the true 24-bit colors (<i>n</i>=2). Note that for calendar cells that are shaded, the clamping mechanism described earlier for <i>m=0</i> or <i>m=1</i> is skipped; it is assumed that if you set <i>both</i> the foreground color of a reminder and the background color of a cell, then you know what you are doing.</p> <dl> 
<dt><b>-w<i>col</i>[,<i>pad</i>[,<i>spc</i>[,<i>spc2</i>]]]]</b></dt> 
<dd>The <b>-w</b> option specifies the output width, padding and spacing of the formatted calendar output. <i>Col</i> specifies the number of columns in the output device. If <i>col</i> is not specified, or is specified as 0, it defaults to the larger of 71 or the actual width of your terminal, or to 80 if standard output is not a terminal. If <i>col</i> is specified as the letter <b>t</b>, then <b>Remind</b> attempts to get the width of the <b>/dev/tty</b> terminal device. This is useful, for example, if you pipe calendar output into <b>less</b>; even though standard output is a pipe, you want the calendar to be sized correctly for your terminal window:</dd>
</dl> 
<pre>        remind -c -wt .reminders | less</pre>  <p>Note that the value of <i>col</i> is also used to set the system variable $FormWidth, which is initialized to <i>col</i> - 8. See &quot;SYSTEM VARIABLES&quot; for details.</p>

<p><i>Pad</i> specifies how many lines to use to &quot;pad&quot; empty calendar boxes. This defaults to 5. If you have many reminders on certain days that make your calendar too large to fit on a page, you can try reducing <i>pad</i> to make the empty boxes smaller. <i>Spc</i> specifies how many blank lines to leave between the day number and the first reminder entry. It defaults to 1. <i>spc2</i> may be 0 or 1 and it specifies whether or not blank lines should be printed in between reminders on the same day. The default is 1, which causes the blank lines to be printed.</p>
<p>Any of <i>col</i>, <i>pad</i> or <i>spc</i> can be omitted, providing you provide the correct number of commas. Don't use any spaces in the option.</p> <dl> 
<dt><b>-s[<b>a</b>]<i>n</i></b></dt> 
<dd>The <b>-s</b> option is very similar to the <b>-c</b> option, except that the output calendar is not formatted. It is listed in a &quot;simple format&quot; that can be used as input for more sophisticated calendar-drawing programs. If <i>n</i> starts with &quot;+&quot;, then it is interpreted as a number of weeks. This option also implicitly enables the <b>-o</b> option. <p>If you immediately follow the <b>s</b> with the letter <b>a</b>, then <b>Remind</b> displays reminders on the calendar on the day they actually occur <i>as well as</i> on any preceding days specified by the reminder's <i>delta</i>.</p> </dd> 
<dt><b>-p[<b>a</b>][<b>p</b>][<b>p</b>][<b>q</b>][+]<i>n</i></b></dt> 
<dd>The <b>-p</b> option is very similar to the <b>-s</b> option, except that the output contains additional information for use by a back-end such as the <b>Rem2PS</b> program, which creates a PostScript calendar, and various other back-end programs. If <i>n</i> starts with &quot;+&quot;, then it specifies a number of weeks rather than a number of months, and back-ends are expected to produce weekly calendars. Note that not all back-ends support weekly calendars; currently, only <b>rem2pdf</b> and <b>rem2html</b> do. Specifying a weekly calendar implicitly enables the pure JSON interchange format, similar to <b>-ppp</b>.</dd>
</dl> <p>The format of the <b>-p</b> output is described in the <b>rem2ps(1)</b> man page. If you immediately follow the <b>p</b> with the letter <b>a</b>, then <b>Remind</b> displays reminders on the calendar on the day they actually occur <i>as well as</i> on any preceding days specified by the reminder's <i>delta</i>. If you follow the <b>p</b> with another <b>p</b>, then <b>Remind</b> uses a more comprehensive JSON-based format rather than the &quot;simple calendar&quot; format. This format is also documented in the <b>rem2ps(1)</b> man page. Finally, if you use three p's, as in <b>-ppp</b>, then <b>Remind</b> uses a pure JSON format, again documented in <b>rem2ps(1)</b>. If you include a <b>q</b> letter with this option, then the usual calendar-mode substitution filter is disabled and the %&quot;...%&quot; sequences are preserved in the output.</p>
<p>Note that to pass INFO strings to a back-end, you must use <b>-pp</b> or <b>-ppp</b>. The simpler <b>-p</b> format is not capable of transmitting the INFO strings to the back-end.</p>
<p>The <b>-p</b>, <b>-pp</b> and <b>-ppp</b> options implicitly enable the <b>-o</b> option.</p>
<p>Note that the <b>-pp</b> or <b>-ppp</b> options also enable the <b>-l</b> option.</p> <dl> 
<dt><b>-l</b></dt> 
<dd>If you use the -l option in conjunction with the -p option, then <b>Remind</b> outputs additional information for back-end programs such as <b>rem2ps</b>. This additional information lets the back-end programs correlate a reminder with the source file and line number that produced it.</dd> 
<dt><b>-m</b></dt> 
<dd>The <b>-m</b> option causes the <b>-c</b> or <b>-p</b> options to produce a calendar whose first column is Monday rather than Sunday. (This conforms to the international standard.)</dd> 
<dt><b>-v</b></dt> 
<dd>The <b>-v</b> option makes the output of <b>Remind</b> slightly more verbose. Currently, this causes <b>Remind</b> to echo a bad line in case of an error, and to print a security message if a script tests the $RunOff system variable.</dd> 
<dt><b>-o</b></dt> 
<dd>The <b>-o</b> option causes <b>Remind</b> to ignore all <b>ONCE</b> directives. Note that <b>ONCE</b> is also ignored if any of the <b>-c</b>, <b>-n</b>, <b>-p</b>, or <b>-s</b> options is used, if a repetition factor <b>*n</b> is used, or if a date other than today's date is specified on the command-line.</dd> 
<dt><b>-t</b></dt> 
<dd>The <b>-t</b> option causes <b>Remind</b> to trigger all non-expired reminders, regardless of the <i>delta</i> supplied for each reminder.</dd> 
<dt><b>-t<i>n</i></b></dt> 
<dd>If you supply a number <i>n</i> after the <b>-t</b> option, then <b>Remind</b> pretends that every <b>REM</b> command has a delta of ++<i>n</i>, regardless of any existing delta.</dd> 
<dt><b>-tz</b></dt> 
<dd>If you supply the letter <b>z</b> after the <b>-t</b> option, then <b>Remind</b> sets all REM statements' deltas to zero, regardless of the value supplied in the REM statement itself. In effect, this disables all deltas of the form <b>+</b><i>n</i> and <b>++</b><i>n</i>.</dd> 
<dt><b>-tt[<i>n</i>]</b></dt> 
<dd>The <b>-tt</b> option causes <b>Remind</b> to assume a default delta of <i>n</i> minutes for all timed reminders. If <b>-tt</b> is given with no <i>n</i>, a default delta of 5 minutes is used.</dd> 
<dt><b>-h</b></dt> 
<dd>The <b>-h</b> option (&quot;hush...&quot;) suppresses certain warning and information messages. In particular, if no reminders are triggered, this mode produces no output.</dd> 
<dt><b>-a</b></dt> 
<dd>The <b>-a</b> option causes <b>Remind</b> not to immediately trigger timed reminders that trigger on the current day. It also causes <b>Remind</b> not to place timed reminders in a calendar. If you supply two or more <b>-a</b> options, then <b>Remind</b> <i>will</i> trigger timed reminders that are in the future, but will not trigger timed reminders whose time has passed. (Regardless of how many <b>-a</b> options you supply, <b>Remind</b> will not include timed reminders in the calendar if at least one <b>-a</b> option is used.)  </dd> 
<dt><b>-q</b></dt> 
<dd>The <b>-q</b> option causes <b>Remind</b> not to queue timed reminders for later execution.</dd> 
<dt><b>-f</b></dt> 
<dd>The <b>-f</b> option causes <b>Remind</b> to remain in the foreground when processing queued reminders, rather than forking off a background process to handle them.</dd> 
<dt><b>-e</b></dt> 
<dd>The <b>-e</b> option diverts error messages (normally sent to the standard error stream) to the standard output stream.</dd> 
<dt><b>-d<i>chars</i></b></dt> 
<dd>The <b>-d</b> option enables certain debugging modes. The <i>chars</i> specify which modes to enable:</dd>
</dl> <dl> 
<dt><b>e</b></dt> 
<dd>Echo all input lines</dd> 
<dt><b>x</b></dt> 
<dd>Trace all expression evaluation</dd> 
<dt><b>t</b></dt> 
<dd>Display all trigger date computation</dd> 
<dt><b>v</b></dt> 
<dd>Dump the variable table after execution of the reminder script</dd> 
<dt><b>l</b></dt> 
<dd>Echo lines when displaying error messages</dd> 
<dt><b>f</b></dt> 
<dd>Trace the reading of reminder files</dd> 
<dt><b>p</b></dt> 
<dd>Issue warnings if a POP-OMIT-CONTEXT, POP-VARS or POP-FUNCS matches a corresponding PUSH that is in a different file.</dd> 
<dt><b>s</b></dt> 
<dd>Trace expression parsing and display the internal expression node tree. This is unlikely to be useful unless you are working on <b>Remind</b>'s expression evaluation engine.</dd> 
<dt><b>h</b></dt> 
<dd>Dump hash-table statistics on exit.</dd> 
<dt><b>u</b></dt> 
<dd>When <b>Remind</b> exits, print a list of variables that were SET, but not subsequently used.</dd>
</dl> <p>Note that the <b>u</b> debugging flag may produce spurious warnings. For example, this sequence of commands:</p>

<pre>        DEBUG +u
        SET a 1
        IFTRIG Wed
                MSG a = [a]
        ENDIF</pre>
<p>will issue a warning about <b>a</b> being unused unless it is run on a Wednesday.</p> <dl> 
<dt><b>n</b></dt> 
<dd>Print debugging information about why <b>Remind</b> considers an expression to be &quot;non-constant&quot;</dd> 
<dt><b>q</b></dt> 
<dd>Output a TRANSLATE command each time the <b>_()</b> built-in function is called or the <b>%(...)</b> substitution sequence is encountered.</dd>
</dl> <dl> 
<dt><b>-g</b>[<b>a|d</b>[<b>a|d</b>[<b>a|d</b>[<b>a|d</b>]]]]</dt> 
<dd>Normally, reminders are issued in the order in which they are encountered in the reminder script. The <b>-g</b> option cause <b>Remind</b> to sort reminders by date and time prior to issuing them. The optional <b>a</b> and <b>d</b> characters specify the sort order (ascending or descending) for the date, time and priority fields. See the section &quot;SORTING REMINDERS&quot; for more information. <p>Note that <b>-g</b> is <i>ignored</i> if you use the <b>-n</b> option.</p> </dd> 
<dt><b>-b</b>[<i>n</i>]</dt> 
<dd>Set the time format for the calendar and simple-calendar outputs. <i>N</i> can range from 0 to 2, with the default 0. A value of 0 causes times to be inserted in 12-hour (am/pm) format. 1 causes times to be inserted in 24-hour format, and 2 inhibits the automatic insertion of times in the calendar output.</dd> 
<dt><b>-x</b>[<i>n</i>]</dt> 
<dd>Sets the iteration limit for the <b>SATISFY</b> clause of a <b>REM</b> command. Defaults to 10000.</dd> 
<dt><b>-k</b><i>cmd</i></dt> 
<dd>Instead of simply printing <b>MSG</b>-type reminders, this causes them to be passed to the specific <i>cmd</i>. You must use '%s' where you want the body to appear, and may need to enclose this option in quotes. Note that all shell characters in the body of the reminder are escaped with a backslash, and the entire body of the reminder is passed as a single argument. Note that this option <b>overrides</b> the <b>-r</b> option and the <b>RUN OFF</b> command.</dd>
</dl>

<p>As an example, suppose you have an X Window program called <b>xmessage</b> that pops up a window and displays its invocation arguments. You could use:</p>
<pre>		remind '-kxmessage %s &amp;' ...</pre>
<p>to have all of your <b>MSG</b>-type reminders processed using xmessage.</p>
<p>A word of warning: It is very easy to spawn dozens of xmessage processes with the above technique. So be very careful. Because all shell and whitespace characters are escaped, the program you execute with the <b>-k</b> option must be prepared to handle the entire message as a single argument.</p>
<p>If you follow the <b>-k</b> option with a colon, then the command is applied only to queued timed reminders. Normal reminders are handled as usual. In the above example, if you want normal reminders to simply be displayed as usual, but queued reminders to be sent to notify-send, you could use:</p>

<pre>		remind '-k:notify-send %s &amp;' ...</pre>
<p>You use both <b>-k</b><i>cmd1</i> and <b>-k:</b><i>cmd2</i> to use different commands for queued versus non-queued reminders.</p> <dl> 
<dt><b>-z</b>[<i>n</i>] Runs <b>Remind</b> in &quot;daemon mode&quot;. If <i>n</i></dt> 
<dd>is supplied, it specifies how often (in minutes) <b>Remind</b> should wake up to check if the reminder script has been changed. <i>N</i> defaults to 1, and can range from 1 to 60. Note that the use of the <b>-z</b> option also enables the <b>-f</b> option.</dd>
</dl>

<p>If <b>Remind</b> is compiled on a system that supports <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), then if the reminder script supplied on the command-line is actually a directory, <b>Remind</b> additionally checks if all files within that directory have been modified since startup.</p><p>If you supply the option <b>-zj</b>, <b>Remind</b> runs in a special mode called <b>server mode</b>. This is documented in the tkremind man page; see tkremind(1). The older server mode option <b>-z0</b> still works, but is deprecated; it uses an ad-hoc method to communicate with the client rather than using JSON to communicate with the client.</p> <dl> 
<dt><b>-u</b><i>name</i></dt> 
<dd>Runs <b>Remind</b> with the uid and gid of the user specified by <i>name</i>. The option changes the uid and gid as described, and sets the environment variables HOME, SHELL and USER to the home directory, shell, and user name, respectively, of the specified user. LOGNAME is also set to the specified user name. This option is meant for use in shell scripts that mail reminders to all users. Note that as of <b>Remind</b> 3.00.17, using <b>-u</b> implies <b>-r</b> -- the RUN directive and shell() functions are disabled. However, if you prefix <i>name</i> with a <b>+</b>-sign, then RUN and shell() are <i>not</i> disabled. That is, <b>-uwhatever</b> switches the user to <b>whatever</b> and disables RUN, whereas <b>-u+whatever</b> switches the user to <b>whatever</b> but leaves RUN enabled.</dd>
</dl>

<p>Non-root users can also use the <b>-u</b> option. However, in this case, it only changes the environment variables as described above. It does not change the effective uid or gid.</p>
<dl> 
<dt><b>-+</b><i>username</i></dt> 
<dd>Causes <b>Remind</b> to trust files owned by the user <i>username</i>. Normally, if <b>Remind</b> reads a file that you do not own, it disables RUN and the shell() function. This option causes it to also trust files owned by <i>username</i>. You can supply multiple <b>-+</b> options to trust multiple users, up to a limit of 20 trusted users.</dd> 
<dt><b>-y</b></dt> 
<dd>Causes <b>Remind</b> to synthesize a tag for any reminder that lacks a TAG clause.</dd> 
<dt><b>-i</b><i>var</i><b>=</b><i>expr</i></dt> 
<dd>Sets the value of the specified <i>var</i> to <i>expr</i>, and <b>preserves</b> <i>var</i>. <i>Expr</i> can be any valid <b>Remind</b> expression. See the section &quot;INITIALIZING VARIABLES ON THE COMMAND LINE&quot; for more details. If you omit the <b>=</b><i>expr</i> part, then <i>var</i> is initialized to 0. In other words, <b>-i</b><i>var</i> is exactly the same as <b>-i</b><i>var</i><b>=</b>0.</dd> 
<dt><b>-i</b><i>func</i>(<i>args</i>)=<i>definition</i></dt> 
<dd>Allows you to define a function on the command line.</dd>
</dl>
<p>If you supply a <i>date</i> on the command line, it must consist of [<i>day</i>] <i>month</i> [<i>year</i>], where <i>day</i> is the day of the month, <i>month</i> is at least the first three letters of the English name of the month, and <i>year</i> is a year (all 4 digits) from 1990 to about 2075. You can leave out the <i>day</i>, which then defaults to 1. If you leave out the year, then it defaults to the current year. You cannot leave out the <i>month</i>.</p>
<p>If you do supply a <i>date</i> on the command line, then <b>Remind</b> uses it, rather than the actual system date, as its notion of &quot;today.&quot; This lets you create calendars for future months, or test to see how your reminders will be triggered in the future. Similarly, you can supply a <i>time</i> to set <b>Remind</b>'s notion of &quot;now&quot; to a particular time. Supplying a <i>time</i> on the command line also implicitly enables the <b>-q</b> option and disables the <b>-z</b> option. The <i>time</i> may be specified in 24-hour format (e.g., 13:20) or common &quot;AM/PM&quot; format (1:20pm).</p>
<p>If you would rather specify the date more succinctly, you can supply it as YYYY-MM-DD or YYYY/MM/DD. You can even supply a date and time on the command line as one argument: YYYY-MM-DD@HH:MM.</p>
<p>You can also specify the date as a <i>trigger</i> by prefixing it with the at symbol, &quot;@&quot;. You might need to quote the argument. In this case, Remind evaluates everything after the &quot;@&quot; as a trigger and the resulting trigger date is used as the effective date. For example, if you want to see what reminders will trigger on the next Friday the 13th, you could use this:</p>

<pre>    remind .reminders '@13 SATISFY [$Tw == 5]'</pre>
<p>You can also specify the date directly <i>and</i> use an &quot;@&quot; trigger argument; in this case, Remind uses the specified date as the starting point for the trigger calculation. As an example:</p>

<pre>    remind .reminders 2026-07-01 '@13 SATISFY [$Tw == 5]'</pre>
<p>will set <b>Remind</b>'s notion of &quot;today&quot; to 2026-11-13 because that is the first Friday the 13th on or after 2026-07-01.</p>
<p>In addition, you can supply a <i>repeat</i> parameter, which has the form *<i>rep</i>. This causes <b>Remind</b> to be run <i>rep</i> times, with the date incrementing on each iteration. You may have to enclose the parameter in quotes to avoid shell expansion. See the subsection &quot;Repeated Execution&quot; in the section &quot;CALENDAR MODE&quot; for more information.</p>
 <h2>LONG OPTIONS</h2>
<p><b>Remind</b> supports the following long options, which <i>are</i> case-sensitive:</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>The <b>--version</b> option causes <b>Remind</b> to print its version number to standard output and then exit.</dd> 
<dt><b>--hide-completed-todos</b></dt> 
<dd>In Calendar Mode, <b>Remind</b> normally shows all TODOs. If you supply this option, the it will not show TODOs that have been marked as completed.</dd> 
<dt><b>--only-todos</b></dt> 
<dd>Only issue TODO-type reminders.</dd> 
<dt><b>--only-events</b></dt> 
<dd>Do not issue TODO-type reminders.</dd> 
<dt><b>--json</b></dt> 
<dd>In Agenda Mode, output JSON instead of the normal text-mode output. <b>--json</b> also disables sorting (the <b>-g</b> option) and disables queueing (the <b>-q</b> option). See the section &quot;AGENDA MODE JSON OUTPUT&quot; for more details. The <b>--json</b> option is ignored in Calendar Mode. Note that in JSON mode, the output from any <b>RUN</b>-type reminder that would normally appear on standard output is redirected to standard error instead; this is so that <b>RUN</b>-type reminders don't mess up the output and cause invalid JSON to be produced on standard output.</dd> 
<dt><b>--print-errs</b></dt> 
<dd>The <b>--print-errs</b> option causes <b>Remind</b> to print all possible error messages to standard output and then exit. The messages are printed in a format suitable for the first argument of a TRANSLATE command. If you TRANSLATE the error messages, then <b>Remind</b> will use the translated versions when outputting error and warning messages. See also TRANSLATE GENERATE in the section &quot;THE TRANSLATION TABLE&quot;.</dd>
</dl> <p>Note that if an untranslated message contains printf-style formatting sequences like &quot;%s&quot; or &quot;%d&quot;, then the translated message <i>must</i> contain the same sequences in the same order, or <b>Remind</b> will ignore it and use the original untranslated message.</p> <dl> 
<dt><b>--print-config-cmd</b></dt> 
<dd>This option causes <b>Remind</b> to print the exact <b>./configure</b> command that was used when <b>Remind</b> was built. You can use this to build a new version of <b>Remind</b> using the same configuration as an existing one by running:</dd>
</dl> 
<pre>        eval `remind --print-config-cmd`</pre>
<p>from the top-level <b>Remind</b> source directory. (However, it's safer to simply run <b>remind --print-config-cmd</b> and then type in the command once you've verified that it looks OK.)</p> 
<dl> 
<dt><b>--print-tokens</b></dt> 
<dd>The <b>--print-tokens</b> option causes <b>Remind</b> to print the tokens used by the parser, built-in function names, and system variable names to standard output and then exit. This output is designed to make it easy to create a syntax-highlighting file for various text editors. The output can be modified by hand or by a script into a syntax-highlighting file with relative ease.</dd> 
<dt><b>--max-execution-time=<i>n</i></b></dt> 
<dd>Limit the total execution time (as measured by the wall clock) to <i>n</i> seconds. This is useful if <b>Remind</b> is invoked on potentially-untrustworthy files that could attempt to use a lot of resources. Note that the limit <i>n</i> is approximate and <b>Remind</b> might execute for one or two more seconds before it is killed. If <i>n</i> is specified as zero, then no limit is applied, just as if the option had not been used at all.</dd>
</dl> <p>If a limit is applied, it applies only to the foreground run of <b>Remind</b>. If <b>Remind</b> finishes processing the script and then starts handling queued reminders, the time limit is reset to no limit.</p> <dl> 
<dt><b>--max-expr-complexity=<i>n</i></b></dt> 
<dd>Limit the total complexity of expression valuation for a given line in a script to <i>n</i> nodes. Roughly speaking, each function call, operator, constant, variable reference, etc corresponds to one expression node. By default, the limit is set to 10000000 (ten million). You can explicitly set it to zero if you don't want any limit to apply. The default limit of ten million should never be triggered by any sensible Remind script, however, and we don't recommend changing the limit.</dd> 
<dt><b>--test</b></dt> 
<dd>The <b>--test</b> long option is only for use by the acceptance tests run by &quot;make test&quot;. Do not use this option in production.</dd> 
<dt><b>--flush</b></dt> 
<dd>The <b>--flush</b> long option makes <b>Remind</b>'s standard output and standard error streams unbuffered. It is mostly used for testing and should probably not be used in production.</dd>
</dl> <h2>REMINDER FILES</h2>
<p><b>Remind</b> uses scripts to control its operation. You can use any text editor capable of creating plain-text files to create a <b>Remind</b> script. The commands inside a script can range from the very simple and almost immediately understandable:</p>

<pre>        REM Mar 31 MSG International Transgender Day of Visibility</pre>
<p>to the baroque and obscure:</p>

<pre>        REM [date(thisyear, 1, 1) + 180] ++5 OMIT \
        sat sun BEFORE MSG [ord(thisyear-1980)] payment due %b!</pre>
<p>A reminder file consists of commands, with one command per line. Several lines can be continued using the backslash character, as in the above example. In this case, all of the concatenated lines are treated as a single line by <b>Remind</b>. Note that if an error occurs, <b>Remind</b> reports the line number of the last line of a continued line.</p>
<p><b>Remind</b> ignores blank lines, and lines beginning with the '#' or ';' characters. You can use the semicolon as a comment character if you wish to pass a <b>Remind</b> script through the C pre-processor, which interprets the '#' character as the start of a pre-processing directive.</p>
<p>Note that <b>Remind</b> processes line continuations before anything else. For example:</p>

<pre>	# This is a comment \
	This line is part of the comment because of line continuation \
	and so on.
	REM MSG This line is not ignored (no \ above)</pre>
<p><b>Remind</b> is not case sensitive; you can generally use any mixture of upper- or lower-case for commands, parameters, invocation options, etc.</p> <h2>THE REM COMMAND</h2>
<p>The most powerful command in a <b>Remind</b> script is the <b>REM</b> command. This command is responsible for issuing reminders. Its syntax is:</p>

<p><b>REM</b> [<b>ONCE</b>] [<i>date_spec</i>] [<i>back</i>] [<i>delta</i>] [<i>repeat</i>] [<b>TODO</b>] [<b>MAX-OVERDUE</b> <i>n</i>] [<b>COMPLETE-THROUGH</b> <i>complete_date</i>] [<b>PRIORITY</b> <i>prio</i>] [<b>SKIP</b> | <b>BEFORE</b> | <b>AFTER</b>] [<b>OMIT</b> <i>omit_list</i>] [<b>ADDOMIT</b>] [<b>NOQUEUE</b>] [<b>OMITFUNC</b> <i>omit_function</i>] [<b>AT</b> <i>time</i> [<i>tdelta</i>] [<i>trepeat</i>]] [<b>SCHED</b> <i>sched_function</i>] [<b>WARN</b> <i>warn_function</i>] [<b>UNTIL</b> <i>expiry_date</i> | <b>THROUGH</b> <i>last_date</i>] [<b>SCANFROM</b> <i>scan_date</i> | <b>FROM</b> <i>start_date</i>] [<b>DURATION</b> <i>duration</i>] [<b>TAG</b> <i>tag</i>] [<b>TZ</b> <i>timezone</i>] [<b>INFO</b> &quot;<i>info_string</i>&quot;] <b>MSG</b> | <b>MSF</b> | <b>RUN</b> | <b>CAL</b> | <b>SATISFY</b> | <b>SPECIAL</b> <i>special</i> | <b>PS</b> | <b>PSFILE</b> <i>body</i></p>
<p>The parts of the <b>REM</b> command can be specified in any order, except that the <i>body</i> must come immediately after the <b>MSG</b>, <b>RUN</b>, <b>CAL</b>, <b>PS</b>, <b>PSFILE</b> or <b>SATISFY</b> keyword. The portion of the <b>REM</b> command before the <b>MSG</b>, <b>MSF</b> <b>RUN</b>, <b>CAL</b> or <b>SATISFY</b> clause is called a <i>trigger</i>.</p>
<p>In earlier versions of <b>Remind</b>, the <b>REM</b> token was optional providing that the remainder of the command cannot be mistaken for another <b>Remind</b> command. However, this use is deprecated and will now cause a warning to be issued. All of your reminder lines should be written to start with the REM command.</p>
<p><b>MSG, MSF, RUN, CAL, SPECIAL, PS and PSFILE</b></p>
<p>These keywords denote the <i>type</i> of the reminder. (<b>SATISFY</b> is more complicated and will be explained later.) A <b>MSG</b>-type reminder normally prints a message to the standard output, after passing the <i>body</i> through a special substitution filter, described in the section &quot;THE SUBSTITUTION FILTER.&quot; However, if you have used the <b>-k</b> command-line option, then <b>MSG</b>-type reminders are passed to the appropriate program. Note that the options <b>-c</b>, <b>-s</b>, <b>-p</b> and <b>-n</b> disable the <b>-k</b> option.</p>
<p>Earlier versions of <b>Remind</b> let you omit the reminder type, in which case it defaulted to <b>MSG</b>. However, this usage is deprecated and will cause a warning. Something like:</p>

<pre>	REM 6 January Dianne's Birthday</pre>
<p>will issue the warning &quot;Missing REM type; assuming MSG&quot;</p>

<p>The <b>MSF</b> keyword is almost the same as the <b>MSG</b> keyword, except that the reminder is formatted to fit into a paragraph-like format. Three system variables control the formatting of <b>MSF</b>-type reminders - they are <b>$FirstIndent</b>, <b>$SubsIndent</b> and <b>$FormWidth</b>. They are discussed in the section &quot;SYSTEM VARIABLES.&quot; The <b>MSF</b> keyword causes the spacing of your reminder to be altered - extra spaces are discarded, and two spaces are placed after periods and other characters, as specified by the system variables <b>$EndSent</b> and <b>$EndSentIg</b>. Note that if the body of the reminder includes newline characters (placed there with the %_ sequence), then the newlines are treated as the beginnings of new paragraphs, and the <b>$FirstIndent</b> indentation is used for the next line. You can use two consecutive newlines to have spaced paragraphs emitted from a single reminder body.</p>
<p>A <b>RUN</b>-type reminder also passes the <i>body</i> through the substitution filter, but then executes the result as a system command. A <b>CAL</b>-type reminder is used only to place entries in the calendar produced when <b>Remind</b> is run with the <b>-c</b>, <b>-s</b> or <b>-p</b> options. When <b>Remind</b> runs a command, it sets the command's standard input to come from /dev/null.</p>
<p>A <b>PS</b> or <b>PSFILE</b>-type reminder is used to pass PostScript code directly to the printer when producing PostScript calendars. This can be used to shade certain calendar entries (see the psshade() function), include graphics in the calendar, or almost any other purpose you can think of. You should not use these types of reminders unless you are an expert PostScript programmer. The <b>PS</b> and <b>PSFILE</b> reminders are ignored unless <b>Remind</b> is run with the <b>-p</b> option. See the section &quot;More about PostScript&quot; for more details.</p>
<p>A <b>SPECIAL</b>-type reminder is used to pass &quot;out-of-band&quot; information from <b>Remind</b> to a calendar-producing back-end. It should be followed by a word indicating the type of special data being passed. The type of a special reminder depends on the back-end. For the <b>Rem2PS</b> back-end, <b>SPECIAL PostScript</b> is equivalent to a <b>PS</b>-type reminder, and <b>SPECIAL PSFile</b> is equivalent to a <b>PSFILE</b>-type reminder. The body of a <b>SPECIAL</b> reminder is obviously dependent upon the back-end. A back-end <i>must</i> ignore a <b>SPECIAL</b> that it does not recognize.</p>
<p><b>DATE SPECIFICATIONS</b></p>
<p>A <i>date_spec</i> consists of zero to four parts. These parts are <i>day</i> (day of month), <i>month</i> (month name), <i>year</i> and <i>weekday.</i> <i>Month</i> and <i>weekday</i> are the English names of months and weekdays. At least the first three characters must be used. The following are examples of the various parts of a <i>date_spec:</i></p>
<dl> 
<dt><i>day:</i></dt> 
<dd>1, 22, 31, 14, 3</dd> 
<dt><i>month:</i></dt> 
<dd>JANUARY, feb, March, ApR, may, Aug</dd> 
<dt><i>year:</i></dt> 
<dd>1990, 1993, 2030. The year can range from 1990 to 2075.</dd> 
<dt><i>weekday:</i></dt> 
<dd>Monday, tue, Wed, THU, Friday, saturday, sundAy</dd>
</dl>
<p>Note that there can be several <i>weekday</i> components separated by spaces in a <i>date_spec.</i></p>
<p><b>INTERPRETATION OF DATE SPECIFICATIONS</b></p>
<p>The following examples show how date specifications are interpreted.</p>
<p>1. Null date specification - the reminder is triggered every day. The trigger date for a specific run is simply the current system date. For example:</p>

<pre>        REM MSG This is triggered every time Remind runs</pre>
<p>2. Only <i>day</i> present. The reminder is triggered on the specified day of each month. The trigger date for a particular run is the closest such day to the current system date. For example:</p>

<pre>	REM 1 MSG First of every month.
	REM 31 MSG 31st of every month that has 31 days.</pre>
<p>3. Only <i>month</i> present. The reminder is triggered every day of the specified month. Example:</p>

<pre>	REM Feb MSG Every day in February</pre>
<p>4. <i>day</i> and <i>month</i> present. Examples:</p>

<pre>	REM 6 Jan MSG Every 6th of January
	REM Feb 29 MSG Every 29th of February</pre>
<p>5. Only <i>year</i> present. Example:</p>

<pre>	REM 1991 MSG Every day in 1991</pre>
<p>6. <i>year</i> and <i>day</i> present. Examples:</p>

<pre>	REM 1 1990 MSG 1st of every month in 1990
	REM 1992 23 MSG 23rd of every month in 1992</pre>
<p>7. <i>year</i> and <i>month</i> present. Examples:</p>

<pre>	REM Feb 1991 MSG Every day in Feb 1991
	REM 1992 September MSG Every day in Sept 1992</pre>
<p>8. <i>year, month</i> and <i>day</i> present. Examples:</p>

<pre>	REM 8 Jan 1991 MSG 8th January 1991.
	REM 1992 March 9 MSG 9th March 1992.</pre>
<p>9. <i>weekday</i> only. Examples:</p>

<pre>	REM Sat MSG Every Saturday
	REM Mon Tue Wed Thu Fri MSG Every working day
	REM Monday Wednesday MSG Every Monday and Wednesday</pre>
<p>10. <i>weekday</i> and <i>day</i> present. Examples:</p>

<pre>	REM Sat 1 MSG First Saturday of every month
	REM Mon Tue Wed Thu Fri 15 \
		MSG 1st working day on or after 15th of every month</pre>
<p>11. <i>weekday</i> and <i>month</i> present. Examples:</p>

<pre>	REM Mon March MSG Every Monday in March
	REM Mon Tue Wed Thu Fri Feb MSG Every working day in February</pre>
<p>12. <i>weekday, month</i> and <i>day</i> present. Examples:</p>

<pre>	REM Mon 1 March MSG First Monday in March
	REM Sat Sun 15 July MSG First Sat or Sun on or after 15 July</pre>
<p>13. <i>weekday</i> and <i>year</i> present. Example:</p>

<pre>	REM Sat Sun 1991 MSG Every Saturday and Sunday in 1991</pre>
<p>14. <i>weekday, day</i> and <i>year</i> present. Examples:</p>

<pre>	REM Mon 15 1990 MSG 1st Mon after 15th of every month in 1990
	REM Mon Tue Wed Thu Fri 1 1990 \
		MSG 1st working day of every month in 1990</pre>
<p>15. <i>weekday, month</i> and <i>year</i> present. Example:</p>

<pre>	REM Mon Wed 1991 Feb MSG Every Mon and Wed in Feb 1991.</pre>
<p>16. <i>weekday, day, month</i> and <i>year</i> present. Example:</p>

<pre>	REM Mon Tue Wed Thu Fri 28 Oct 1990 \
		MSG 1st working day on or after 28 October 1990.</pre>
<p>Note that when both <i>weekday</i> and <i>day</i> are specified, <b>Remind</b> chooses the first date on or after the specified <i>day</i> that also satisfies the <i>weekday</i> constraint. It does this by picking the first date on or after the specified <i>day</i> that is listed in the list of <i>weekdays.</i> Thus, a reminder like:</p>

<pre>	REM Mon Tue 28 Oct 1990 MSG Hi</pre>
<p>would be issued only on Monday, 29 October, 1990. It would not be issued on Tuesday, 30 October, 1990, since the 29th is the first date to satisfy the <i>weekday</i> constraints.</p>
<p><b>SHORT-HAND DATE SPECIFICATIONS</b></p>
<p>In addition to spelling out the day, month and year separately, you can specify YYYY-MM-DD or YYYY/MM/DD. For example, the following statements are equivalent:</p>

<pre>	REM 5 June 2010 MSG Cool!
	REM 2010-06-05  MSG Cool!</pre>
<p>You can also specify a date and time as YYYY-MM-DD@HH:MM. These statements are equivalent:</p>

<pre>	REM 19 Dec 2010 AT 16:45 MSG Hi
	REM 2010-12-19@16:45 MSG Hi</pre>
<p>There's one subtlety with short-hand date specifications: The following statements are <i>not</i> equivalent:</p>

<pre>	REM 19 Dec 2010 AT 16:45 +60 MSG Hi
	REM 2010-12-19@16:45 +60 MSG Hi</pre>
<p>In the second statement, the &quot;+60&quot; is a <i>delta</i> that applies to the date rather than a <i>tdelta</i> that applies to the time. We recommend explicitly using the AT keyword with timed reminders.</p>
<p><b>THE REMIND ALGORITHM</b></p>
<p><b>Remind</b> uses the following algorithm to compute a trigger date: Starting from the current date, it examines each day, one at a time, until it finds a date that satisfies the date specification, or proves to itself that no such date exists. (Actually, <b>Remind</b> merely <i>behaves</i> as if it used this algorithm; it would be much too slow in practice. Internally, <b>Remind</b> uses much faster techniques to calculate a trigger date.) See DETAILS ABOUT TRIGGER COMPUTATION for more information.</p>
<p><b>BACKWARD SCANNING</b></p>
<p>Sometimes, it is necessary to specify a date as being a set amount of time before another date. For example, the last Monday in a given month is computed as the first Monday in the next month, minus 7 days. The <i>back</i> specification in the reminder is used in this case:</p>

<pre>	REM Mon 1 -7 MSG Last Monday of every month.</pre>
<p>A <i>back</i> is specified with one or two dashes followed by an integer. This causes <b>Remind</b> to move &quot;backwards&quot; from what would normally be the trigger date. The difference between --7 and -7 will be explained when the <b>OMIT</b> keyword is described.</p>
<p><b>ADVANCE WARNING</b></p>
<p>For some reminders, it is appropriate to receive advance warning of the event. For example, you may wish to be reminded of someone's birthday several days in advance. The <i>delta</i> portion of the <b>REM</b> command achieves this. It is specified as one or two &quot;+&quot; signs followed by a number <i>n</i>. Again, the difference between the &quot;+&quot; and &quot;++&quot; forms will be explained under the <b>OMIT</b> keyword. <b>Remind</b> will trigger the reminder on computed trigger date, as well as on each of the <i>n</i> days before the event. Here are some examples:</p>

<pre>	REM 6 Jan +5 MSG Remind me of birthday 5 days in advance.</pre>
<p>The above example would be triggered every 6th of January, as well as the 1st through 5th of January.</p>
<p><b>PERIODIC REMINDERS</b></p>
<p>We have already seen some built-in mechanisms for certain types of periodic reminders. For example, an event occurring every Wednesday could be specified as:</p>

<pre>	REM Wed MSG Event!</pre>
<p>However, events that do not repeat daily, weekly, monthly or yearly require another approach. The <i>repeat</i> component of the <b>REM</b> command fills this need. To use it, you must completely specify a date (year, month and day, and optionally weekday); this is the start date of the repetition period. The <i>repeat</i> component is an asterisk followed by a number specifying the repetition period in days.</p>
<p>For example, suppose you get paid every second Wednesday, and your last payday was Wednesday, 28 October, 1992. You can use:</p>

<pre>	REM 28 Oct 1992 *14 MSG Payday</pre>
<p>This issues the reminder every 14 days, starting from 28 Oct 1992. You can use <i>delta</i> and <i>back</i> with <i>repeat.</i> Note, however, that the <i>back</i> is used only to compute the starting date; thereafter, the reminder repeats with the specified period. Similarly, if you specify a weekday, it is used only to calculate the starting date, and does not affect the repetition period.</p>
<p><b>SCANFROM and<b> FROM</b></b></p>
<p>The <b>SCANFROM</b> and <b>FROM</b> keywords are for advanced <b>Remind</b> programmers only, and will be explained in the section &quot;DETAILS ABOUT TRIGGER COMPUTATION&quot; near the end of this manual. Note that <b>SCANFROM</b> is available only in versions of <b>Remind</b> from 03.00.04 up. <b>FROM</b> is available only from 03.01.00 and later.</p>
<p><b>PRIORITY</b></p>
<p>The <b>PRIORITY</b> keyword must be followed by a number from 0 to 9999. It is used in calendar mode and when sorting reminders. If two reminders have the same trigger date and time, then they are sorted by priority. If the <b>PRIORITY</b> keyword is not supplied, a default priority of 5000 is used. (This default can be changed by adjusting the system variable <b>$DefaultPrio</b>. See the section &quot;SYSTEM VARIABLES&quot; for more information.)</p>
<p><b>EXPIRY DATES</b></p>
<p>Some reminders should be issued periodically for a certain time, but then expire. For example, suppose you have a class every Friday, and that your last class is on 11 December 1992. You can use:</p>

<pre>	REM Fri UNTIL 11 Dec 1992 MSG Class today.</pre>
<p>Another example: Suppose you have jury duty from 30 November 1992 until 4 December 1992. The following reminder will issue the message every day of your jury duty, as well as 2 days ahead of time:</p>

<pre>	REM 1992-11-30 *1 +2 UNTIL 1992-12-04 MSG Jury duty</pre>
<p>Note that the <i>repeat</i> of *1 is necessary; without it, the reminder would be issued only on 30 November (and the two days preceding.)</p>
<p>As a special case, you can use the <b>THROUGH</b> keyword instead of *1 and <b>UNTIL</b>. The following two <b>REM</b> commands are equivalent:</p>

<pre>	REM 1992-11-30 *1 +2 UNTIL 1992-12-04 MSG Jury duty
	REM 1992-11-30 +2 THROUGH 1992-12-04 MSG Jury duty</pre>
<p>If you have an expiry date via the use of <b>THROUGH</b> or <b>UNTIL</b>, then <b>Remind</b> will <i>never</i> trigger the reminder after the expiry date. For example, if you have this:</p>

<pre>        OMIT 2021-01-08
        REM 2021-01-01 THROUGH 2021-01-08 AFTER MSG Test</pre>
<p>the reminder will not be triggered on 2021-01-08, and nor will it be triggered on 2021-01-09; even though the AFTER keyword would normally move the 8th's reminder to the 9th, the expiry date of 2021-01-08 overrides that.</p>
<p><b>THE ONCE KEYWORD</b></p>
<p>Sometimes, it is necessary to ensure that reminders are run only once on a given day. For example, compare the following two reminders:</p>

<pre>        REM Fri RUN do_backup
        REM Fri ONCE RUN do_backup</pre>
<p>The first will be run every time you invoke <b>Remind</b> on a Friday, whereas the second will be run only the first time you invoke <b>Remind</b> on a given Friday.</p>
<p>If you run <b>Remind</b> from your .login script, for example, and log in several times per day, the <i>do_backup</i> program in the first reminder will be run each time you log in. If, however, you use the <b>ONCE</b> keyword in the reminder, the <b>Remind</b> checks the last access date of the reminder script. If it is the same as the current date, <b>Remind</b> assumes that it has already been run, and will not issue reminders containing the <b>ONCE</b> keyword.</p>
<p>Note that if you view or edit your reminder script, the last access date will be updated, and the <b>ONCE</b> keyword will not operate properly. You can fix this by setting a timestamp file for <b>Remind</b> to track the last-run date; see the documentation of <b>$OnceFile</b> in the <b>SYSTEM VARIABLES</b> section. If you use standard input as your <b>Remind</b> input file, then you <i>must</i> use <b>$OnceFile</b> for the <b>ONCE</b> keyword to work properly.</p>
<p>If you start <b>Remind</b> with the <b>-o</b> option, then the <b>ONCE</b> keyword will be ignored and any <b>$OnceFile</b> will be ignored.</p>
<p><b>LOCALLY OMITTING WEEKDAYS</b></p>
<p>The <b>OMIT</b> portion of the <b>REM</b> command is used to &quot;omit&quot; certain days when counting the <i>delta</i> or <i>back</i>. It is specified using the keyword <b>OMIT</b> followed by a list of weekdays. Its action is best illustrated with examples:</p>

<pre>	REM 1 +1 OMIT Sat Sun MSG Important Event</pre>
<p>This reminder is normally triggered on the first of every month, as well as the day preceding it. However, if the first of the month falls on a Sunday or Monday, then the reminder is triggered starting from the previous Friday. This is because the <i>delta</i> of +1 does not count Saturday or Sunday when it counts backwards from the trigger date to determine how much advance warning to give.</p>
<p>Contrast this with the use of &quot;++1&quot; in the above command. In this case, the reminder is triggered on the first of each month, as well as the day preceding it. The omitted days are counted.</p>

<pre>	REM 1 -1 OMIT Sat Sun MSG Last working day of month</pre>
<p>Again, in the above example, the <i>back</i> of -1 normally causes the trigger date to be the last day of the month. However, because of the <b>OMIT</b> clause, if the first of the month falls on a Sunday or Monday, the trigger date is moved backwards past the weekend to Friday. (If you have globally omitted holidays, the reminder will be moved back past them, also. See &quot;The OMIT command&quot; for more details.)</p>
<p>By comparison, if we had used &quot;--1&quot;, the reminder would be triggered on the last day of the month, regardless of the <b>OMIT</b>.</p>
<p>If you locally omit weekdays but also have globally-omitted weekdays, then the list of omitted weekdays is the union of the two. Consider this example:</p>

<pre>        OMIT Sat Sun
        REM 15 OMIT Fri Sat MSG Whatever</pre>
<p>In the REM command, the effective list of omitted weekdays will be Friday, Saturday and Sunday.</p>
<p><b>COMPUTED LOCAL OMITS</b></p>
<p>The <b>OMITFUNC</b> phrase of the <b>REM</b> command allows you to supply a function that determines whether or not a date is omitted. Note that <b>OMITFUNC</b> must be given just the name of a user-defined function; it can't take an arbitrary expression or the name of a built-in function.</p>
<p>The function is passed a single parameter of type <b>DATE</b>, and must return a non-zero integer if the date is considered &quot;omitted&quot; and 0 otherwise. Here's an example:</p>

<pre>        FSET _third(x) (day(x) % 3) || \
                       (wkdaynum(x) == 0) || \
                       (wkdaynum(x) == 6)
        REM OMITFUNC _third AFTER MSG Working day divisible by 3</pre>
<p>In the example above, the reminder is triggered every Monday to Friday whose day-of-month number is divisible by three. Here's how it works:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>The <b>OMITFUNC _third</b> portion causes all days for which <b>_third(x)</b> returns non-zero to be considered &quot;omitted&quot;. This causes all days whose day-of-month number is <i>not</i> a multiple of three to be omitted. Note that _third also returns non-zero if the weekday is Sunday or Saturday.</dd> 
<dt><b>o</b></dt> 
<dd>The <b>AFTER</b> keyword causes the reminder to be moved after a block of omitted days.</dd>
</dl>
<p>The combination of OMITFUNC and AFTER keyword causes the reminder to be issued on all days whose day-of-month number is divisible by three, but not on Saturday or Sunday.</p>
<p>Note that if you use <b>OMITFUNC</b>, then a local <b>OMIT</b> is <i>ignored</i> as are <i>all global OMITs</i>. If you want to omit specific weekdays, your omit function will need to test for them specifically. If you want to take into account the global <b>OMIT</b> context, then your omit function will need to test for that explicitly (using the <b>isomitted()</b> function.)</p>
<p>Note that an incorrect <b>OMITFUNC</b> might cause all days to be considered omitted. For that reason, when <b>Remind</b> searches through omitted days, it terminates the search after the <b>SATISFY</b> iteration limit (command-line option <b>-x</b>.)</p>
<p><b>ADDING TRIGGER DATES TO THE OMIT CONTEXT</b></p>
<p>If the <b>ADDOMIT</b> keyword appears in a <b>REM</b> command, then the trigger date (if one could be calculated) is automatically added to the list of global OMITs.</p>
<p>The command:</p>

<pre>        REM ... whatever ... ADDOMIT MSG Foo</pre>
<p>is identical in behavior to the sequence:</p>

<pre>        REM ... whatever ... SATISFY 1
        IF trigvalid()
            OMIT [trigdate()] MSG Foo
        ENDIF</pre>
<p><b>TIMED REMINDERS</b></p>
<p>Timed reminders are those that have an <b>AT</b> keyword followed by a <i>time</i> and optional <i>tdelta</i> and <i>trepeat</i>. The <i>time</i> may be specified in 24-hour format, with 0:00 representing midnight, 12:00 representing noon, and 23:59 representing one minute to midnight. Alternatively, it may be specified in common &quot;AM/PM&quot; format; in this case, the hour must range from 1 to 12. 12:00am represents midnight, 12:00pm represents noon, and 11:59pm represents one minute to midnight. The &quot;am&quot; and &quot;pm&quot; portions are case-insensitive and the &quot;m&quot; is optional.</p>
<p>You can use either a colon or a period to separate the hours from the minutes. That is, 13:39 and 13.39 are equivalent.</p>
<p><b>Remind</b> treats timed reminders specially. If the trigger date for a timed reminder is the same as the current system date, the reminder is queued for later activation. When <b>Remind</b> has finished processing the reminder file, it puts itself in the background, and activates timed reminders when the system time reaches the specified time. Note that if you use the <b>NOQUEUE</b> modifier in the <b>REM</b> command, then this queuing and background activation is <i>not</i> performed. <b>NOQUEUE</b> is useful if you want a time to be associated with a reminder (e.g., in the calendar) but are not interested in a popup reminder happening at the specified time.</p>

<p>If you use a very large <i>tdelta</i>, then <b>Remind</b> will queue future-dated reminders whose <i>tdelta</i> and optional <i>trep</i> would cause them to be issued today.</p>
<p>However, if you use the SCHED keyword, then any <i>tdelta</i> is <i>ignored</i> and you cannot force the reminder to be queued earlier than the actual trigger date.</p>
<p>For example, the following reminder, triggered every working day, will emit a message telling you to leave at 5:00pm:</p>

<pre>	REM Mon Tue Wed Thu Fri AT 17:00 MSG Time to leave!</pre>
<p>The following reminder will be triggered on Thursdays and Fridays, but will only be queued on Fridays:</p>

<pre>	REM Fri ++1 AT 1:00PM MSG Lunch at 1pm Friday.</pre>
<p>The <i>tdelta</i> and <i>trepeat</i> have the same form as a <i>repeat</i> and <i>delta</i>, but are specified in minutes. For example, this reminder will be triggered at 12:00pm as well as 45 minutes before:</p>

<pre>	REM AT 12:00 +45 MSG Example</pre>
<p>The following will be issued starting at 10:45, every half hour until 11:45, and again at noon.</p>

<pre>	REM AT 12:00 +75 *30 MSG Example2</pre>
<p>The &quot;+75&quot; means that the reminder is issued starting 75 minutes before noon; in other words, at 10:45. The *30 specifies that the reminder is subsequently to be issued every 30 minutes. Note that the reminder is always issued at the specified time, even if the <i>tdelta</i> is not a multiple of the <i>trepeat</i>. So the above example is issued at 10:45am, 11:15am, 11:45am, and 12:00pm. Note that in the time specification, there is no distinction between the &quot;+&quot; and &quot;++&quot; forms of <i>tdelta</i>.</p>
<p>Normally, <b>Remind</b> will issue timed reminders as it processes the reminder script, as well as queuing them for later. If you do not want <b>Remind</b> to issue the reminders when processing the script, but only to queue them for later, use the <b>-a</b> command-line option. If you do not want reminders to be queued for later, use the <b>-q</b> command-line option.</p>
<p>Normally, <b>Remind</b> forks a background process to handle queued reminders. If you want <b>Remind</b> to remain in the foreground, use the <b>-f</b> command-line option. This is useful, for example, in .xinitrc scripts, where you can use the command:</p>

<pre>	remind -fa myreminders &amp;</pre>
<p>This ensures that when you exit X-Windows, the <b>Remind</b> process is killed.</p>
<p><b>WARNING ABOUT TIMED REMINDERS</b></p>
<p>Note: If you use user-defined functions or variables (described later) in the bodies of timed reminders, then when the timed reminders are activated, the variables and functions have the definitions that were in effect at the end of the reminder script. These definitions may <i>not</i> necessarily be those that were in effect at the time the reminder was queued. In addition, the OMIT context is whatever was in effect at the end of the reminder script, which may not necessarily be the same as when the <b>REM</b> command was first processed.</p>
<p><b>THE SCHED AND WARN KEYWORDS</b></p>
<p>The <b>SCHED</b> keyword allows more precise control over the triggering of timed reminders, and the <b>WARN</b> keyword allows precise control over the advance triggering of all types of reminders. However, discussion must be deferred until after expressions and user-defined functions are explained. See the subsection &quot;PRECISE SCHEDULING&quot; further on.</p>
<p><b>TAG, INFO AND DURATION</b></p>
<p>The <b>TAG</b> keyword lets you &quot;tag&quot; certain reminders. This facility is used by certain back-ends or systems built around <b>Remind</b>, such as <b>TkRemind</b>. These back-ends have specific rules about tags; see their documentation for details.</p>
<p>The <b>TAG</b> keyword is followed by a tag consisting of up to 48 characters. You can have as many TAG clauses as you like in a given REM statement. A tag can contain any character except for whitespace and a comma.</p>
<p>If you supply the <b>-y</b> option to <b>Remind</b>, then any reminder that lacks a <b>TAG</b> will have one synthesized. The synthesized tag consists of the characters &quot;__syn__&quot; followed by the hexadecimal representation of the MD5 sum of the REM command line. This lets you give a more-or-less unique identifier to each distinct REM command.</p>
<p>The <b>INFO</b> keyword is similar to <b>TAG</b> but is intended to convey metadata about an event, such as its location. Back-ends will have their own rules about which <i>info_string</i>s they recognize, and must ignore <i>info_string</i>s they don't recognize. Note that <b>INFO</b> must be followed by a quoted string; you can include newlines in the string by supplying them as &quot;\n&quot;.</p>
<p>An INFO string <i>must</i> be of the form &quot;Header: Value&quot;. The header can consist of any printable character, but cannot contain whitespace. The value can consist of any characters you like. Space may not appear before the colon, but can appear afterwards; such space is not considered to be part of the value. If there is more than one INFO string for a given reminder, there cannot be any duplicate headers. Case is ignored when determining if a header is a duplicate of an existing one.</p>
<p>For example, a hypothetical back-end might let you set the location and description of a reminder like this:</p>

<pre>        REM 26 Feb 2025 INFO &quot;Location: Boardroom #2&quot; \
                        INFO &quot;Description: Go over latest pull requests&quot; \
                        MSG Engineering meeting</pre>
<p>While back-ends can choose which INFO strings to support, all back-ends should endeavor to support three standard ones: <b>Location:</b>, <b>Description:</b> and <b>Url:</b>. TkRemind supports all three of these, turning reminders with a <b>Url:</b> INFO string into hyper-links, and popping up information windows for the <b>Location:</b> and <b>Description:</b> INFO strings. <b>Location:</b> and <b>Url:</b> are self-explanatory; <b>Description:</b> is meant for a longer, more in-depth description of the reminder than the summary that is normally displayed.</p>
<p>The <b>DURATION</b> keyword makes sense only for timed reminders; it specifies the duration of an event. For example, if you have a 90-minute meeting starting at 1:00pm, you could use any of the following:</p>

<pre>        REM 5 March 2021 AT 13:00 DURATION 1:30 MSG Meeting
        REM 5 March 2021 AT 13:00 DURATION 90 MSG Meeting
        REM 5 March 2021 AT 1:00pm DURATION 1:30 MSG Meeting
        REM 5 March 2021 AT 1:00pm DURATION 90 MSG Meeting</pre>
<p>For long-duration reminders, it is convenient to use expressions to simplify writing the DURATION. For example, if you are away from 20 Feb 2023 through 23 Feb 2023 (a total of 4 days) you could write:</p>

<pre>        REM 20 Feb AT 00:00 DURATION [4*24]:00 MSG away
        REM 20 Feb AT 00:00 DURATION [4*24*60] MSG away</pre>
<p>Note that <i>duration</i> is specified either as <i>hours</i>:<i>minutes</i> or just as <i>minutes</i> specified as an <i>integer</i>.</p>
<p>If you specify a duration of 00:00 or 0, then <b>Remind</b> behaves exactly as if no <b>DURATION</b> at all had been present. Although durations specified as <i>hours</i>:<i>minutes</i> look superficially like a time-of-day, they are not; the <i>hours</i> component is not limited to the range 00-23.</p>
 <h2>SYNTACTIC SUGAR FOR REM</h2>
<p>The REM command has syntactic sugar to let you express common reminders. The following pairs of reminders are equivalent:</p>

<pre>        REM First Monday April MSG Foo
        REM Mon 1 April        MSG Foo
        REM Second Monday May  MSG Bar
        REM Mon 8 May          MSG Bar
        REM Third Monday MSG Third Monday of every month
        REM Mon 15 MSG Third Monday of every month
        REM Fourth Sunday June 2025 MSG Fourth Sunday in June 2025
        REM Sun 22 June 2025 MSG Fourth Sunday in June 2025
        REM Last Monday MSG Last Monday of every month
        REM Mon 1 --7 MSG Last Monday of every month
        REM Last Monday April MSG Last Monday of every April
        REM Mon 1 May --7 MSG  Last Monday of every April
        REM Last Monday December 2025 MSG Last Monday of Dec 2025
        REM Monday 1 Jan 2026 --7 MSG Last Monday of Dec 2025</pre>
<p>Note that <b>Last</b> effectively adjusts the month and year, if necessary, to make the reminder trigger on the correct date.</p>
<p>The keyword <b>IN</b> is completely ignored, so you can write (for example):</p>

<pre>        REM Second Monday in May MSG foo
        REM Last Monday in December 2025 MSG Bar</pre>
<p>An alternate form of <i>back</i> makes writing reminders easier. The following groups of reminders are equivalent:</p>

<pre>        REM ~~1 MSG Last day of every month
        REM Lastday MSG  Last day of every month
        REM 1 --1 MSG Last day of every month
        REM May ~~1 MSG Last day of May
        REM Lastday May MSG Last day of May
        REM 1 June --1 MSG Last day of May
        REM Dec 2025 ~~1 MSG Last day of December 2025
        REM Lastday Dec 2025 MSG Last day of December 2025
        REM 1 Jan 2026 --1 MSG Last day of December 2025
        REM Apr ~1 OMIT SAT SUN MSG Last workday of April
        REM Lastworkday April OMIT SAT SUN MSG Last workday of April
        REM 1 May -1 OMIT SAT SUN MSG Last workday of April
        REM Apr ~~7 MSG Seventh-last day of April
        REM 1 May --7 MSG Seventh-last day of April
        REM Apr ~2 OMIT SAT SUN MSG Second-last workday of April
        REM 1 May -2 OMIT SAT SUN MSG Second-last workday of April</pre>
<p>As we see, &quot;Lastday&quot; is equivalent to ~~1 and &quot;Lastworkday&quot; to ~1.</p>
<p>Note that the First/Second/Third/Fourth/Last keywords and the ~ and ~~ form of <i>back</i> imply a value for the day of the month; as such, they cannot be combined with a day. Additionally, First/Second/Third/Fourth/Last must have at least one weekday name. The following are illegal:</p>

<pre>        REM First Monday 3 June MSG Huh?
        REM April 3 ~~1 MSG What?
        REM Second June MSG Where's the weekday???</pre> <h2>THE SUBSTITUTION FILTER</h2>
<p>Before being processed, the body of a <b>REM</b> command is passed through a substitution filter. The filter scans for sequences &quot;%x&quot; (where &quot;x&quot; is any letter and certain other characters) and performs substitutions as shown below. (All dates refer to the trigger date of the reminder.)</p>
<dl> 
<dt><b>%a</b></dt> 
<dd>is replaced with &quot;on <i>weekday, day month, year</i>&quot;</dd>
</dl>
<p>For example, consider the reminder:</p><p>REM 18 Oct 1990 +4 MSG Meeting with Bob %a.</p>
<p>On 16 October 1990, it would print &quot;Meeting with Bob on Thursday, 18 October, 1990.&quot;</p>
<p>On 17 October 1990, it would print &quot;Meeting with Bob tomorrow.&quot;</p>
<p>On 18 October 1990, it would print &quot;Meeting with Bob today.&quot;</p> <dl> 
<dt><b>%b</b></dt> 
<dd>is replaced with &quot;in <i>diff</i> day's time&quot; where <i>diff</i> is the <b>actual</b> number of days between the current date and the trigger date. (<b>OMITs</b> have no effect.)</dd>
</dl>
<p>For example, consider:</p><p>REM 18 Oct 1990 +4 MSG Meeting with Bob %b.</p>
<p>On 16 October 1990, it would print &quot;Meeting with Bob in 2 days' time.&quot;</p>
<p>On 17 October 1990, it would print &quot;Meeting with Bob tomorrow.&quot;</p>
<p>On 18 October 1990, it would print &quot;Meeting with Bob today.&quot;</p> <dl> 
<dt><b>%c</b></dt> 
<dd>is replaced with &quot;on <i>weekday</i>&quot;</dd>
</dl>
<p>Example: REM 18 Oct 1990 +4 MSG Meeting with Bob %c.</p><p>On 16 October 1990, it would print &quot;Meeting with Bob on Thursday.&quot;</p>
<p>On 17 October 1990, it would print &quot;Meeting with Bob tomorrow.&quot;</p>
<p>On 18 October 1990, it would print &quot;Meeting with Bob today.&quot;</p> <dl> 
<dt><b>%d</b></dt> 
<dd>is replaced with &quot;<i>day</i>&quot;, the day of the month.</dd> 
<dt><b>%e</b></dt> 
<dd>is replaced with &quot;on <i>dd-mm-yyyy</i>&quot;</dd> 
<dt><b>%f</b></dt> 
<dd>is replaced with &quot;on <i>mm-dd-yyyy</i>&quot;</dd> 
<dt><b>%g</b></dt> 
<dd>is replaced with &quot;on <i>weekday, day month</i>&quot;</dd> 
<dt><b>%h</b></dt> 
<dd>is replaced with &quot;on <i>dd-mm</i>&quot;</dd> 
<dt><b>%i</b></dt> 
<dd>is replaced with &quot;on <i>mm-dd</i>&quot;</dd> 
<dt><b>%j</b></dt> 
<dd>is replaced with &quot;on <i>weekday, month day-th, year</i>&quot; This form appends the characters &quot;st&quot;, &quot;nd&quot;, &quot;rd&quot; or &quot;th&quot; to the day of the month, as appropriate.</dd> 
<dt><b>%k</b></dt> 
<dd>is replaced with &quot;on <i>weekday, month day-th</i>&quot;</dd> 
<dt><b>%l</b></dt> 
<dd>is replaced with &quot;on <i>yyyy-mm-dd</i>&quot;</dd> 
<dt><b>%m</b></dt> 
<dd>is replaced with &quot;<i>month</i>&quot;, the name of the month.</dd> 
<dt><b>%n</b></dt> 
<dd>is replaced with the number (1 to 12) of the month.</dd> 
<dt><b>%o</b></dt> 
<dd>is replaced with &quot; (today)&quot; if and only if the current system date is the same as the date being used by <b>Remind</b> as the current date. Recall that you can specify a date for <b>Remind</b> to use on the command line. This substitution is not generally useful in a <b>REM</b> command, but is useful in a <b>BANNER</b> command. (See &quot;The BANNER Command.&quot;)</dd> 
<dt><b>%p</b></dt> 
<dd>is replaced with &quot;s&quot; if the <i>diff</i> between the current date and the trigger date is not 1. You can use this to construct reminders like:</dd>
</dl>
<p>REM 1 Jan +4 MSG %x day%p to go before New Year!</p>
<dl> 
<dt><b>%q</b></dt> 
<dd>is replaced with &quot;'s&quot; if the <i>diff</i> between the trigger date and the current date is 1. Otherwise, it is replaced with &quot;s'&quot; This can be used as follows:</dd>
</dl>
<p>REM 1 Jan +4 MSG New Year in %x day%q time!</p>
<dl> 
<dt><b>%r</b></dt> 
<dd>is replaced with the day of the month (01 to 31) padded with a leading zero if needed to pad to two digits.</dd> 
<dt><b>%s</b></dt> 
<dd>is replaced with &quot;st&quot;, &quot;nd&quot;, &quot;rd&quot; or &quot;th&quot; depending on the day of the month.</dd> 
<dt><b>%t</b></dt> 
<dd>is replaced with the number of the month (01 to 12) padded to two digits with a leading zero.</dd> 
<dt><b>%u</b></dt> 
<dd>is replaced with &quot;on <i>weekday, day-th month, year</i>&quot; This is similar to <b>%a</b> except that &quot;st&quot;, &quot;nd&quot;, &quot;rd&quot; or &quot;th&quot; is added to the <i>day</i> as appropriate.</dd> 
<dt><b>%v</b></dt> 
<dd>is replaced with &quot;on <i>weekday, day-th month</i>&quot;</dd> 
<dt><b>%w</b></dt> 
<dd>is replaced with &quot;<i>weekday</i>&quot;, the name of the day of the week.</dd> 
<dt><b>%x</b></dt> 
<dd>is replaced with the <i>diff</i> between the current date and the trigger date. The <i>diff</i> is defined as the actual number of days between these two dates; <b>OMITs</b> are not counted. (Strict date subtraction is performed.)</dd> 
<dt><b>%y</b></dt> 
<dd>is replaced with &quot;<i>year</i>&quot;, the year of the trigger date.</dd> 
<dt><b>%z</b></dt> 
<dd>is replaced with &quot;<i>yy</i>&quot;, the last two digits of the year.</dd> 
<dt><b>%(<i>any_text</i><b>)</b></b></dt> 
<dd>is replaced with the lookup of <i>any_text</i> in the translation table. It is the equivalent of [_(&quot;any_text&quot;)] but is more convenient to type.</dd> 
<dt><b>%&lt;<i>any_text</i><b>&gt;</b></b></dt> 
<dd>is replaced with the INFO value associated with the header <i>any_text</i> or the empty string if no such INFO value exists. It is the equivalent of [triginfo(&quot;any_text&quot;)] but is more convenient to type.</dd> 
<dt><b>%_</b></dt> 
<dd>(percent-underscore) is replaced with a newline. You can use this to achieve multi-line reminders. Note that calendar back-ends vary in how they handle multi-line reminders:</dd>
</dl> <dl> 
<dt><b>o</b></dt> 
<dd>Running <b>remind -c</b> preserves newlines in the terminal calendar output.</dd> 
<dt><b>o</b></dt> 
<dd><b>rem2pdf</b> preserves newlines if <b>remind</b> is invoked with the <b>-pp</b> or <b>-ppp</b> option.</dd> 
<dt><b>o</b></dt> 
<dd><b>rem2html</b> preserves newlines if <b>remind</b> is invoked with the <b>-pp</b> option.</dd> 
<dt><b>o</b></dt> 
<dd><b>tkremind</b> preserves newlines.</dd> 
<dt><b>o</b></dt> 
<dd><b>rem2ps</b> converts newlines to spaces. But <b>rem2ps</b> is deprecated; use <b>rem2pdf</b> instead.</dd> 
<dt><b>o</b></dt> 
<dd>The &quot;simple calendar&quot; formats (i.e., <b>remind</b>'s <b>-s</b>, <b>-n</b> and <b>-p</b> options) convert newlines to spaces.</dd>
</dl>
<p>All calendar back-ends collapse multiple spaces to a single space and multiple newlines to a single newline.</p> <dl> 
<dt><b>%1</b></dt> 
<dd>is replaced with &quot;now&quot;, &quot;<i>m</i> minutes from now&quot;, &quot;<i>m</i> minutes ago&quot;, &quot;<i>h</i> hours from now&quot;, &quot;<i>h</i> hours ago&quot;, &quot;<i>h</i> hours and <i>m</i> minutes from now&quot; or &quot;<i>h</i> hours and <i>m</i> minutes ago&quot;, as appropriate for a timed reminder. If the reminder is more than a day in the future, then the phrase will be prefixed by &quot;<i>d</i> days,&quot;. Note that unless you specify the <b>-a</b> option, timed reminders will be triggered like normal reminders, and thus a timed reminder that occurred earlier in the day may be triggered. This causes the need for the &quot;...ago&quot; forms.</dd> 
<dt><b>%2</b></dt> 
<dd>is replaced with &quot;at <i>hh</i>:<i>mm</i>am&quot; or &quot;..pm&quot; depending on the <b>AT</b> time of the reminder.</dd> 
<dt><b>%3</b></dt> 
<dd>is replaced with &quot;at <i>hh</i>:<i>mm</i>&quot; in 24-hour format.</dd> 
<dt><b>%4</b></dt> 
<dd>is replaced with &quot;<i>mm</i>&quot; where <i>mm</i> is the number of minutes between &quot;current&quot; and the trigger date and time specified by <b>AT</b>. If the <b>AT</b> time is earlier than the current time, then the result is negative.</dd> 
<dt><b>%5</b></dt> 
<dd>is replaced with &quot;<i>ma</i>&quot; where <i>ma</i> is the absolute value of the number produced by <b>%4</b>.</dd> 
<dt><b>%6</b></dt> 
<dd>is replaced with &quot;ago&quot; or &quot;from now&quot;, depending on the relationship between the <b>AT</b> time and the current time.</dd> 
<dt><b>%7</b></dt> 
<dd>is replaced with the number of hours between the <b>AT</b> time and the current time. It is always non-negative and always between 0 and 23. (That is, for events more than a day away, the days are not counted in <b>%7</b>.)</dd> 
<dt><b>%8</b></dt> 
<dd>is replaced with the number of minutes between the <b>AT</b> time and the current time, after the hours (<b>%7</b>) have been subtracted out. This is a number ranging from 0 to 59.</dd> 
<dt><b>%9</b></dt> 
<dd>is replaced with &quot;s&quot; if the value produced by <b>%8</b> is not 1.</dd> 
<dt><b>%0</b></dt> 
<dd>is replaced with &quot;s&quot; if the value produced by <b>%7</b> is not 1.</dd> 
<dt><b>%!</b></dt> 
<dd>is replaced with &quot;is&quot; if the current date and time is before the trigger date and the <b>AT</b> time, or &quot;was&quot; if it is after. The <b>%!</b> sequence may be used in a non-timed reminder, in which case only dates are compared.</dd> 
<dt><b>%?</b></dt> 
<dd>is replaced with &quot;are&quot; if the current date and time is before the trigger date and the <b>AT</b> time, or &quot;were&quot; if it is after. The <b>%?</b> sequence may be used in a non-timed reminder, in which case only dates are compared.</dd> 
<dt><b>%@</b></dt> 
<dd>is similar to <b>%2</b> but displays the current time.</dd> 
<dt><b>%#</b></dt> 
<dd>is similar to <b>%3</b> but displays the current time.</dd> 
<dt><b>%:</b></dt> 
<dd>is replaced with &quot; (done)&quot; for a TODO reminder whose trigger date is on or after its COMPLETE-THROUGH date. It is replaced with the empty string in any other situation. Note that because <b>Remind</b> does not display completed TODO reminders in Agenda Mode, this escape sequence is really only useful in Calendar Mode.</dd> 
<dt><b>%&quot;</b></dt> 
<dd>(percent-doublequote) is removed. This sequence is not used by the substitution filter, but is used to tell <b>Remind</b> which text to include in a calendar entry when the <b>-c</b>, <b>-s</b> or <b>-p</b> option is chosen. See &quot;CALENDAR MODE&quot;</dd>
</dl>
<p>Notes:</p>
<dl> 
<dt>o</dt> 
<dd><b>Remind</b> normally prints a blank line after each reminder; if the last character of the body is &quot;%&quot;, the blank line will not be printed. You can globally suppress the extra blank lines by setting <b>$AddBlankLines</b> to 0.</dd> 
<dt>o</dt> 
<dd>Substitutions a, b, c, e, f, g, h, i, j, k, l, u and v all are replaced with &quot;today&quot; if the current date equals the trigger date, or &quot;tomorrow&quot; if the trigger date is one day after the current date. Thus, they are <b>not</b> the same as substitutions built up from the simpler %w, %y, etc. sequences.</dd> 
<dt>o</dt> 
<dd>The a, c, e, f, g, h, i, j, k, l, u, v, 2, and 3 substitutions may be preceded by an asterisk (for example, <b>%*c</b>) which causes the word &quot;at&quot; or &quot;on&quot; that would normally be included in the output to be omitted.</dd> 
<dt>o</dt> 
<dd>The ! and ? substitutions may be preceded by an asterisk (<b>%*!</b> or <b>%*?</b>), in which case the comparison is made between the trigger date and realtoday() instead of today().</dd> 
<dt>o</dt> 
<dd>Any of the substitutions dealing with time (0 through 9) produce undefined results if used in a reminder that does not have an <b>AT</b> keyword. Also, if a reminder has a <i>delta</i> and may be triggered on several days, the time substitutions ignore the date. Thus, the <b>%1</b> substitution may report that a meeting is in 15 minutes, for example, even though it may only be in 2 days time, because a <i>delta</i> has triggered the reminder. It is recommended that you use the time substitutions only in timed reminders with no <i>delta</i> that are designed to be queued for timed activation.</dd> 
<dt>o</dt> 
<dd>Capital letters can be used in the substitution sequence, in which case the first character of the substituted string is capitalized (if it is normally a lower-case letter.)</dd> 
<dt>o</dt> 
<dd>All other characters following a &quot;%&quot; sign are simply copied. In particular, to get a &quot;%&quot; sign out, use &quot;%%&quot; in the body. To start the body of a reminder with a space, use &quot;% &quot;, since <b>Remind</b> normally scans for the first non-space character after a <b>MSG,</b> <b>CAL</b> or <b>RUN</b> token.</dd>
</dl> <h2>EVENTS AND TODOS</h2>
<p>The <b>REM</b> command is normally used to create an <i>EVENT</i>. This is something that happens at a certain time, possibly recurring, and happens no matter what action you take. Events include things like birthdays, holidays, meetings, etc... pretty much everything that occurs on a particular schedule. Once the date of an event has passed, <b>Remind</b> will no longer remind you about the event.</p>
<p>A <i>TODO</i> is different; it is a task that you have to complete by a specific date or date and time. If you don't explicitly mark a TODO as done, <b>Remind</b> will keep reminding you about it <i>even past</i> <i>the due date.</i>.</p>
<p>To mark a <b>REM</b> as a TODO, simply include the TODO keyword. For example:</p>

<pre>    REM TODO 15 August 2025 ++5 MSG Buy cat food %b.</pre>
<p>In Agenda Mode, <b>Remind</b> will start warning you on 10 Aug 2025 that you have to buy cat food in 5 days' time, 4 days' time, etc...</p>
<p>However, on 16 Aug 2025, <b>Remind</b> will say &quot;Buy cat food yesterday.&quot; and it will keep reminding you of your need to buy cat food until the end of time, or until you mark the TODO as done.</p> <h2>MARKING TODOS AS DONE</h2>
<p>There are two ways to mark a TODO as done. If the TODO is not recurring, the simplest way is simply to remove the TODO designator from the REM command (or indeed, to completely delete it.) The former keeps the reminder on the calendar while the latter completely removes it.</p>
<p>If a TODO is recurring, use the <b>COMPLETE-THROUGH</b> clause to mark which recurrences have been completed. For example:</p>

<pre>    REM TODO 30 April ++15 COMPLETE-THROUGH 2025-04-30 MSG File taxes</pre>
<p>Canadian income taxes must be filed every 30 April. The above command will remind you to pay taxes in 2026. If you don't update the COMPLETE-THROUGH date, then after 30 April 2026, <b>Remind</b> will keep reminding you until the end of time that your taxes were due on 30 April 2026. To indicate that you've paid them, simply update the COMPLETE-THROUGH date to 2026-04-30 and then <b>Remind</b> will start reminding you of your 2027 taxes (starting 15 days before the due date.)</p>
<p>It is an error to specify COMPLETE-THROUGH without also specifying TODO. The keyword COMPLETED-THROUGH may be used as a synonym for COMPLETE-THROUGH.</p> <h2>LIMITING REMINDERS ABOUT OVERDUE TODOS</h2>
<p>Although <b>Remind</b> is happy to keep reminding you about overdue TODOs for hundreds of years, for some things this may be pointless. If you want <b>Remind</b> to <i>stop</i> nagging you about an overdue TODO after a certain number of days, use the MAX-OVERDUE <i>n</i> clause. In this case, <b>Remind</b> stops reminding you of a TODO that is overdue by more than <i>n</i> days. Here is an example.</p>

<pre>    REM TODO 2025-08-13 ++5 MAX-OVERDUE 5 MSG Task: %b.</pre>
<p><b>Remind</b> <i>starts</i> reminding you of the task on 2025-08-08, because of the ++5 back value. It keeps reminding you of the task after the due date. However, the last time it will remind you will be on 2025-08-18, because of the MAX-OVERDUE clause. Starting on 2025-08-19, <b>Remind</b> will no longer remind you of the task since it's probably pointless---it has passed the MAX-OVERDUE period.</p> <h2>MORE DETAILS ABOUT TODOS</h2>
<p>TODOs are treated specially only in Agenda Mode. In Calendar Mode, they appear in the calendar exactly as a normal event would.</p>
<p>TODOs are implemented internally by using the COMPLETE-THROUGH date plus one day as the starting point for <b>Remind</b>'s date-scanning algorithm. If you have a recurring TODO without a COMPLETE-THROUGH clause, then <b>Remind</b> starts scanning from the beginning of time, which we all know is 1 January 1990. Consider this command:</p>

<pre>    REM TODO Wed +7 MSG Take out the trash %a (%b)</pre>
<p>Running that command in Agenda Mode on 2025-08-13 yields the following output:</p>

<pre>    Take out the trash on Wednesday, 3 January, 1990 (13006 days ago)</pre>
<p><b>Remind</b> is very persistent about reminding you of tasks! If you take out the trash and mark it done:</p>

<pre>    REM TODO Wed +7 COMPLETE-THROUGH 2025-08-13 MSG Take out the trash %a (%b)</pre>
<p>then you get this:</p>

<pre>    Take out the trash on Wednesday, 20 August, 2025 (in 7 days' time)</pre>
<p>You can use <b>FROM</b> and <b>UNTIL</b> to limit the recurrence interval of tasks just as you can with events. For example, if you are house-sitting for the month of August and need to water plants every Wednesday:</p>

<pre>    REM TODO Wed +7 FROM 2025-08-06 UNTIL 2025-08-27 MSG Plants %b.</pre>
<p>Running that command on 13 Aug yields: &quot;Plants 7 days ago.&quot; because you have not told <b>Remind</b> that you completed the first watering. If you finish your duties and add a COMPLETE-THROUGH date of 2025-08-27, then <b>Remind</b> never reminds you of that task in the future.</p>
<p>In Purge Mode, <b>Remind</b> will not purge TODOs unless they have been marked as complete. In the case of a recurring TODO, <b>Remind</b> will not purge it until the last occurrence is marked as complete.</p> <h2>THE OMIT COMMAND</h2>
<p>In addition to being a keyword in the <b>REM</b> command, <b>OMIT</b> is a command in its own right. Its syntax is:</p>

<p><b>OMIT</b> <i>weekday</i> [<i>weekday</i>...]</p><p>or:</p>
<p><b>OMIT</b> [<i>day</i>] <i>month</i> [<i>year</i>]</p>
<p>or:</p>
<p><b>OMIT</b> [<i>day1</i>] <i>month1</i> [<i>year1</i>] <b>THROUGH</b> [<i>day2</i>] <i>month2</i> [<i>year2</i>]</p> <p>The <b>OMIT</b> command is used to &quot;globally&quot; omit certain days (usually holidays). These globally-omitted days are skipped by the &quot;-&quot; and &quot;+&quot; forms of <i>back</i> and <i>delta</i>, but not by the &quot;--&quot; and &quot;++&quot; forms. Some examples:</p>

<pre>    OMIT Saturday Sunday
    OMIT 1 Jan
    OMIT 7 Sep 1992
    OMIT 15 Jan THROUGH 14 Feb
    OMIT May     # Equivalent to OMIT May 1 THROUGH May 31
    OMIT 25 Dec THROUGH 4 Jan
    OMIT 2023-05-03 THROUGH 2023-05-12
    OMIT Jun THROUGH July  # Equivalent to OMIT Jun 1 THROUGH July 31</pre>
<p>The first example omits every Saturday and Sunday. This is useful for reminders that shouldn't trigger on weekends.</p>
<p>The second example specifies a holiday that occurs on the same date each year - New Year's Day.</p>
<p>The third example specifies a holiday that changes each year - Labour Day. For these types of holidays, you must create an <b>OMIT</b> command for each year. (Later, in the description of expressions and some of the more advanced features of <b>Remind</b>, you will see how to automate this for some cases.)</p>
<p>As with the REM command, you can use shorthand specifiers for dates; the following are equivalent:</p>

<pre>	OMIT 7 Sep 1992
	OMIT 1992-09-07</pre>
<p>For convenience, you can use a <i>delta</i> and <b>MSG</b> or <b>RUN</b> keyword in the <b>OMIT</b> command. The following sequences are equivalent:</p>

<pre>	OMIT 1 Jan
	REM 1 Jan +4 MSG New year's day is %b!
	and
	OMIT 1 Jan +4 MSG New year's day is %b!</pre>
<p>The <b>THROUGH</b> keyword lets you conveniently OMIT a range of days. For example, the following sequences are equivalent:</p>

<pre>	OMIT 3 Jan 2011
	OMIT 4 Jan 2011
	OMIT 5 Jan 2011
	and
	OMIT 3 Jan 2011 THROUGH 5 Jan 2011</pre>
<p>Note that <b>Remind</b> has a compiled-in limit to the number of full OMITs. If you omit a range of <i>N</i> fully-specified (i.e., year included) days, then <i>N</i> full OMITs are used up. Trying to omit a very large range may result in the error &quot;Too many full OMITs&quot;</p>
<p>You can make a THROUGH <b>OMIT</b> do double-duty as a <b>REM</b> command as long as both dates are fully specified</p>

<pre>	OMIT 6 Sep 2010 THROUGH 10 Sep 2010 MSG Vacation</pre>
<p>If you use a THROUGH clause, then either the year must be supplied before and after the THROUGH, or it must be missing before and after the THROUGH. The following are legal:</p>

<pre>    OMIT 25 Dec THROUGH 6 Jan
    OMIT 25 Dec 2024 THROUGH 6 Jan 2025</pre>
<p>But the following are not:</p>

<pre>    OMIT 25 Dec THROUGH 6 Jan 2025
    OMIT 25 Dec 2024 THROUGH 6 Jan
</pre>
<pre>You can debug your global OMITs with the following command:</pre>
<pre>	OMIT DUMP</pre>
<p>The OMIT DUMP command prints the current global omits to standard output.</p>
<p><b>THE BEFORE, AFTER AND SKIP KEYWORDS</b></p>
<p>Normally, days that are omitted, whether by a global <b>OMIT</b> command or the local <b>OMIT</b> or <b>OMITFUNC</b> keywords in a <b>REM</b> statement, only affect the counting of the -<i>back</i> or the +<i>delta</i>. For example, suppose you have a meeting every Wednesday. Suppose, too, that you have indicated 11 Nov as a holiday:</p>

<pre>	OMIT 11 Nov +4 MSG Remembrance Day
	REM Wed +1 MSG Code meeting %b.</pre>
<p>The above sequence will issue a reminder about a meeting for 11 November 1992, which is a Wednesday. This is probably incorrect. There are three options:</p>
<dl> 
<dt><b>BEFORE</b></dt> 
<dd>This keyword moves the reminder to before any omitted days. Thus, in the above example, use of <b>BEFORE</b> would cause the meeting reminder to be triggered on Tuesday, 10 November 1992.</dd> 
<dt><b>AFTER</b></dt> 
<dd>This keyword moves the reminder to after any omitted days. In the above example, the meeting reminder would be triggered on Thursday, 12 November 1992.</dd> 
<dt><b>SKIP</b></dt> 
<dd>This keyword causes the reminder to be skipped completely on any omitted days. Thus, in the above example, the reminder would not be triggered on 11 November 1992. However, it would be triggered as usual on the following Wednesday, 18 November 1992.</dd>
</dl>
<p>The <b>BEFORE</b> and <b>AFTER</b> keywords move the trigger date of a reminder to before or after a block of omitted days, respectively. Suppose you normally run a backup on the first day of the month. However, if the first day of the month is a weekend or holiday, you run the backup on the first working day following the weekend or holiday. You could use:</p>

<pre>	REM 1 OMIT Sat Sun AFTER RUN do_backup</pre>
<p>Let's examine how the trigger date is computed. The <b>1</b> specifies the first day of the month. The local <b>OMIT</b> keyword causes the <b>AFTER</b> keyword to move the reminder forward past weekends. Finally, the <b>AFTER</b> keyword will keep moving the reminder forward until it has passed any holidays specified with global <b>OMIT</b> commands.</p> <h2>TIMEZONE SUPPORT</h2>
<p>The <b>REM</b> command supports an optional <b>TZ</b> keyword, which should be followed by the <i>case-sensitive</i> time zone name in which the command is to be interpreted. Note that if you use the <b>TZ</b> keyword, then you <i>must also</i> use an <b>AT</b> clause. Here are some examples:</p>

<pre>    REM Wednesday AT 14:00 TZ America/Toronto MSG 2PM Eastern (%2).
    REM Wednesday AT 23:59 TZ America/Los_Angeles SATISFY [$Td == 13] MSG Foo %b %2.</pre>
<p>Within a <b>SATISFY</b> clause and an <b>OMITFUNC</b> function, all trigger functions and the trigger date are interpreted <i>in the time</i> <i>zone specified in the </i><b>REM</b><i> command</i>. Outside the <b>REM</b> command, however, trigger functions are adjusted to the local time zone. If the local time zone is UTC and we feed <b>Remind</b> the following file on 2025-09-04 UTC:</p>

<pre>    SET $AddBlankLines 0
    BANNER %
    REM Wednesday AT 14:00 TZ America/Toronto MSG 2PM Eastern (%2).
    set a $T
    set b $Tt
    REM MSG a = [a], b = [b]
    REM Wednesday AT 23:59 TZ America/Los_Angeles SATISFY [$Td == 13] MSG Foo %b %2.
    set c $T
    set d $Tt
    REM MSG c = [c], d = [d]</pre>
<p>Then the output is as follows:</p>

<pre>    a = 2025-09-10, b = 18:00
    c = 2026-05-14, d = 06:59</pre>
<p>That is because the trigger date of the first (Wednesday, 2025-09-10 at 14:00 Eastern time) is 2025-09-10 at 18:00 UTC. In the second case, Wednesday, 13 May 2026 is the SATISFied trigger date, which is adjusted to Thursday, 14 May 2026 at 06:59 UTC because of the time zone adjustment.</p>
<p>If you use an invalid time zone name after the <b>TZ</b> keyword, results are undefined. As mentioned previously, time zone names <i>are</i> case-sensitive; America/Toronto is valid, but america/toronto is not.</p>
<p>If you are on a system that stores time zone data in /usr/share/zoneinfo, then <b>Remind</b> will attempt to validate the time zone name and will warn you if it appears to be invalid. If you want to specify a time zone that lacks a file under /usr/share/zoneinfo anyway, and want to suppress the warning, prefix the time zone name with &quot;!&quot;. For example:</p>

<pre>    REM Thursday AT 14:45 TZ !EST+5EDT,M3.2.0/2,M11.1.0/2 MSG Old TZ format</pre>
<p>In a reminder with the <b>TZ</b> keyword, OMIT dates are evaluated in the specified time zone. Here's an example: Suppose the local time zone is America/Toronto and you have this script:</p>

<pre>    # A Friday
    OMIT 2025-09-05
    # A Saturday
    OMIT 2025-09-13
    REM Saturday AT 01:00 TZ Europe/Amsterdam SKIP MSG Early Sat AM</pre>
<p>On 2025-09-05 in the America/Toronto time zone, the reminder <i>will</i> trigger. Even though 2025-09-05 has been OMITted, the SKIP keyword evaluates the date in the Europe/Amsterdam time zone, and 2025-09-06 (the trigger date) is <i>not</i> omitted.</p>
<p>Conversely, on 2025-09-12 in the America/Toronto time zone, the reminder will <i>not</i> trigger. Even though 2025-09-12 is not OMITted, 2025-09-13 is, and that is the trigger date in the Europe/Amsterdam time zone.</p> <h2>THE DO, INCLUDE AND SYSINCLUDE COMMANDS</h2>
<p><b>Remind</b> allows you to include other files in your reminder script, similar to the C preprocessor #include directive. For example, you might organize different reminders into different files like this:</p>

<pre>        INCLUDE holidays.rem
        INCLUDE birthdays.rem
        INCLUDE &quot;quote files with spaces.rem&quot;</pre>
<p><b>INCLUDE</b> files can be nested up to a depth of 8. As shown above, if a filename has spaces in it (not recommended!) you can use double-quotes around the filename.</p>
<p>If you specify a filename of &quot;-&quot; in the <b>INCLUDE</b> command, <b>Remind</b> will begin reading from standard input.</p>
<p>If you specify a <i>directory</i> as the argument to <b>INCLUDE</b>, then <b>Remind</b> will process all files (but not subdirectories!) in that directory that match the shell pattern &quot;*.rem&quot;. The files are processed in sorted order; the sort order matches that used by the shell when it expands &quot;*.rem&quot;.</p>
<p>Note that the file specified by an <b>INCLUDE</b> command is interpreted relative to the <i>current working directory of the </i><b>Remind</b> process. If you want to include a file relative to the directory containing the currently-processing file, use <b>DO</b> instead. For example, if the current file is <b>/home/user/.reminders/foo.rem</b> and Remind's working directory is <b>/home/user</b>, then:</p>

<pre>    # Read /home/user/.reminders/bar.rem
    DO bar.rem
    # Read /usr/share/bar.rem - absolute path
    DO /usr/share/bar.rem
    # Read /home/user/bar.rem
    INCLUDE bar.rem
    # Read /usr/share/bar.rem - absolute path
    INCLUDE /usr/share/bar.rem</pre>
<p>Arguably, the <b>INCLUDE</b> command should have worked the way <b>DO</b> does right from the start, but changing it would have broken backward-compatibility, hence the introduction of <b>DO</b>.</p>
<p>Note that if the currently-processing reminders file was specified as a symbolic link to a file that is not in the same directory as the symbolic link itself, <b>DO</b> will fail. <b>Remind</b> does <i>not</i> resolve the real path of symbolic links, so you should avoid using symbolic links to files.</p>
<p>The <b>SYSINCLUDE</b> command is similar to <b>DO</b>, but it looks for relative pathnames under the system directory containing standard reminder scripts. For this installation of <b>Remind</b>, the system directory is &quot;/usr/share/remind&quot;.</p> <h2>THE RETURN COMMAND</h2>
<p>The <b>RETURN</b> command causes <b>Remind</b> to ignore the remaining contents of the file currently being processed. It can be used as a quick way to &quot;exit&quot; from an included file (though it also works at the top-level.)</p>
<p>Here is an example of how <b>RETURN</b> might be used:</p>

<pre>        IF already_done
            RETURN
        ENDIF
        set already_done 1
        preserve already_done
        # Do expensive processing here</pre> <h2>THE RUN COMMAND</h2>
<p>If you include other files in your reminder script, you may not always entirely trust the contents of the other files. For example, they may contain <b>RUN</b>-type reminders that could be used to access your files or perform undesired actions. The <b>RUN</b> command can restrict this: If you include the command <b>RUN OFF</b> in your top-level reminder script, any reminder or expression that would normally execute a system command is disabled. <b>RUN ON</b> will re-enable the execution of system commands. Note that the <b>RUN ON</b> command can <i>only</i> be used in your top-level reminder script; it will <i>not</i> work in any files accessed by the <b>INCLUDE</b> command. This is to protect you from someone placing a <b>RUN ON</b> command in an included file. However, the <b>RUN OFF</b> command can be used at top level or in an included file.</p>
<p>If you run <b>Remind</b> with the <b>-r</b> command-line option, <b>RUN</b>-type reminders and the <b>shell()</b> function will be disabled, regardless of any <b>RUN</b> commands in the reminder script. However, any command supplied with the <b>-k</b> option will still be executed.</p>
<p>In addition, <b>Remind</b> contains a few other security features. It will not read a file that is group- or world-writable. It will not run set-uid. If it reads a file you don't own, it will disable RUN and the shell() function. And if it is run as <i>root</i>, it will only read files owned by <i>root</i>.</p>
<p>Note that if <b>Remind</b> reads standard input, it does <i>not</i> attempt to check the ownership of standard input, even if it is coming from a file, and hence does <i>not</i> disable RUN and shell() in this situation.</p>
 <h2>THE EXPR COMMAND</h2>
<p><b>Remind</b> lets you completely disable expression evaluation. This could be useful if you are running <b>Remind</b> on a somewhat-untrustworthy file that is not expected to contain expressions. To disable expression evaluation, use:</p>

<pre>        EXPR OFF</pre>
<p>If <b>Remind</b> encounters an expression while EXPR OFF is in effect, it returns an error</p>
<p>To re-enable expression evaluation, use:</p>

<pre>        EXPR ON</pre>
<p>As with <b>RUN ON</b><b>, </b><b>EXPR ON</b> can be used only in the top-level script, not in an included file.</p> <h2>THE INCLUDECMD COMMAND</h2>
<p><b>Remind</b> allows you to execute a shell command and evaluate the output of that command as if it were an included file. For example, you could have scripts that extract reminders out of a database and print them on stdout as REM commands. Here is an example:</p>

<pre>	INCLUDECMD extract_reminders_for dfs</pre>
<p>We assume that the command &quot;extract_reminders_for&quot; extracts reminders out of a central database for the named user. Another use-case of INCLUDECMD is if you have your reminders stored in a file in some non-Remind format; you can write a command that transforms them to <b>Remind</b> format and then <b>Remind</b> can &quot;include&quot; the file with an appropriate INCLUDECMD command.</p>
<p>Note that if RUN is disabled, then INCLUDECMD will fail with the error message &quot;RUN disabled&quot;</p>
<p><b>Remind</b> arranges so that when the command specified by INCLUDECMD is executed, its standard input is opened to /dev/null.</p>
<p>INCLUDECMD passes the rest of the line to <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3), meaning that the command is executed by the shell. As such, shell meta-characters may need escaping or arguments quoting, depending on what you're trying to do. <b>Remind</b> itself does not perform any modification of the command line (apart from the normal [expr] expression-pasting mechanism).</p>
<p>If the command passed to INCLUDECMD begins with an exclamation mark &quot;!&quot;, then <b>Remind</b> disables <b>RUN</b> for the output of the command. If you are running a command whose output you don't quite trust, you should prefix it with &quot;!&quot; so that any RUN commands it emits fail.</p>
<p>An <b>INCLUDECMD</b> command counts towards the INCLUDE nesting depth. For any given <b>Remind</b> run, a given INCLUDECMD command is only executed once and the results are cached. For example, if you generate a calendar, each unique INCLUDECMD command is run just once, not once for each day of the produced calendar. &quot;Uniqueness&quot; is determined by looking at the command that will be passed to the shell, so if (for example) your INCLUDECMD uses expression-pasting that results in differences depending on the value of <b>today()</b>, then each <i>unique</i> version of the command will be executed once.</p>
<p>If a given reminder file contains more than one identical <b>INCLUDECMD</b>, only the first one will actually be executed. All subsequent identical ones will use the cached output from the first one.</p> <h2>THE BANNER COMMAND</h2>
<p>When <b>Remind</b> first issues a reminder, it prints a message like this:</p>

<pre>	Reminders for Friday, 30th October, 1992 (today):</pre>
<p>(The banner is not printed if any of the calendar-producing options is used, or if the <b>-k</b> option is used.)</p>
<p>The <b>BANNER</b> command lets you change the format. It should appear before any <b>REM</b> commands. The format is:</p>

<p><b>BANNER</b> <i>format</i></p>
<p>The <i>format</i> is similar to the <i>body</i> of a <b>REM</b> command. It is passed through the substitution filter, with an implicit trigger of the current system date. Thus, the default banner is equivalent to:</p>

<pre>	BANNER Reminders for %w, %d%s %m, %y%o:</pre>
<p>You can disable the banner completely with BANNER %. Or you can create a custom banner:</p>

<pre>	BANNER Hi - here are your reminders for %y-%t-%r:</pre> <h2>CONTROLLING THE OMIT CONTEXT</h2>
<p>Sometimes, it is necessary to temporarily change the global <b>OMITs</b> that are in force for a few reminders. Three commands allow you to do this:</p>
<dl> 
<dt><b>PUSH-OMIT-CONTEXT</b></dt> 
<dd>This command saves the current global <b>OMITs</b> on an internal stack.</dd> 
<dt><b>CLEAR-OMIT-CONTEXT</b></dt> 
<dd>This command clears all of the global <b>OMITs</b>, starting you off with a &quot;clean slate.&quot;</dd> 
<dt><b>POP-OMIT-CONTEXT</b></dt> 
<dd>This command restores the global <b>OMITs</b> that were saved by the most recent <b>PUSH-OMIT-CONTEXT</b>.</dd>
</dl>
<p>For example, suppose you have a block of reminders that require a clear <b>OMIT</b> context, and that they also introduce unwanted global <b>OMITs</b> that could interfere with later reminders. You could use the following fragment:</p>

<pre>	PUSH-OMIT-CONTEXT	# Save the current context
	CLEAR-OMIT-CONTEXT	# Clean the slate
	# Block of reminders goes here
	POP-OMIT-CONTEXT	# Restore the saved omit context</pre> <h2>EXPRESSIONS</h2>
<p>In certain contexts, to be described later, <b>Remind</b> will accept expressions for evaluation. <b>Remind</b> expressions resemble C expressions, but operate on different types of objects.</p>
<p><b>DATA TYPES</b></p>
<p><b>Remind</b> expressions operate on five types of objects:</p>
<dl> 
<dt><b>INT</b></dt> 
<dd>The <b>INT</b> data type consists of the integers representable in one machine word. The <b>INT</b> data type corresponds to the C &quot;int&quot; type.</dd> 
<dt><b>STRING</b></dt> 
<dd>The <b>STRING</b> data type consists of strings of characters. It is somewhat comparable to a C character array, but more closely resembles the string type in BASIC.</dd>
</dl> <p><b>Remind</b> normally expects to be running in a UTF-8 environment. In this environment, there is a difference between <i>bytes</i> and <i>characters</i> since in UTF-8, a character may be represented by a sequence of more than one byte. For example, in a UTF-8 environment, the string &quot;🙂&quot; contains one character but four bytes. And the string &quot;één&quot; contains three characters but five bytes.</p>
<p><b>Remind</b> has a set of functions that work on <i>bytes</i>, namely <b>index</b>, <b>strlen</b> and <b>substr</b>, and several more. These are not safe to use on multi-byte strings; instead use <b>mbindex</b>, <b>mbstrlen</b> and <b>mbsubstr</b>, and the <b>mb</b> variants of the others. If you know <i>for sure</i> that a string contains only single-byte characters, then the byte-oriented versions may be used and are faster than the multi-byte versions.</p> <dl> 
<dt><b>TIME</b></dt> 
<dd>The <b>TIME</b> data type is used for two different purposes: To represent a time of day with one-minute precision or to represent a duration with one-minute precision. The context of where a <b>TIME</b> is used determines whether it is interpreted as a time of day or a duration.</dd>
</dl> <p>In contexts where a <b>TIME</b> represents a time of day, it may range from 00:00 to 23:59 and is stored internally as an integer from 0 to 1439 representing the number of minutes since midnight.</p>
<p>In contexts where a <b>TIME</b> represents a duration, there is no upper limit on the hour component (beyond that imposed by the restriction that a duration expressed in minutes must fit into the signed integer type of your CPU architecture.) Internally, a duration is stored as an integer number of minutes.</p> 
<dl> 
<dt><b>DATE</b></dt> 
<dd>The <b>DATE</b> data type consists of dates (later than 1 January 1990.) Internally, <b>DATE</b> objects are stored as the number of days since 1 January 1990.</dd> 
<dt><b>DATETIME</b></dt> 
<dd>The <b>DATETIME</b> data type consists of a date and time together. Internally, <b>DATETIME</b> objects are stored as the number of minutes since midnight, 1 January 1990. You can think of a <b>DATETIME</b> object as being the combination of <b>DATE</b> and <b>TIME</b> parts.</dd>
</dl>
<p><b>CONSTANTS</b></p>
<p>The following examples illustrate constants in <b>Remind</b> expressions:</p>
<dl> 
<dt><b>INT constants</b></dt> 
<dd>12, 36, -10, 0, 1209, 0x1F, 0xfe00 (the last two demonstrate the use of hexadecimal constants)</dd> 
<dt><b>STRING constants</b></dt> 
<dd>&quot;Hello there&quot;, &quot;This is a test&quot;, &quot;\nHello\tThere&quot;, &quot;&quot;, &quot;π is Cool! 🙂&quot;</dd>
</dl>

<p>Note that the empty string is represented by &quot;&quot;. <b>Remind</b> supports the escape sequences &quot;\a&quot;, &quot;\b&quot;, &quot;\f&quot;, &quot;\n&quot;, &quot;\r&quot;, &quot;\t&quot; and &quot;\v&quot; which have the same meanings as their counterparts in C. It also supports &quot;\xAB&quot; where A and B are hexadecimal digits; this operates just as in C. The &quot;\x&quot; must be followed by one or two hex digits; the escape sequence &quot;\x00&quot; is not permitted.</p><p>To include a quote in a string, use &quot;\&quot;&quot;. Any other character preceded by a backslash is inserted into the string as-is, but the backslash itself is removed. To include a backslash in a string, use &quot;\\&quot;.</p> <dl> 
<dt><b>TIME constants</b></dt> 
<dd>12:33, 0:01, 14:15, 16:42, 12.16, 13.00, 1.11, 4:30PM, 12:20am</dd>
</dl>

<p>Note that <b>TIME</b> constants may be written in 24-hour format or in common &quot;AM/PM&quot; format. If you use &quot;AM/PM&quot; format, then the hour can range from 1 to 12. Either a period or colon can be used to separate the minutes from the hours. However, <b>Remind</b> will consistently output times in 24-hour format using only one separator character. (The output separator character is chosen at compile-time.)</p><p>If the <b>TIME</b> is used where <b>Remind</b> expects a time-of-day (for example, in an <b>AT</b> clause), then it can be written in 24-hour format (ranging from 00:00 to 23:59) or 12-hour format (ranging from 12:00am to 11:59pm). If the <b>TIME</b> is used where <b>Remind</b> expects a duration, it must not have an <i>am</i> or <i>pm</i> suffix and the hour can be as large as you want, so long as the total number of minutes in the duration fits in a signed integer variable.</p>
<p>For convenience, a <b>TIME</b> constant may be surrounded by single quotes to match <b>DATE</b> and <b>DATETIME</b> constants, but these quotes are optional. That is, 12:56 and '12:56' represent the same <b>TIME</b> constant.</p> <dl> 
<dt><b>DATE constants</b></dt> 
<dd><b>DATE</b> constants are expressed as 'yyyy/mm/dd' or 'yyyy-mm-dd', and the single quotes <i>must</i> be supplied. This distinguishes date constants from division or subtraction of integers. Examples:</dd>
</dl>

<p>'1993/02/22', '1992-12-25', '1999/01/01'</p><p>Note that <b>DATE</b> values are <i>printed</i> without the quotes. Although either '-' or '/' is accepted as a date separator on input, when dates are printed, only one will be used. The choice of whether to use '-' or '/' is made at compile-time. Note also that versions of <b>Remind</b> prior to 03.00.01 did not support date constants. In those versions, you must create dates using the <b>date()</b> function. Also, versions prior to 03.00.02 did not support the '-' date separator.</p> <dl> 
<dt><b>DATETIME constants</b></dt> 
<dd><b>DATETIME</b> constants are expressed similarly to <b>DATE</b> constants with the addition of an &quot;@HH:MM&quot; part, optionally followed by &quot;am&quot; or &quot;pm&quot;. For example:</dd>
</dl>

<p>'2008-04-05@23:11', '1999/02/03@14:06', '2001-04-07@08:30', '2020-01-01@3:20pm'</p><p><b>DATETIME</b> values are printed without the quotes. Notes about date and time separator characters for <b>DATE</b> and <b>TIME</b> constants apply also to <b>DATETIME</b> constants.</p> <p><b>ZERO VALUES AND TRUE/FALSE</b></p>
<p>All types have an associated <i>zero value</i>, which is treated as <i>false</i> by the IF command, the IIF function, and the logical operators. The zero values are:</p>
 <p><b>INT</b> - 0</p>
<p><b>DATE</b> - '1990-01-01'</p>
<p><b>TIME</b> - 00:00</p>
<p><b>DATETIME</b> - '1990-01-01@00:00'</p>
<p><b>STRING</b> - &quot;&quot; (the empty string)</p> <p>Any value other than the <i>zero value</i> is treated as <i>true</i>.</p>
<p><b>OPERATORS</b></p>
<p><b>Remind</b> has the following operators. Operators on the same line have equal precedence, while operators on lower lines have lower precedence than those on higher lines. The operators approximately correspond to C operators.</p>

<pre>	!  -            (unary logical negation and arithmetic negation)
	*  /  %         (multiplication, division, modulus)
	+  -            (addition/concatenation, subtraction)
	&lt;  &lt;=  &gt;  &gt;=    (comparisons)
	==  !=          (equality and inequality tests)
	&amp;&amp;              (logical AND)
	||              (logical OR)</pre>
<p><b>DESCRIPTION OF OPERATORS</b></p>
<dl> 
<dt><b>!</b></dt> 
<dd>Logical negation. Can be applied to any type. If the operand is non-zero, returns 0. Otherwise, returns 1.</dd> 
<dt><b>-</b></dt> 
<dd>Unary minus. Can be applied to an <b>INT</b>. Returns the negative of the operand.</dd> 
<dt><b>*</b></dt> 
<dd>Multiplication. Returns the product of two <b>INT</b>s. Alternatively, if one argument is a <b>STRING</b> and the other an <b>INT</b>, returns a <b>STRING</b> consisting of the INT number of repeats of the original STRING. In this case, the INT argument cannot be negative.</dd> 
<dt><b>/</b></dt> 
<dd>Integer division. Returns the quotient of two <b>INT</b>s, discarding the remainder.</dd> 
<dt><b>%</b></dt> 
<dd>Modulus. Returns the remainder upon dividing one <b>INT</b> by another.</dd> 
<dt><b>+</b></dt> 
<dd>Has several uses. These are:</dd>
</dl>

<p><b>INT</b> + <b>INT</b> - returns the sum of two <b>INT</b>s.</p><p><b>INT</b> + <b>TIME</b> or <b>TIME</b> + <b>INT</b> - returns a <b>TIME</b> obtained by adding <b>INT</b> minutes to the original <b>TIME</b>. The result will always range from 00:00 through 23:59.</p>
<p><b>TIME</b> + <b>TIME</b> treats the second <b>TIME</b> parameter as a duration, converting it to an integer number of minutes past midnight, and then performs addition as with <b>TIME</b> + <b>INT</b>.</p>
<p><b>INT</b> + <b>DATE</b> or <b>DATE</b> + <b>INT</b> - returns a <b>DATE</b> obtained by adding <b>INT</b> days to the original <b>DATE</b>.</p>
<p><b>INT</b> + <b>DATETIME</b> or <b>DATETIME</b> + <b>INT</b> - returns a <b>DATETIME</b> obtained by adding <b>INT</b> minutes to the original <b>DATETIME</b>.</p>
<p><b>DATETIME</b> + <b>TIME</b> or <b>TIME</b> + <b>DATETIME</b> treats the <b>TIME</b> parameter as a duration, converting it to an integer number of minutes past midnight, and then performs addition as with <b>DATETIME</b> + <b>INT</b>.</p>
<p><b>STRING</b> + <b>STRING</b> - returns a <b>STRING</b> that is the concatenation of the two original <b>STRING</b>s.</p>
<p><b>STRING</b> + anything or anything + <b>STRING</b> - converts the non-<b>STRING</b> argument to a <b>STRING</b>, and then performs concatenation. See the <b>coerce()</b> function.</p> <dl> 
<dt><b>-</b></dt> 
<dd>Has several uses. These are:</dd>
</dl>

<p><b>INT</b> - <b>INT</b> - returns the difference of two <b>INT</b>s.</p><p><b>DATE</b> - <b>DATE</b> - returns (as an <b>INT</b>) the difference in days between two <b>DATE</b>s.</p>
<p><b>TIME</b> - <b>TIME</b> - returns (as an <b>INT</b>) the difference in minutes between two <b>TIME</b>s.</p>
<p><b>DATETIME</b> - <b>DATETIME</b> - returns (as an <b>INT</b>) the difference in minutes between two <b>DATETIME</b>s.</p>
<p><b>DATE</b> - <b>INT</b> - returns a <b>DATE</b> that is <b>INT</b> days earlier than the original <b>DATE</b>.</p>
<p><b>TIME</b> - <b>INT</b> - returns a <b>TIME</b> that is <b>INT</b> minutes earlier than the original <b>TIME</b>.</p>
<p><b>DATETIME</b> - <b>INT</b> - returns a <b>DATETIME</b> that is <b>INT</b> minutes earlier than the original <b>DATETIME</b>.</p>
<p><b>DATETIME</b> - <b>TIME</b> - coerces the <b>TIME</b> to an <b>INT</b> and then performs subtraction as above.</p> <dl> 
<dt><b>&lt;, &lt;=, &gt;, and &gt;=</b></dt> 
<dd>These are the comparison operators. They can take operands of any type, but both operands must be of the same type. The comparison operators return 1 if the comparison is true, or 0 if it is false. Note that string comparison is done following the lexical ordering of characters on your system, and that upper and lower case <i>are</i> distinct for these operators.</dd> 
<dt><b>==, !=</b></dt> 
<dd>== tests for equality, returning 1 if its operands are equal, and 0 if they are not. != tests for inequality.</dd>
</dl>

<p>If the operands are not of the same type, == returns 0 and != returns 1. Again, string comparisons are case-sensitive.</p>
<dl> 
<dt><b>&amp;&amp;</b></dt> 
<dd>This is the logical AND operator. Returns the second operand if both operands are non-zero. Otherwise, returns whichever operand is zero. Operands can be any type and &quot;zero&quot; is interpreted as appropriate for each operand's type.</dd> 
<dt><b>||</b></dt> 
<dd>This is the logical OR operator. It returns the first operand that is non-zero; if both operands are zero, then returns the second operand. Operands can be any type and &quot;zero&quot; is interpreted as appropriate for each operand's type.</dd>
</dl>
<p><b>NOTES</b></p>
<p>If the result of an addition, subtraction or multiplication operation would not fit in a C &quot;int&quot; type, <b>Remind</b> issues a &quot;Number too high&quot; error. Unlike C, integer operations will not simply give the wrong answer in case of overflow.</p>
<p>Operators of equal precedence are <i>always</i> evaluated from left to right, except where parentheses dictate otherwise. This is important, because the enhanced &quot;+&quot; operator is not necessarily associative. For example:</p>

<pre>	1 + 2 + &quot;string&quot; + 3 + 4  yields &quot;3string34&quot;
	1 + (2 + &quot;string&quot;) + (3 + 4)  yields &quot;12string7&quot;
	12:59 + 1 + &quot;test&quot;  yields &quot;13:00test&quot;
	12:59 + (1 + &quot;test&quot;)  yields &quot;12:591test&quot;</pre>
<p>The logical operators are so-called short-circuit operators, as they are in C. This means that if the first operand of || is true, then the second operand is <i>not</i> evaluated. Similarly, if the first operand of &amp;&amp; is false, then the second operand is <i>not</i> evaluated.</p>
<p><b>VARIABLES</b></p>
<p><b>Remind</b> allows you to assign values to variables. The <b>SET</b> command is used as follows:</p>
<p><b>SET</b> <i>var</i> <i>expr</i></p>
<p><i>Var</i> is the name of a variable. It must start with a letter or underscore, and consist only of letters, digits and underscores. Only the first 64 characters of a variable name are significant. Variable names are <i>not</i> case sensitive; thus, &quot;Afoo&quot; and &quot;afOo&quot; are the same variable. Examples:</p>

<pre>	SET a 10 + (9*8)
	SET b &quot;This is a test&quot;
	SET mydir getenv(&quot;HOME&quot;)
	SET time 12:15
	SET date today()</pre>
<p>Note that variables themselves have no type. They take on the type of whatever you store in them.</p>
<p>Variables set with SET or on the command-line with <b>-i</b><i>var</i><b>=</b><i>expr</i> have global scope.</p>
<p>To delete a variable, use the <b>UNSET</b> command:</p>
<p><b>UNSET</b> <i>var</i> [<i>var</i>...]</p>
<p>For example, to delete all the variables declared above, use:</p>

<pre>	UNSET a b mydir time date</pre> <h2>SYSTEM VARIABLES</h2>
<p>In addition to the regular user variables, <b>Remind</b> has several &quot;system variables&quot; that are used to query or control the operating state of <b>Remind</b>. System variables are available starting from version 03.00.07 of <b>Remind</b>.</p>
<p>All system variables begin with a dollar sign '$'. They can be used in <b>SET</b> commands and expressions just as regular variables can. All system variables always hold values of a specified type. In addition, some system variables cannot be modified, and you cannot create new system variables. System variables can be initialized on the command line with the <b>-i</b> option, but you may need to quote them to avoid having the shell interpret the dollar sign. System variable names are not case-sensitive.</p>
<p>The following system variables are defined. Those marked &quot;read-only&quot; cannot be changed with the <b>SET</b> command. All system variables hold values of type <b>INT</b>, unless otherwise specified.</p>
<dl> 
<dt><b>$AddBlankLines</b></dt> 
<dd>If set to 1 (the default), then <b>Remind</b> normally prints a blank line after the banner and each reminder. (This can be suppressed by ending the reminder or banner with a single percent sign.) If $AddBlankLines is set to 0, then <b>Remind</b> does not print the blank line. In this case, ending a reminder with % has no effect. If you <i>do</i> want a blank line after a reminder, end it with <b>%_</b> to insert a newline.  </dd> 
<dt><b>$CalcUTC</b></dt> 
<dd>If 1 (the default), then <b>Remind</b> uses C library functions to calculate the number of minutes between local and Universal Time Coordinated. This affects astronomical calculations (<b>sunrise()</b> for example.) If 0, then you must supply the number of minutes between local and Universal Time Coordinated in the <b>$MinsFromUTC</b> system variable.</dd> 
<dt><b>$CalMode (read-only)</b></dt> 
<dd>If non-zero, then the <b>-c</b> option was supplied on the command line.</dd> 
<dt><b>$CalType (read-only, STRING type)</b></dt> 
<dd>If the <b>-c</b>, <b>-s</b> or <b>-p</b> command-line options were used, then this variable has the value &quot;monthly&quot;. If <b>-c+</b>, <b>-s+</b> or <b>-p+</b> were used, then &quot;weekly&quot;. Otherwise, &quot;none&quot;.</dd> 
<dt><b>$Daemon (read-only)</b></dt> 
<dd>If &quot;daemon mode&quot; <b>-z</b> was invoked, contains the number of minutes between wakeups. If not running in daemon mode, contains 0. In server mode (either <b>-z0</b> or <b>-zj</b>), contains -1.</dd> 
<dt><b>$DateSep (STRING type)</b></dt> 
<dd>This variable can be set only to &quot;/&quot; or &quot;-&quot;. It holds the character used to separate portions of a date when <b>Remind</b> prints a DATE or DATETIME value.</dd> 
<dt><b>$DedupeReminders</b></dt> 
<dd>If this variable is set to 1, then <b>Remind</b> will suppress duplicate reminders. A given reminder is considered to be a duplicate of a previous one if it has the <i>exact</i> same trigger date, trigger time, and body. By default, this variable is set to 0 and <b>Remind</b> does not suppress duplicate reminders.</dd>
</dl> <p>As an example, consider the following reminder file:</p>

<pre>        SET $DedupeReminders 1
        REM Wednesday MSG Phooey
        REM 20 MSG Phooey</pre>
<p>On Wednesday, 20 November 2024, only <i>one</i> &quot;Phooey&quot; will be issued. In December of 2024, &quot;Phooey&quot; will be issued every Wednesday as well as on Friday, 20 December 2024</p>
<p>If you set $DedupeReminders to 0, then <b>Remind</b> does not even track reminders to detect duplicates. Consider the following example:</p>

<pre>        SET $DedupeReminders 0
        REM Wednesday MSG Hello
        SET $DedupeReminders 1
        REM Wednesday MSG Hello</pre>
<p>Every Wednesday, <b>Remind</b> will issue <i>two</i> &quot;Hello&quot; reminders. Because $DedupeReminders was 0 when the first &quot;Hello&quot; was issued, it won't be tracked for potential duplicates.</p>
<p>Duplicates are detected after all variable expansion and substitutions have been done. Consider the following:</p>

<pre>        SET $DedupeReminders 1
        set a &quot;foo&quot;
        REM MSG [a]
        set a &quot;bar&quot;
        REM MSG [a]
        set a &quot;foo&quot;
        REM MSG [a]</pre>
<p>The first REM will trigger and print &quot;foo&quot;. The second will trigger and print &quot;bar&quot;. The third will not trigger because it's a duplicate of the first &quot;foo&quot;.</p> <dl> 
<dt><b>$DefaultColor (STRING type)</b></dt> 
<dd>This variable can be set to a string that has the form of three space-separated numbers. Each number must be an integer from 0 to 255, or all three numbers must be -1. The default value of <b>$DefaultColor</b> is &quot;-1 -1 -1&quot;, which suppresses default coloring of MSG-type reminders. If you set <b>$DefaultColor</b> to any other value, then all MSG-, MSF- and CAL-type reminders are effectively converted into SPECIAL COLOR reminders whose color value is specified by <b>$DefaultColor</b>.</dd>
</dl> <p>Unlike other system variables, the value of <b>$DefaultColor</b> is <i>not</i> preserved between calendar iterations; rather, it is reset to &quot;-1 -1 -1&quot; at the start of each iteration.</p> <dl> 
<dt><b>$DefaultPrio</b></dt> 
<dd>The default priority assigned to reminders without a <b>PRIORITY</b> clause. You can set this as required to adjust the priorities of blocks of reminders without having to type priorities for individual reminders. At startup, <b>$DefaultPrio</b> is set to 5000; it can range from 0 to 9999.</dd> 
<dt><b>$DefaultDelta</b></dt> 
<dd>You can set this variable to a number from 0 through 10000. If set to a non-zero number, then <b>Remind</b> triggers any <b>REM</b> statement that lacks a delta as if it had a delta of <b>++$DefaultDelta</b>. By default, <b>$DefaultDelta</b> is zero.</dd> 
<dt><b>$DefaultTDelta</b></dt> 
<dd>The default time delta used if no +N is given in an AT clause. This is normally 0, but can be set with the <b>-tt</b> option or explicitly set in your script. If <b>$DefaultDelta</b> is non-zero, you can use an explicit delta of +0 in an AT clause to countermand the default delta.</dd> 
<dt><b>$DeltaOverride (read-only)</b></dt> 
<dd>If non-zero, corresponds to the <i>n</i> argument given to a <b>-t</b><i>n</i> command-line option.</dd> 
<dt><b>$DontFork (read-only)</b></dt> 
<dd>If non-zero, then the <b>-c</b> option was supplied on the command line.</dd> 
<dt><b>$DontTrigAts (read-only)</b></dt> 
<dd>The number of times that the <b>-a</b> option was supplied on the command line.</dd> 
<dt><b>$DontQueue (read-only)</b></dt> 
<dd>If non-zero, then the <b>-q</b> option was supplied on the command line.</dd> 
<dt><b>$EndSent (STRING type)</b></dt> 
<dd>Contains a list of characters that end a sentence. The <b>MSF</b> keyword inserts two spaces after these characters. Initially, <b>$EndSent</b> is set to &quot;.!?&quot; (period, exclamation mark, and question mark.)</dd> 
<dt><b>$EndSentIg (STRING type)</b></dt> 
<dd>Contains a list of characters that should be ignored when <b>MSF</b> decides whether or not to place two spaces after a sentence. Initially, is set to &quot;'&gt;)]}&quot;+CHAR(34) (single-quote, greater-than, right parenthesis, right bracket, right brace, and double-quote.)</dd>
</dl>

<p>For example, the default values work as follows:</p>
<pre>	MSF He said, &quot;Huh! (Two spaces will follow this.)&quot;  Yup.</pre>
<p>because the final parenthesis and quote are ignored (for the purposes of spacing) when they follow a period.</p> <dl> 
<dt><b>$ExpressionTimeLimit</b></dt> 
<dd>If set to a non-zero value <i>n</i>, than any expression that takes longer than <i>n</i> seconds to evaluate will be aborted and an error returned. This is to prevent maliciously-crafted expressions for creating a denial-of-service. In an included file, $ExpressionTimeLimit can only be lowered from its current value. In the top-level file, it can be set to any value, including zero to disable the time limit.</dd> 
<dt><b>$FirstIndent</b></dt> 
<dd>The number of spaces by which to indent the first line of a <b>MSF</b>-type reminder. The default is 0.</dd> 
<dt><b>$FoldYear</b></dt> 
<dd>The standard Unix library functions may have difficulty dealing with dates later than 2037. If this variable is set to 1, then the UTC calculations &quot;fold back&quot; years later than 2037 before using the Unix library functions. For example, to find out whether or not daylight saving time is in effect in June, 2077, the year is &quot;folded back&quot; to 2027, because both years begin on a Friday, and both are non-leapyears. The rules for daylight saving time are thus presumed to be identical for both years, and the Unix library functions can handle 2027. By default, this variable is 0. Set it to 1 if the sun or UTC functions misbehave for years greater than 2037. See also the section &quot;MACHINES WITH A 32-BIT TIME_T TYPE&quot;</dd> 
<dt><b>$FormWidth</b></dt> 
<dd>The maximum width of each line of text for formatting <b>MSF</b>-type reminders. The default is the width of the terminal in columns, minus 8, but clamped at a minimum of 20 and a maximum of 500. If standard output is not a terminal, then the default is 72.If an <b>MSF</b>-type reminder contains a word too long to fit in this width, it will not be truncated - the width limit will be ignored.</dd> 
<dt><b>$HideCompletedTodos (read-only)</b></dt> 
<dd>If non-zero, then the <b>--hide-completed-todos</b> option was supplied on the command line.</dd> 
<dt><b>$HushMode (read-only)</b></dt> 
<dd>If non-zero, then the <b>-h</b> option was supplied on the command line.</dd> 
<dt><b>$IgnoreOnce (read-only)</b></dt> 
<dd>If non-zero, then the <b>-o</b> option was supplied on the command line, or implicitly enabled for some other reason. In this case, <b>ONCE</b> directives will be ignored.</dd> 
<dt><b>$InfDelta (read-only)</b></dt> 
<dd>If non-zero, then the <b>-t</b> option was supplied on the command line, with no <i>n</i> argument.</dd> 
<dt><b>$IntMax (read-only)</b></dt> 
<dd>The largest representable <b>INT</b>. On a machine with 32-bit signed integers using twos-complement representation, this will be 2147483647.</dd> 
<dt><b>$IntMin (read-only)</b></dt> 
<dd>The smallest representable <b>INT</b>. On a machine with 32-bit signed integers using twos-complement representation, this will be -2147483648.</dd> 
<dt><b>$Latitude (STRING type)</b></dt> 
<dd>The latitude of your location, expressed as a string that is a floating-point number. Because <b>Remind</b> does not have a native floating-point type, we need to express it as a string. $Latitude can range from &quot;-90.0&quot; to &quot;90.0&quot;, with positive numbers representing points north of the equator and negative numbers representing south. Note that regardless of your locale, $Latitude is always interpreted in the &quot;C&quot; locale and as such, the decimal point must be a period (&quot;.&quot;).</dd> 
<dt><b>$Longitude (STRING type)</b></dt> 
<dd>The longitude of your location, expressed as a string that is a floating-point number. Because <b>Remind</b> does not have a native floating-point type, we need to express it as a string. $Longitude can range from &quot;-180.0&quot; to &quot;180.0&quot;, with positive numbers representing points east of the Greenwich Meridian and negative numbers representing west. Note that regardless of your locale, $Longitude is always interpreted in the &quot;C&quot; locale and as such, the decimal point must be a period (&quot;.&quot;).</dd>
</dl> <p>For example, the coordinates of the Statue of Liberty in New York City are approximately set by:</p>

<pre>    SET $Latitude   &quot;40.68933&quot;
    SET $Longitude &quot;-74.04454&quot;</pre> <dl> 
<dt><b>$LatDeg, $LatMin, $LatSec (DEPRECATED)</b></dt> 
<dd>These specify the latitude of your location. <b>$LatDeg</b> can range from -90 to 90, and the others from -59 to 59. Northern latitudes are positive; southern ones are negative. For southern latitudes, all three components should be negative. These three variables are deprecated; you should use <b>$Latitude</b> instead.</dd> 
<dt><b>$Location (STRING type)</b></dt> 
<dd>This is a string specifying the name of your location. It is usually the name of your town or city. It can be set to whatever you like, but good style indicates that it should be kept consistent with the latitude and longitude system variables.</dd> 
<dt><b>$LongDeg, $LongMin, $LongSec (DEPRECATED)</b></dt> 
<dd>These specify the longitude of your location. <b>$LongDeg</b> can range from -180 to 180. Western longitudes are positive; eastern ones are negative. Note that all three components should have the same sign: All positive for western longitudes and all negative for eastern longitudes. Note that for historical reasons, the sign for longitude is <i>different</i> from the usual convention! If you find the longitude of your location from a search engine, you will most likely <i>need to invert the sign to have it work correctly with</i> <i>Remind.</i> These three variables are deprecated; you should use <b>$Longitude</b> instead. Note also that <b>$Longitude</b> uses the standard convention of negative for western longitudes and positive for eastern ones.</dd>
</dl> <p>The latitude and longitude information is required for the functions <b>sunrise()</b> and <b>sunset()</b>. Default values can be compiled into <b>Remind</b>, or you can <b>SET</b> the correct values at the start of your reminder scripts.</p>
<p>Note that setting any of <b>$LongDec</b>, <b>$LongMin</b> and <b>$LongSec</b> updates <b>$Longitude</b> correspondingly, and setting <b>$Longitude</b> updates <b>$LongDeg</b>, <b>$LongMin</b> and <b>$LongSec</b>. Similar rules apply to <b>$Latitude</b>, <b>$LatDeg</b>, <b>$LatMin</b> and <b>$LatSec</b>.</p> <dl> 
<dt><b>$JSONMode (read-only)</b></dt> 
<dd>If non-zero, then the <b>--json</b> command-line option was supplied.</dd> 
<dt><b>$MaxLateMinutes</b></dt> 
<dd>This variable controls how <b>Remind</b> reacts to a computer being suspended and then woken. Normally, if a timed reminder is queued and then the computer suspended, and then the computer is woken <i>after</i> the timed reminder's trigger time, <b>Remind</b> will trigger the timer anyway, despite the fact that the trigger time has already passed.</dd>
</dl> <p>If you set <b>$MaxLateMinutes</b> to a non-zero integer between 1 and 1440, then <b>Remind</b> will <i>not</i> trigger a timed reminder whose trigger time is more than <b>$MaxLateMinutes</b> minutes in the past.</p>
<p>Note that <b>Remind</b> uses the value of <b>$MaxLateMinutes</b> that is in effect when it has finished reading the reminder file and puts itself in the background. Generally, you should set <b>$MaxLateMinutes</b> once near the beginning of the file and not change it after that.</p> <dl> 
<dt><b>$MaxSatIter</b></dt> 
<dd>The maximum number of iterations for the <b>SATISFY</b> clause (described later.) Must be at least 10. The default value is 10,000.</dd> 
<dt><b>$MaxStringLen</b></dt> 
<dd>A limit on the longest string that <b>Remind</b> will allow you to create. The default is 65535. If you set <b>$MaxStringLen</b> to 0 or to -1, then <b>remind</b> will allow you to create arbitrarily-long strings, at least until it runs out of memory. We do not recommend setting <b>$MaxStringLen</b> to 0 or -1 because it is very easy to write code that DOSes <b>Remind</b> in that case.</dd> 
<dt><b>$MinsFromUTC</b></dt> 
<dd>The number of minutes between Universal Time Coordinated and local time. If <b>$CalcUTC</b> is non-zero, this is calculated upon startup of <b>Remind</b>. Otherwise, you must set it explicitly. If <b>$CalcUTC</b> is zero, then <b>$MinsFromUTC</b> is used in the astronomical calculations. You must adjust it for daylight saving time yourself. Also, if you want to initialize <b>$MinsFromUTC</b> using the <b>-i</b> command-line option, you must also set <b>$CalcUTC</b> to 0 with the <b>-i</b> option.</dd> 
<dt><b>$NextMode (read-only)</b></dt> 
<dd>If non-zero, then the <b>-n</b> option was supplied on the command line.</dd> 
<dt><b>$MaxFullOmits (read-only)</b></dt> 
<dd>The maximum number of full OMITs allowed (a compiled-in constant.)</dd> 
<dt><b>$MaxIncludeCmdLines</b></dt> 
<dd>The maximum number of lines <b>Remind</b> will read from an INCLUDECMD command. If this is exceeded, an error is reported. The default value is 10000. If set to zero, then <b>Remind</b> imposes no limit.</dd> 
<dt><b>$MaxCachedLines</b></dt> 
<dd>In Calendar Mode, <b>Remind</b> will cache files in memory. However, if a given file is longer than $MaxCachedLines, then it will not be cached, but instead re-read from disk each time. The default value of $MaxCachedLines is 1000000 (1 million).</dd> 
<dt><b>$MaxLineLength</b></dt> 
<dd>The maximum length in bytes of an input line, including all continuations. Note that if a line exceeds this length, <b>Remind</b> prints an error message <i>and exits immediately.</i>. The default value is 10485760, equivalent to 10MB. If set to zero, then <b>Remind</b> imposes no limit on the length of an input line.</dd> 
<dt><b>$MaxPartialOmits (read-only)</b></dt> 
<dd>The maximum number of partial OMITs allowed (a compiled-in constant.)</dd> 
<dt><b>$NumFullOmits (read-only)</b></dt> 
<dd>The number of full OMITs in the current OMIT context.</dd> 
<dt><b>$NumPartialOmits (read-only)</b></dt> 
<dd>The number of partial OMITs in the current OMIT context.</dd> 
<dt><b>$NumQueued (read-only)</b></dt> 
<dd>Contains the number of reminders queued so far for background timed triggering.</dd> 
<dt><b>$NumTrig (read-only)</b></dt> 
<dd>Contains the number of reminders triggered for the current date. One use for this variable is as follows: Suppose you wish to shade in the box of a PostScript calendar whenever a holiday is triggered. You could save the value of <b>$NumTrig</b> in a regular variable prior to executing a block of holiday reminders. If the value of <b>$NumTrig</b> after the holiday block is greater than the saved value, then at least one holiday was triggered, and you can execute the command to shade in the calendar box. (See the section &quot;Calendar Mode&quot;.)</dd>
</dl>

<p>Note that <b>$NumTrig</b> is affected <i>only</i> by <b>REM</b> commands; triggers in <b>IFTRIG</b> commands do not affect it.</p>
<dl> 
<dt><b>$OnceFile (STRING type)</b></dt> 
<dd>If you set this variable to a non-empty string, then rather than using the file access date to determine whether or not to run a ONCE-type reminder, <b>Remind</b> will maintain a timestamp in the file <b>$OnceFile</b>. This is more reliable than using the access date of the reminder file.</dd>
</dl> <p>If <b>$OnceFile</b> does not exist, then it will be created the first time a <b>ONCE</b> keyword is processed. The file must be writable by the current user. If you try to set <b>$OnceFile</b> <i>after</i> a <b>ONCE</b> reminder has already been processed, <b>Remind</b> will issue a warning and ignore the attempt to set <b>$OnceFile</b>.</p> <dl> 
<dt><b>$ParseUntriggered</b></dt> 
<dd>A flag indicating whether or not <b>Remind</b> should fully parse <b>REM</b> statements that are not triggered. 0 (the default) means to skip parsing them and 1 means to parse them.</dd>
</dl>

<p>For example, if we have the following <b>REM</b> statement:</p>
<pre>            REM 2020-01-01 MSG [&quot;bad_expression&quot; / 2]</pre>
<p>Then if <b>$ParseUntriggered</b> is set to 1, <b>Remind</b> will fully parse the line and issue a &quot;Type mismatch&quot; error even if the reminder is not triggered. However, if <b>$ParseUntriggered</b> is set to 0, the default, then <b>Remind</b> will not issue the error except on 2020-01-01, when the reminder is triggered.</p>
<p>Keeping <b>$ParseUntriggered</b> at 0 may slightly improve performance, at the risk of not catching errors until a reminder is triggered. We recommend leaving it set to 0.</p> <dl> 
<dt><b>$PrefixLineNo (read-only)</b></dt> 
<dd>If non-zero, then the <b>-l</b> option was supplied on the command line.</dd> 
<dt><b>$PSCal (read-only)</b></dt> 
<dd>If non-zero, then the <b>-p</b> option was supplied on the command line.</dd> 
<dt><b>$Repeat (read-only)</b></dt> 
<dd>If this variable holds a non-zero value <i>n</i>, then a command-line argument of *<i>n</i> was supplied to specify repeated runs of <b>Remind</b>..</dd> 
<dt><b>$RunOff (read-only)</b></dt> 
<dd>If non-zero, the <b>RUN</b> directives are disabled.</dd> 
<dt><b>$Shaded (read-only)</b></dt> 
<dd>Returns the number of times a <b>SHADE</b> special reminder has triggered. <i>This variable is set only in calendar mode, not agenda mode</i>. You can use this variable to avoid shading a calendar day that has already been shaded.</dd>
</dl> <p>For example, suppose you want to shade all calendar boxes yellow <i>if</i> any reminders have triggered on that day. But if a box has been explicitly shaded, you don't want to overwrite that shading. You could use something like this:</p>

<pre>        SET n $NumTrig
        # Do all your reminders here...
        # If anything has triggered and the box is
        # not already shaded, then shade it yellow
        IF $NumTrig &gt; n &amp;&amp; !$Shaded
            REM SPECIAL SHADE 255 255 128
        ENDIF</pre> <dl> 
<dt><b>$SimpleCal (read-only)</b></dt> 
<dd>Set to a non-zero value if <i>either</i> of the <b>-p</b> or <b>-s</b> command-line options was supplied.</dd> 
<dt><b>$SortByDate (read-only)</b></dt> 
<dd>Set to 0 if no <b>-g</b> option is used, 1 if sorting by date in ascending order, or 2 if sorting by date in descending order.</dd> 
<dt><b>$SortByPrio (read-only)</b></dt> 
<dd>Set to 0 if no <b>-g</b> option is used, 1 if sorting by priority in ascending order, or 2 if sorting by priority in descending order.</dd> 
<dt><b>$SortByTime (read-only)</b></dt> 
<dd>Set to 0 if no <b>-g</b> option is used, 1 if sorting by time in ascending order, or 2 if sorting by time in descending order.</dd> 
<dt><b>$SubsIndent</b></dt> 
<dd>The number of spaces by which all lines (except the first) of an <b>MSF</b>-type reminder should be indented. The default is 0.</dd> 
<dt><b>$SuppressImplicitWarnings</b></dt> 
<dd>Normally, <b>Remind</b> issues a warning if a line begins with an unknown token and is treated as a <b>REM</b> command, or if a <b>REM</b> command is missing a type and is treated as a <b>MSG</b>-type reminder. Setting <b>$SuppressImplicitWarnings</b> to 1 suppresses these warnings. The default is 0 and we do not recommend disabling the warnings.</dd> 
<dt><b>$SuppressLRM</b></dt> 
<dd>Normally, when <b>Remind</b> is run with the <b>-c</b> option in a UTF-8 locale, it emits a left-to-right mark sequence after printing day names or reminders. Some terminals render this incorrectly, so you can use:</dd>
</dl> 
<pre>    SET $SuppressLRM 1</pre>
<p>at the top of your reminder file to suppress the LRM sequences, or you can invoke <b>Remind</b> with the option <b>'-i$SuppressLRM=1'</b>.</p> <dl> 
<dt><b>$SysInclude (read-only, STRING type)</b></dt> 
<dd>A directory path containing standard reminder scripts. Currently, <b>Remind</b> ships with some standard holiday files and language packs. The value of <b>$SysInclude</b> is &quot;/usr/share/remind&quot; on this installation.</dd> 
<dt><b>$T (read-only, DATE or INT type)</b></dt> 
<dd>Equivalent to <b>trigdate()</b>. (See BUILT-IN FUNCTIONS.)</dd> 
<dt><b>$Tb (read-only, DATE or INT type)</b></dt> 
<dd>Equivalent to <b>trigbase()</b>.</dd> 
<dt><b>$Td (read-only)</b></dt> 
<dd>Equivalent to <b>day(trigdate())</b>.</dd> 
<dt><b>$Tm (read-only)</b></dt> 
<dd>Equivalent to <b>monnum(trigdate())</b>.</dd> 
<dt><b>$Tu (read-only, DATE or INT type)</b></dt> 
<dd>Equivalent to <b>triguntil()</b>.</dd> 
<dt><b>$Tw (read-only)</b></dt> 
<dd>Equivalent to <b>wkdaynum(trigdate())</b>.</dd> 
<dt><b>$Ty (read-only)</b></dt> 
<dd>Equivalent to <b>year(trigdate())</b>.</dd> 
<dt><b>$Tt (read-only, TIME or INT type)</b></dt> 
<dd>Equivalent to <b>trigtime()</b>.</dd> 
<dt><b>$TimeSep (STRING type)</b></dt> 
<dd>This variable can be set only to &quot;:&quot; or &quot;.&quot;. It holds the character used to separate portions of a time when <b>Remind</b> prints a TIME or DATETIME value.</dd> 
<dt><b>$TimetIs64bit (read-only)</b></dt> 
<dd>This variable returns 1 if the internal C <b>time_t</b> type is at least 64 bits long. If it returns 0, then the internal C library is unable to represent dates after about 2038, and <b>Remind</b> will use a workaround to avoid problems. See also the section &quot;MACHINES WITH A 32-BIT TIME_T TYPE&quot;</dd> 
<dt><b>$TodoFilter (read-only)</b></dt> 
<dd>If 0, then both events and TODOs are being output. If 1, then the <b>--only-todos</b> command-line option was supplied. If 2, then the <b>--only-events</b> command-line option was supplied.</dd> 
<dt><b>$UntimedFirst (read-only)</b></dt> 
<dd>Set to 1 if the <b>-g</b> option is used with a fourth sort character of &quot;d&quot;; set to 0 otherwise.</dd> 
<dt><b>$U (read-only, DATE type)</b></dt> 
<dd>Exactly equivalent to <b>today()</b>. (See BUILT-IN FUNCTIONS.)</dd> 
<dt><b>$Ud (read-only)</b></dt> 
<dd>Equivalent to <b>day(today())</b>.</dd> 
<dt><b>$Um (read-only)</b></dt> 
<dd>Equivalent to <b>monnum(today())</b>.</dd> 
<dt><b>$Uw (read-only)</b></dt> 
<dd>Equivalent to <b>wkdaynum(today())</b>.</dd> 
<dt><b>$Uy (read-only)</b></dt> 
<dd>Equivalent to <b>year(today())</b>.</dd> 
<dt><b>$UseVTColors (read-only)</b></dt> 
<dd>Set to 1 if the <b>-@</b> or <b>-cc</b> options were used; 0 otherwise.</dd> 
<dt><b>$UseBGVTColors (read-only)</b></dt> 
<dd>Set to 1 if the <b>-@,,1</b> option was used; 0 otherwise.</dd> 
<dt><b>$Use256Colors (read-only)</b></dt> 
<dd>Set to 1 if the <b>-@1</b> option was used; 0 otherwise.</dd> 
<dt><b>$UseTrueColors (read-only)</b></dt> 
<dd>Set to 1 if the <b>-@2</b> option was used; 0 otherwise.</dd> 
<dt><b>$TerminalBackground (read-only)</b></dt> 
<dd>Returns -1 if the terminal background color could not be determined, 0 if it was found to be dark (or was specified as dark with the <b>-@,0</b> option) or 1 if it was found to be light (or specified as light with the <b>-@,1</b> option.) The terminal background is considered to be &quot;dark&quot; if the average of the red, green and blue components is at most 85 out of 255, and if the maximum of any component is at most 128 out of 255.</dd> 
<dt><b>$TerminalHyperlinks (INT type)</b></dt> 
<dd>If your terminal supports escape sequences to allow HTML-like anchors around text (see https://gist.github.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda), then you can set this variable to 1. <b>Remind</b> will then make any reminder with a &quot;Url:&quot; info string into a hyperlink in your terminal. By default, <b>$TerminalHyperlinks</b> is set to 1 if <b>Remind</b>'s standard output is a terminal, or to 0 if it is not.</dd> 
<dt><b>$WarningLevel (STRING type)</b></dt> 
<dd>As new versions of <b>Remind</b> are released, new warnings may be added. If your formerly-fine scripts suddenly start issuing warnings when you upgrade <b>Remind</b>, then as a <i>stopgap</i> measure, you may set <b>$WarningLevel</b> to a string of the form <i>AB</i>.<i>CD</i>.<i>EF</i> where <i>AB</i>, <i>CD</i> and <i>EF</i> are pairs of decimal digits. This will suppress any warnings that were introduced <i>after</i> <b>Remind</b> version <i>AB</i>.<i>CD</i>.<i>EF</i>. If you do not set <b>$WarningLevel</b>, then it defaults to the current version of <b>Remind</b>, meaning all warnings will be issued.</dd>
</dl> <p>For example, if you want the warnings you receive limited to what Remind 05.00.00 would have produced, use:</p>

<pre>    SET $WarningLevel &quot;05.00.00&quot;</pre>
<p>We do <i>not</i> recommend setting <b>$WarningLevel</b> as a matter of course; you should use it to suppress warnings only for as long as it takes for you to fix your remind scripts so they no longer cause warnings to be emitted.</p> <p>Note: If any of the calendar modes are in effect, then the values of $Daemon, $DontFork, $DontTrigAts, $DontQueue, $HushMode, $IgnoreOnce, $InfDelta, and $NextMode are not meaningful.</p> <h2>SAVING AND RESTORING VARIABLES</h2>
<p>Just as with the OMIT context, you can save and restore the values of global variables and all (modifiable) system variables. For example:</p>

<pre>        SET a 1
        UNSET b
        # Save variables
        PUSH-VARS $DefaultColor $AddBlankLines a b
        SET $DefaultColor &quot;255 0 0&quot;
        SET $AddBlankLines 0
        SET a 3
        SET b 4
        REM MSG Hello
        # Restore all the variables we pushed earlier
        POP-VARS
        # Now the changes to $DefaultColor and $AddBlankLines
        # have been undone.  Additionally, a is restored to 1
        # and b is unset</pre>
<p>As you see from the example, PUSH-VARS takes a list of global variable names and/or system variable names. You can save the values of any <i>modifiable</i> system variables and any global variable. You can even push global variables that are not set.</p>
<p>The POP-VARS command restores the values of all system variables and global variables that were pushed by the most recent PUSH-VARS command. If you push an undefined global variable, then that variable is unset by the POP-VARS command.</p> <h2>BUILT-IN FUNCTIONS</h2>
<p><b>Remind</b> has a plethora of built-in functions. The syntax for a function call is the same as in C - the function name, followed a comma-separated list of arguments in parentheses. Function names are not case-sensitive. If a function takes no arguments, it must be followed by &quot;()&quot; in the function call. Otherwise, <b>Remind</b> will interpret it as a variable name, and probably not work correctly.</p>
<p>In the descriptions below, short forms are used to denote acceptable types for the arguments. The characters &quot;i&quot;, &quot;s&quot;, &quot;d&quot;, &quot;t&quot; and &quot;q&quot; denote <b>INT</b>, <b>STRING</b>, <b>DATE</b>, <b>TIME</b> and <b>DATETIME</b> arguments, respectively. If an argument can be one of several types, the characters are concatenated. For example, &quot;di_arg&quot; denotes an argument that can be a <b>DATE</b> or an <b>INT</b>. &quot;x_arg&quot; denotes an argument that can be of any type. The type of the argument is followed by an underscore and an identifier naming the argument.</p>
<p>The built-in functions are:</p>
<dl> 
<dt><b>_(s_message)</b></dt> 
<dd>Returns the translation table entry for <i>message</i>. If there is no such translation table entry, then returns <i>message</i> unmodified. For example, consider this sequence:</dd>
</dl> 
<pre>        TRANSLATE &quot;Goodbye&quot; &quot;Tot ziens&quot;
        SET a _(&quot;Goodbye&quot;)</pre>
<p>After those two lines have been executed, the variable <b>a</b> will be set to &quot;Tot ziens&quot;. See the section THE TRANSLATION TABLE for more information.</p>
<p>In the body of a reminder, the substitution sequence <b>%(</b><i>text</i><b>)</b> is (almost) the equivalent of <b>[_(&quot;</b><i>text</i><b>&quot;)]</b>. Therefore, the following reminders are almost equivalent:</p>

<pre>        REM MSG %(Goodbye)
        REM MSG [_(&quot;Goodbye&quot;)]</pre>
<p>The only difference is that if _(&quot;Goodbye&quot;) contains a <b>%</b> sign, then that result will be run through the substitution filter, whereas in the first reminder, it will not. That is because the second <b>REM</b> command performs expression pasting followed by a substitution filter pass, while the first one performs the translation as part of the substitution filter (and does not make a second substitution filter pass.)</p> <dl> 
<dt><b>abs(i_num)</b></dt> 
<dd>Returns the absolute value of <i>num</i>.</dd> 
<dt><b>access(s_file, si_mode)</b></dt> 
<dd>Tests the access permissions for the file <i>file</i>. <i>Mode</i> can be a string, containing a mix of the characters &quot;rwx&quot; for read, write and execute permission testing. Alternatively, <i>mode</i> can be a number as described in the UNIX <b><a href="/docs/linux/man/2-access/">access</a></b>(2) system call. The function returns 0 if the file can be accessed with the specified <i>mode</i>, and -1 otherwise.</dd> 
<dt><b>adawn([dq_date])</b></dt> 
<dd>Returns the time of &quot;astronomical dawn&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>. If a <i>datetime</i> object is supplied, only the date component is used.</dd> 
<dt><b>adusk([dq_date])</b></dt> 
<dd>Returns the time of &quot;astronomical twilight&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>.</dd> 
<dt><b>ampm(tq_time [,s_am [,s_pm [,i_lz]]])</b></dt> 
<dd>Returns a <b>STRING</b> that is the result of converting <i>time</i> (which is either a <b>TIME</b> or a <b>DATETIME</b> object) to &quot;AM/PM&quot; format. The optional arguments <i>am</i> and <i>pm</i> are the strings to append in the AM and PM case, respectively; they default to &quot;AM&quot; and &quot;PM&quot;. The optional argument <i>lz</i> specifies whether or not the hour should be padded to two digits with a leading zero. If <i>lz</i> is zero, then a leading 0 is not added; otherwise, the hour is padded out to two digits with a leading zero. If not supplied, <i>lz</i> defaults to zero.</dd>
</dl> <p>The function obeys the system variables $DateSep, $TimeSep and $DateTimeSep when formatting its output. Here are some examples of its output:</p>

<pre>        ampm(0:22)                 returns &quot;12:22AM&quot;
        ampm(17:45, &quot;am&quot;, &quot;pm&quot;)    returns &quot;5:45pm&quot;
        ampm(17:45, &quot;am&quot;, &quot;pm&quot;, 1) returns &quot;05:45pm&quot;
        ampm('2020-03-14@21:34')   returns &quot;2020-03-14@9:34PM&quot;</pre> <dl> 
<dt><b>ansicolor(i_red, i_green, i_blue [,i_bg [,i_clamp]])</b></dt> 
<dd>Returns a <b>STRING</b> that contains an ANSI escape sequence for changing the terminal text color. The parameters <i>red</i>, <i>green</i> and <i>blue</i> are integers from 0 to 255 specifying the value of the respective color component. As a special case, all three values can be -1, in which case the ANSI sequence &quot;ESC[0m&quot; is returned, which resets all text attributes to normal.</dd>
</dl> <p>The string returned by <b>ansicolor</b> depends on the color mode that <b>Remind</b> is running in, as specified by the <b>-@</b> option. If color mode is not enabled, then <b>ansicolor</b> always returns the empty string. Otherwise, it returns the escape sequence that best approximates the color according to the <b>-@</b> color mode.</p>
<p>The optional <i>bg</i> argument is either 0 or 1. If 0 (the default), then the foreground color is set. If 1, then the background color is set. Note that setting the background color only works in 256-color or true-color mode.</p>
<p>The optional <i>clamp</i> argument is either 0 or 1. If 0 (the default), then colors are not adjusted based on the terminal background color. If 1, then <b>Remind</b> attempts to adjust dark or bright colors so they have enough contrast to be visible in the terminal.</p>
<p>The first three arguments may alternatively be specified as a string consisting of three space-separated numbers, as in this example: &quot;128 128 0&quot;</p>
<p>As a special case, <b>ansicolor(&quot;&quot;)</b> is equivalent to <b>ansicolor(-1,-1,-1)</b> and returns the ANSI sequence to reset all text attributes to normal.</p>
<p>Note that inserting ANSI color sequences in calendar mode <i>will</i> <i>produce garbled results</i>. Therefore, we recommend defining functions such as the ones below that return the empty string in calendar mode:</p>

<pre>        IF $CalMode
            FSET fg(r,g,b) &quot;&quot;
            FSET bg(r,g,b) &quot;&quot;
        ELSE
            FSET fg(r,g,b) ansicolor(r,g,b)
            FSET bg(r,g,b) ansicolor(r,g,b,1)
        ENDIF
        REM [fg(255,0,0)][bg(64,64,64)]Red on Gray[fg(-1,-1,-1)] in agenda mode
        REM SPECIAL COLOR 0 255 0 Green in agenda and calendar mode</pre>
<p>If you use the <b>ansicolor</b> function, don't forget to reset the color back to normal with <b>ansicolor(-1,-1,-1)</b> or subsequent reminders will continue to be colored.</p> <dl> 
<dt><b>args(s_fname)</b></dt> 
<dd>Returns the number of arguments expected by the user-defined function <i>fname</i>, or -1 if no such user-defined function exists. Note that this function examines only user-defined functions, not built-in functions. Its main use is to determine whether or not a particular user-defined function has been defined previously. The <b>args()</b> function is available only in versions of <b>Remind</b> from 03.00.04 and up.</dd> 
<dt><b>asc(s_string)</b></dt> 
<dd>Returns an <b>INT</b> that is the ASCII code of the first byte in <i>string</i>. As a special case, <b>asc(&quot;&quot;)</b> returns 0. For UTF-8 strings, this will return the UTF-8 byte with which the string begins, which is not likely to be very useful.</dd> 
<dt><b>codepoint(s_string)</b></dt> 
<dd>Returns an <b>INT</b> that is the code point of the first character in <i>string</i>, treating multi-byte characters correctly. As a special case, <b>codepoint(&quot;&quot;)</b> returns 0.</dd> 
<dt><b>baseyr()</b></dt> 
<dd>Returns the &quot;base year&quot; that was compiled into <b>Remind</b> (normally 1990.) All dates are stored internally as the number of days since 1 January of <b>baseyr()</b>.</dd> 
<dt><b>catch(x_arg1, x_arg2)</b></dt> 
<dd>Evaluates <b>arg1</b> and if no error occurs, returns the resulting value. If an error occurs during the evaluation of <b>arg1</b>, evaluates and returns <b>arg2</b>. Note that <b>catch()</b> can only catch run-time <i>evaluation</i> errors. It cannot catch <i>syntax</i> errors.</dd>
</dl> <p>Here are some examples:</p>

<pre>catch(4/2, 33)  =&gt; 2, because 4/2 evaluates without error
catch(4/0, 33)  =&gt; 33, because 4/0 gives a divide-by-zero error
catch(2, 1/0)   =&gt; 2, and the second argument is not evaluated
catch(4/0, 1/0) results in a divide-by-zero error</pre>
<p>Note in the last example that catch does <i>not</i> protect you from errors in the evaluation of <b>arg2</b>.</p> <dl> 
<dt><b>catcherr()</b></dt> 
<dd>Returns a string representing the error message from the most recently-evaluated <b>catch()</b> function whose first argument yielded an error. Note that the error message is always in English even if <b>Remind</b> has been localized; this lets you reliably test the return value. Here are some examples:</dd>
</dl> 
<pre>    # No &quot;catch&quot; invocations yet:  sets a to &quot;Ok&quot;
    set a catcherr()
    # Sets b to &quot;oops&quot; and a to &quot;Division by zero&quot;
    set b catch(1/0, &quot;oops&quot;)
    set a catcherr()
    # Sets b to 1 and a to &quot;Division by zero&quot;.  The catch error
    # is never cleared by a non-error catch()
    set b catch(4-3, &quot;not-evaluated&quot;)
    set a catcherr()</pre> <dl> 
<dt><b>char(i_i1 [,i_i2...])</b></dt> 
<dd>This function can take any number of <b>INT</b> arguments. It returns a <b>STRING</b> consisting of the bytes specified by the arguments. It is easy to create invalid UTF-8 sequences; <b>char</b> does not check for this. Note that none of the arguments can be 0, unless there is only one argument. As a special case, <b>char(0)</b> returns &quot;&quot;.</dd> 
<dt><b>mbchar(i_i1 [,i_i2...])</b></dt> 
<dd>This function can take any number of <b>INT</b> arguments. It returns a <b>STRING</b> consisting of the characters specified by the arguments. Any codepoint may be supplied and a correct multi-byte character string will be returned. Note that none of the arguments can be 0, unless there is only one argument. As a special case, <b>mbchar(0)</b> returns &quot;&quot;. Additionally, no argument may be a negative number.</dd> 
<dt><b>choose(i_index, x_arg1 [,x_arg2...])</b></dt> 
<dd><b>Choose</b> must take at least two arguments, the first of which is an <b>INT</b>. If <i>index</i> is <i>n</i>, then the <i>n</i>th subsequent argument is returned. If <i>index</i> is less than 1, then <i>arg1</i> is returned. If <i>index</i> is greater than the number of subsequent arguments, then the last argument is returned. Examples:</dd>
</dl>

<pre>		<b>choose(0, &quot;foo&quot;, 1:13, 1000)</b> returns &quot;foo&quot;
		<b>choose(1, &quot;foo&quot;, 1:13, 1000)</b> returns &quot;foo&quot;
		<b>choose(2, &quot;foo&quot;, 1:13, 1000)</b> returns 1:13
		<b>choose(3, &quot;foo&quot;, 1:13, 1000)</b> returns 1000
		<b>choose(4, &quot;foo&quot;, 1:13, 1000)</b> returns 1000</pre> <p>Note that only the first argument and the chosen result are evaluated. Any non-chosen arguments will not be evaluated.</p> <dl> 
<dt><b>coerce(s_type, x_arg)</b></dt> 
<dd>This function converts <i>arg</i> to the specified <i>type</i>, if such conversion is possible. <i>Type</i> must be one of &quot;INT&quot;, &quot;STRING&quot;, &quot;DATE&quot;, &quot;TIME&quot; or &quot;DATETIME&quot; (case-insensitive). The conversion rules are as follows:</dd>
</dl> <p>If <i>arg</i> is already of the <i>type</i> specified, it is returned unchanged.</p>
<p>If <i>type</i> is &quot;STRING&quot;, then <i>arg</i> is converted to a string consisting of its printed representation.</p>
<p>If <i>type</i> is &quot;DATE&quot;, then an <b>INT</b> <i>arg</i> is converted by interpreting it as the number of days since 1 January <b>baseyr()</b>. A <b>STRING</b> <i>arg</i> is converted by attempting to read it as if it were a printed date. A <b>DATETIME</b> is converted to a date by dropping the time component. A <b>TIME</b> <i>arg</i> cannot be converted to a date.</p>
<p>If <i>type</i> is &quot;TIME&quot;, then an <b>INT</b> <i>arg</i> is converted by interpreting it as the number of minutes since midnight. A <b>STRING</b> <i>arg</i> is converted by attempting to read it as if it were a printed time. A <b>DATETIME</b> is converted to a time by dropping the date component. A <b>DATE</b> <i>arg</i> cannot be converted to a time.</p>
<p>If <i>type</i> is &quot;DATETIME&quot;, then an <b>INT</b> <i>arg</i> is converted by interpreting it as the number of minutes since midnight, 1 January <b>baseyr()</b>. A <b>STRING</b> is converted by attempting to read it as if it were a printed datetime. Other types cannot be converted to a datetime.</p>
<p>If <i>type</i> is &quot;INT&quot;, then <b>DATE</b>, <b>TIME</b> and <b>DATETIME</b> arguments are converted using the reverse of procedures described above. A <b>STRING</b> <i>arg</i> is converted by parsing it as an integer.</p> <dl> 
<dt><b>columns([s_arg])</b></dt> 
<dd>If called with no arguments, <b>columns()</b> behaves as follows: If either standard output or standard error is a TTY, returns the width of the terminal in columns. If neither standard output nor standard error is a TTY, attempts to open &quot;/dev/tty&quot; to obtain the terminal size. If this fails, returns -1.</dd>
</dl> <p>If called with a single string argument, <b>columns(str)</b> returns the number of columns <b>str</b> will occupy if printed to a terminal. ANSI color-changing sequences occupy zero columns whereas some Unicode characters occupy two columns. <b>columns(str)</b> takes all of that into account. Note that if <b>Remind</b> was compiled without Unicode support, <b>columns(str)</b> returns a type mismatch error.</p>
<p>The result of <b>columns(str)</b> may be less than, equal to, or greater than the result of <b>mbstrlen(str)</b>. This is because some Unicode characters are so-called combining characters that add one to the character length, but don't occupy any columns on their own. And other Unicode characters are double-width characters that add one to the character length, but two to the number of display columns.</p> <dl> 
<dt><b>const(x_arg)</b></dt> 
<dd>Evaluates <i>arg</i> and returns it, but also ensures that the result is marked &quot;constant&quot;. Use with caution; incorrect use could result in unwanted reminders being purged in Purge Mode. See also the section &quot;NON-CONSTANT EXPRESSIONS&quot;</dd> 
<dt><b>current()</b></dt> 
<dd>Returns the current date and time as a DATETIME object. This may be the actual date and time, or may be the date and time supplied on the command line.</dd> 
<dt><b>date(i_y, si_m, i_d)</b></dt> 
<dd>The <b>date()</b> function returns a <b>DATE</b> object with the year, month and day components specified by <i>y</i>, <i>m</i> and <i>d</i>. The month can be specified as an integer from 1 to 12, or a string that is the name of a month.</dd> 
<dt><b>datepart(dq_datetime)</b></dt> 
<dd>Returns a <b>DATE</b> object representing the date portion of <i>datetime</i>.</dd> 
<dt><b>datetime(args)</b></dt> 
<dd>The <b>datetime()</b> function can take anywhere from two to five arguments. It always returns a DATETIME generated from its arguments.</dd>
</dl> <p>If you supply two arguments, the first must be a DATE and the second a TIME.</p>
<p>If you supply three arguments, the first must be a DATE and the second and third must be INTs. The second and third arguments are interpreted as hours and minutes and converted to a TIME.</p>
<p>If you supply four arguments, they are interpreted as year, month, day and time. Year and day must be INTs. Month may be an INT from 0 to 12 or a string naming a month. Time must be a TIME.</p>
<p>Finally, if you supply five arguments, they must all be INTs and are interpreted as year, month, day, hour and minute. (Actually, month can also be a string that is the name of a month.)</p> <dl> 
<dt><b>dawn([dq_date])</b></dt> 
<dd>Returns the time of &quot;civil dawn&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>. If a <i>datetime</i> object is supplied, only the date component is used.</dd> 
<dt><b>day(dq_date)</b></dt> 
<dd>This function takes a <b>DATE</b> or <b>DATETIME</b> as an argument, and returns an <b>INT</b> that is the day-of-month component of <i>date</i>.</dd> 
<dt><b>daysinmon(si_m, i_y) or <b> daysinmon(dq_date)</b></b></dt> 
<dd>Returns the number of days in month <i>m</i> (1-12) of the year <i>y</i>. The first argument can either be an integer from 1 to 12, or a string that is the name of a month. If given a single DATE or DATETIME argument, returns the number of days in the month containing the argument.</dd> 
<dt><b>defined(s_var)</b></dt> 
<dd>Returns 1 if the variable named by <i>var</i> is defined, or 0 if it is not.</dd>
</dl>
<p>Note that <b>defined()</b> takes a <b>STRING</b> argument; thus, to check if variable X is defined, use:</p>
<pre>		defined(&quot;X&quot;)</pre>
<p>and not:</p>

<pre>		defined(X)</pre>
<p>The second example will attempt to evaluate X, and will return an error if it is undefined or not of type <b>STRING</b>.</p> <dl> 
<dt><b>dosubst(s_str [,d_date [,t_time]]) or<b> dosubst(s_str [,q_datetime])</b></b></dt> 
<dd>Returns a <b>STRING</b> that is the result of passing <i>str</i> through the substitution filter described earlier. The parameters <i>date</i> and <i>time</i> (or <i>datetime</i>) establish the effective trigger date and time used by the substitution filter. If <i>date</i> and <i>time</i> are omitted, they default to <b>today()</b> and <b>now()</b>.</dd>
</dl> <p>Note that if <i>str</i> does not end with &quot;%&quot;, a newline character will be added to the end of the result. Also, calling <b>dosubst()</b> with a <i>date</i> that is in the past (i.e., if <i>date</i> &lt; <b>today()</b>) will produce undefined results.</p>
<p><b>Dosubst()</b> is only available starting from version 03.00.04 of <b>Remind</b>.</p> <dl> 
<dt><b>dusk([dq_date])</b></dt> 
<dd>Returns the time of &quot;civil twilight&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>.</dd> 
<dt><b>easterdate([dqi_arg])</b></dt> 
<dd>If <i>arg</i> is an <b>INT</b>, then returns the date of Easter Sunday for the specified year. If <i>arg</i> is a <b>DATE</b> or <b>DATETIME</b>, then returns the date of the next Easter Sunday on or after <i>arg</i>. (The time component of a datetime is ignored.) If <i>arg</i> is omitted, then it defaults to <b>today()</b>.</dd>
</dl> <p>Note that <b>easterdate</b> computes the Western Easter. For the Orthodox Easter date, see <b>orthodoxeaster</b>.</p> <dl> 
<dt><b>escape(s_string [,i_add_quotes])</b></dt> 
<dd>Returns a <b>STRING</b> that is the same as the input string, but with all special characters backslashed-escaped. For example, the following command:</dd>
</dl> 
<pre>        set a escape(&quot;foo&quot; + char(10) + &quot;bar&quot;)</pre>
<p>will set a to &quot;foo\nbar&quot; where &quot;\n&quot; is the literal sequence &quot;\&quot; followed by &quot;n&quot;. This is useful if you want to compute a string in a pasted-in expression that <b>Remind</b> will then parse as a quoted string again, such as in a TRANSLATE command or an INFO clause.</p>
<p>If the optional <i>add_quotes</i> argument is supplied and is non-zero, then the return value from <b>escape</b> will include surrounding double-quotes.</p> <dl> 
<dt><b>eval(s_arg)</b></dt> 
<dd>Parses the string <i>arg</i> as an expression and evaluates it, returning the result. Note that any variable names in the parsed expression refer to global variables, not any local variables. For example, consider this:</dd>
</dl>
 <pre>        SET x 2
        FSET f(x) x + eval(&quot;1 + x&quot;)
        REM MSG F is [f(9)]</pre>
<p>The result will be &quot;F is 12&quot; because the reference to <i>x</i> inside the <b>eval()</b> argument refers to the <i>global</i> variable <i>x</i> and not the function argument.</p>
<p>Note that for safety, <b>RUN</b> is disabled during the evaluation of <b>eval()</b>, which means you can't use the <b>shell()</b> function from within an <b>eval()</b>.</p> <dl> 
<dt><b>evaltrig(s_trigger [,dq_start])</b></dt> 
<dd>Evaluates <i>trigger</i> as if it were a REM or IFTRIG trigger specification and returns the trigger date as a <b>DATE</b> (or as a <b>DATETIME</b> if there is an <b>AT</b> clause.) Returns a negative <b>INT</b> if no trigger could be computed.</dd>
</dl> <p>Normally, <b>evaltrig</b> finds a trigger date on or after today. If you supply the <i>start</i> argument, then it scans starting from there.</p>
<p>For example, the expression:</p>

<pre>  evaltrig(&quot;Mon 1&quot;, '2008-10-07')</pre>
<p>returns '2008-11-03', since that is the first date on or after 7 October 2008 that satisfies &quot;Mon 1&quot;.</p>
<p>If you want to see how many days it is from the first Monday in October, 2008 to the first Monday in November, 2008, use:</p>

<pre>  evaltrig(&quot;Mon 1&quot;, '2008-11-01') - evaltrig(&quot;Mon 1&quot;, '2008-10-01')</pre>
<p>and the answer is 28. The trigger argument to <b>evaltrig</b> can have all the usual trigger clauses (<b>OMIT</b>, <b>AT</b>, <b>SKIP</b>, etc.) but <i>cannot</i> have a <b>SATISFY</b>, <b>MSG</b>, etc. reminder-type clause.</p> <dl> 
<dt><b>filedate(s_filename)</b></dt> 
<dd>Returns the modification date of <i>filename</i>. If <i>filename</i> does not exist, or its modification date is before the year <b>baseyr()</b>, then 1 January of <b>baseyr()</b> is returned.</dd> 
<dt><b>filedatetime(s_filename)</b></dt> 
<dd>Returns the modification date and time of <i>filename</i>. If <i>filename</i> does not exist, or its modification date is before the year <b>baseyr()</b>, then midnight, 1 January of <b>baseyr()</b> is returned.</dd> 
<dt><b>filedir()</b></dt> 
<dd>Returns the directory that contains the current file being processed. It may be a relative or absolute pathname, but is guaranteed to be correct for use in an <b>INCLUDE</b> command as follows:</dd>
</dl>

<pre>		INCLUDE [filedir()]/stuff</pre>

<p>This includes the file &quot;stuff&quot; in the same directory as the current file being processed. Note that this workaround is no longer necessary because <b>DO stuff</b> will achieve the same goal.</p><p>Note that if the currently-processing reminders file was specified as a symbolic link, then <b>filedir()</b> returns the directory containing the symbolic link and <i>not</i> the directory containing the target of the symbolic link. You should avoid using symbolic links to files unless both the symbolic link and its target happen to be in the same directory.</p> <dl> 
<dt><b>filename()</b></dt> 
<dd>Returns (as a <b>STRING</b>) the name of the current file being processed by <b>Remind</b>. Inside included files, returns the name of the included file.</dd> 
<dt><b>getenv(s_envvar)</b></dt> 
<dd>Similar to the <b>getenv</b>(2) system call. Returns a string representing the value of the specified environment variable. Returns &quot;&quot; if the environment variable is not defined. Note that the names of environment variables are generally case-sensitive; thus, getenv(&quot;HOME&quot;) is not the same as getenv(&quot;home&quot;).</dd> 
<dt><b>hebdate(i_day, s_hebmon [,idq_yrstart [,i_jahr [,i_aflag]]])</b></dt> 
<dd>Support for Hebrew dates - see the section &quot;THE HEBREW CALENDAR&quot;</dd> 
<dt><b>hebday(dq_date)</b></dt> 
<dd>Support for Hebrew dates - see the section &quot;THE HEBREW CALENDAR&quot;</dd> 
<dt><b>hebmon(dq_date)</b></dt> 
<dd>Support for Hebrew dates - see the section &quot;THE HEBREW CALENDAR&quot;</dd> 
<dt><b>hebyear(dq_date)</b></dt> 
<dd>Support for Hebrew dates - see the section &quot;THE HEBREW CALENDAR&quot;</dd> 
<dt><b>hex(i_n)</b></dt> 
<dd>Returns a <b>STRING</b> that is the hexadecimal representation of <i>n</i>. There is no &quot;0x&quot; prefix and any letters in the returned value are uppper-case.</dd> 
<dt><b>hour(tq_time)</b></dt> 
<dd>Returns the hour component of <i>time</i>.</dd> 
<dt><b>htmlescape(s_str)</b></dt> 
<dd>Returns a modified copy of <i>str</i> where &quot;&lt;&quot; is replaced with &quot;&amp;lt;&quot;; &quot;&gt;&quot; is replaced with &quot;&amp;gt;&quot; and &quot;&amp;&quot; is replaced with &quot;&amp;amp;&quot;</dd> 
<dt><b>htmlstriptags(s_str)</b></dt> 
<dd>Returns a modified copy of <i>str</i> where HTML tags are stripped out. The stripping algorithm is fairly naive; the function starts stripping characters when it encounters a &quot;&lt;&quot; and it stops stripping when it encounters a &quot;&gt;&quot;.</dd> 
<dt><b>iif(x_test1, x_arg1, [x_test2, x_arg2,...], x_default)</b></dt> 
<dd>If <i>test1</i> is true, returns <i>arg1</i>. Otherwise, if <i>test2</i> is true, returns <i>arg2</i>, and so on. If all of the <i>test</i> arguments are false, returns <i>default</i>. Note that only those arguments needed to determine the final result are evaluated. This function accepts an odd number of arguments - note that prior to version 03.00.05 of <b>Remind</b>, it accepted 3 arguments only. The 3-argument version of <b>iif()</b> is compatible with previous versions of <b>Remind</b>.</dd> 
<dt><b>index(s_search, s_target [,i_start)</b></dt> 
<dd>Returns an <b>INT</b> that is the location of <i>target</i> in the string <i>search</i>. Note that <b>index</b> uses <i>byte</i> positions, not character positions, so should not be used on non-ASCII strings. Use <b>mbindex</b> for non-ASCII strings.</dd>
</dl> <p>The first byte of a string is numbered 1. If <i>target</i> does not exist in <i>search</i>, then 0 is returned.</p>
<p>The optional parameter <i>start</i> specifies the position in <i>search</i> at which to start looking for <i>target</i>.</p> <dl> 
<dt><b>mbindex(s_search, s_target [,i_start])</b></dt> 
<dd>Similar to <b>index()</b> but returns the <i>character</i> position rather than the <i>byte</i> position. Also, <i>start</i> is interpreted as a 1-based character index rather than a byte index.</dd> 
<dt><b>isany(arg1 [,arg2, ..., argN]);</b></dt> 
<dd>Returns 1 if the first argument <i>arg1</i> is equal to any of the subsequent arguments <i>arg2</i> through <i>argN</i>; returns 0 otherwise. Also returns 0 if called with only one argument.</dd>
</dl> <p>As an example, the following two expressions are equivalent:</p>

<pre>        (a == b) || (a == c) || (a == d) || (a == e)
        isany(a, b, c, d, e)</pre> <dl> 
<dt><b>isconst(x_any)</b></dt> 
<dd>Evaluates its argument and then <i>throws away</i> the value, returning 1 if the expression is constant or 0 if it is non-constant. Note that <b>isconst</b> does not take into account the context; if <i>arg</i> is a constant expression but evaluated in a non-constant context, <b>isconst</b> will still return 1. For details about constant vs. non-constant expressions, see the section &quot;NON-CONSTANT EXPRESSIONS&quot;</dd> 
<dt><b>isdst([d_date [,t_time]]) or<b> isdst(q_datetime)</b></b></dt> 
<dd>Returns a positive number if daylight saving time is in effect on the specified date and time. <i>Date</i> defaults to <b>today()</b> and <i>time</i> defaults to midnight.</dd>
</dl> <p>Note that this function is only as reliable as the C run-time library functions. It is available starting with version 03.00.07 of <b>Remind</b>.</p> <dl> 
<dt><b>isleap(idq_arg)</b></dt> 
<dd>Returns 1 if <i>arg</i> is a leap year, and 0 otherwise. <i>Arg</i> can be an <b>INT</b>, <b>DATE</b> or <b>DATETIME</b> object. If a <b>DATE</b> or <b>DATETIME</b> is supplied, then the year component is used in the test.</dd> 
<dt><b>isomitted(dq_date)</b></dt> 
<dd>Returns 1 if <i>date</i> is omitted, given the current global <b>OMIT</b> context. Returns 0 otherwise. (If a datetime is supplied, only the date part is used.) Note that any local <b>OMIT</b> or <b>OMITFUNC</b> clauses are <i>not</i> taken into account by this function.</dd> 
<dt><b>language()</b></dt> 
<dd>Returns a <b>STRING</b> naming the compiled-in language supported by <b>Remind</b>. <b>Remind</b> used to support compiled-in support for other languages, but now all localization is done at run-time. As such, this function always returns &quot;English&quot;. However, the expression <b>_(&quot;LANGID&quot;)</b> returns the two-character ISO 639 language code of any language pack in effect, assuming the language pack author has written the localization correctly!</dd> 
<dt><b>localtoutc(q_datetime)</b></dt> 
<dd>Given a <b>DATETIME</b> object interpreted in the local time zone, return a <b>DATETIME</b> object that expresses the same time in UTC.</dd> 
<dt><b>lower(s_string)</b></dt> 
<dd>Returns a <b>STRING</b> with all upper-case bytes in <i>string</i> converted to lower-case. <b>Note:</b> This function works correctly only for ASCII strings. If you are using Unicode characters outside the ASCII set, use <b>mblower</b> instead.</dd> 
<dt><b>mblower(s_string)</b></dt> 
<dd>Returns a <b>STRING</b> with all upper-case characters in <i>string</i> converted to lower-case. This function works correctly on any Unicode string.</dd> 
<dt><b>max(x_arg1 [,x_arg2...)</b></dt> 
<dd>Can take any number of arguments, and returns the maximum. The arguments can be of any type, but must all be of the same type. They are compared as with the &gt; operator.</dd> 
<dt><b>min(x_arg1 [,x_arg2...)</b></dt> 
<dd>Can take any number of arguments, and returns the minimum. The arguments can be of any type, but must all be of the same type. They are compared as with the &lt; operator.</dd> 
<dt><b>minsfromutc([d_date [,t_time]]) or<b> minsfromutc(q_datetime)</b></b></dt> 
<dd>Returns the number of minutes from Universal Time Coordinated (formerly GMT) to local time on the specified date and time. <i>Date</i> defaults to <b>today()</b> and <i>time</i> defaults to midnight. If local time is before UTC, the result is negative. Otherwise, the result is positive.</dd>
</dl> <p>Note that this function is only as reliable as the C run-time library functions. It is available starting with version 03.00.07 of <b>Remind</b>.</p> <dl> 
<dt><b>minute(tq_time)</b></dt> 
<dd>Returns the minute component of <i>time</i>.</dd> 
<dt><b>mon(dqis_arg)</b></dt> 
<dd>If <i>arg</i> is of <b>DATE</b> or <b>DATETIME</b> type, returns a string that names the month component of the date. If <i>arg</i> is an <b>INT</b> from 1 to 12, returns a string that names the month. If <i>arg</i> is a <b>STRING</b>, returns the name of the month. This last case might sound silly, but for example:</dd>
</dl> 
<pre>             mon(&quot;Mar&quot;)</pre>
<p>will return &quot;March&quot;, the full name of the month.</p> <dl> 
<dt><b>monnum(dq_date) or <b>monnum(s_str)</b></b></dt> 
<dd>Returns an <b>INT</b> from 1 to 12, representing the month component of <i>date</i>. If a <b>STRING</b> is supplied rather than a <b>DATE</b> or <b>DATETIME</b>, then if <i>str</i> is a valid month name (or minimum 3-character abbreviation of a month name) then the corresponding month number is returned. If <i>str</i> is not a valid month name, then an error occurs.</dd> 
<dt><b>moondate(i_phase [,d_date [,t_time]]) or<b> moondate(i_phase, q_datetime)</b></b></dt> 
<dd>This function returns the date of the first occurrence of the phase <i>phase</i> of the moon on or after <i>date</i> and <i>time</i>. <i>Phase</i> can range from 0 to 3, with 0 signifying new moon, 1 first quarter, 2 full moon, and 3 third quarter. If <i>date</i> is omitted, it defaults to <b>today()</b>. If <i>time</i> is omitted, it defaults to midnight.</dd>
</dl> <p>For example, the following returns the date of the next full moon:</p>

<pre>		SET fullmoon moondate(2)</pre> <dl> 
<dt><b>moontime(i_phase [,d_date [,t_time]]) or<b> moontime(i_phase, q_datetime)</b></b></dt> 
<dd>This function returns the time of the first occurrence of the phase <i>phase</i> of the moon on or after <i>date</i> and <i>time</i>. <i>Phase</i> can range from 0 to 3, with 0 signifying new moon, 1 first quarter, 2 full moon, and 3 third quarter. If <i>date</i> is omitted, it defaults to <b>today()</b>. If <i>time</i> is omitted, it defaults to midnight. <b>Moontime()</b> is intended to be used in conjunction with <b>moondate()</b>. The <b>moondate()</b> and <b>moontime()</b> functions are accurate to within a couple of minutes of the times in &quot;Old Farmer's Almanac&quot; for Ottawa, Ontario.</dd>
</dl> <p>For example, the following returns the date and time of the next full moon:</p>

<pre>		MSG Next full moon at [moontime(2)] on [moondate(2)]</pre> <dl> 
<dt><b>moondatetime(i_phase [,d_date [,t_time]]) or<b> moondatetime(i_phase, q_datetime)</b></b></dt> 
<dd>This function is similar to <b>moondate</b> and <b>moontime</b>, but returns a DATETIME result.</dd> 
<dt><b>moonphase([d_date [,t_time]]) or<b> moonphase(q_datetime)</b></b></dt> 
<dd>This function returns the phase of the moon on <i>date</i> and <i>time</i>, which default to <b>today()</b> and midnight, respectively. The returned value is an integer from 0 to 359, representing the phase of the moon in degrees. 0 is a new moon, 180 is a full moon, 90 is first-quarter, etc.</dd> 
<dt><b>moonrise([d_date])</b></dt> 
<dd>This function returns a DATETIME result giving the date and time of the first moonrise on or after midnight on <i>date</i>. If <i>date</i> is not supplied, it defaults to <b>today()</b>.</dd>
</dl> <p>Note that it is not uncommon for a day to have no moonrise, so the date part of the return value may not be the same as the <i>date</i> argument. So if you want a calendar of moonrise times, you could use something like this:</p>

<pre>    SET mr moonrise()
    IF datepart(mr) == today()
        REM NOQUEUE [mr] MSG Moon rises at %3.
    ELSE
        REM MSG No moonrise today
    ENDIF</pre> <dl> 
<dt><b>moonrisedir([d_date])</b></dt> 
<dd>This function returns an INT result giving the direction from which the moon will rise on the first moonrise on or after midnight on <i>date</i>. If <i>date</i> is not supplied, it defaults to <b>today()</b>. The return value ranges from 0 to 359, where 0 is North, 90 is East, 180 is South and 270 is West.</dd> 
<dt><b>moonset([d_date])</b></dt> 
<dd>This function is analogous to <b>moonrise()</b> but returns the DATETIME of the next moonset on or after midnight on <i>date</i>.</dd> 
<dt><b>moonsetdir([d_date])</b></dt> 
<dd>This function is analogous to <b>moonrisedir()</b> but returns the direction of moonset.</dd> 
<dt><b>multitrig(s_trig1 [,s_trig2, [... s_trigN]])</b></dt> 
<dd><b>multitrig</b> evaluates each string as a trigger, similar to <b>evaltrig</b>, and returns the <i>earliest</i> trigger date that is on or after <b>today()</b>. <b>multitrig</b> is similar to <b>trig</b> but has the following difference:</dd>
</dl> <p><b>trig</b> returns the <i>first</i> trigger date that would have triggered today, whereas <b>multitrig</b> returns the <i>earliest</i> trigger date later than today, regardless of whether it would have triggered today.</p>
<p>If no trigger can be computed that is later than <b>today()</b>, then <b>multitrig</b> returns 1990-01-01.</p>
<p>Consider the following examples, assuming that today is Sunday, 24 March 2024:</p>

<pre>   # Returns 1990-01-01 because neither would trigger today
   SET a trig(&quot;Mon&quot;, &quot;Wed&quot;)
   # Returns 2024-03-25 because it's the earlier trigger date
   SET a multitrig(&quot;Mon&quot;, &quot;Wed&quot;)
   # Returns 2024-03-27 because it's the first that would trigger today
   SET a trig(&quot;Wed +3&quot;, &quot;Mon +3&quot;)
   # Returns 2024-03-25 because it's the earlier trigger date
   SET a multitrig(&quot;Wed +3&quot;, &quot;Mon +3&quot;)
   # Returns 1990-01-01 because all triggers have expired
   SET a multitrig(&quot;2000&quot;, &quot;2022&quot;, &quot;1998&quot;, &quot;2023&quot;)</pre>
<p>In general, <b>multitrig</b> works better with the <b>Remind</b> algorithm than <b>trig</b> and should be used most of the time. As an example, this reminder is issued at the end of each quarter:</p>

<pre>        REM [multitrig(&quot;Mar 31&quot;, &quot;Jun 30&quot;, &quot;Sep 30&quot;, &quot;Dec 31&quot;)] +7 MSG \
        %&quot;End of [ord($Tm/3)] quarter%&quot; is %b.</pre>
<p>If you want the last working day of each quarter, you could use:</p>

<pre>        PUSH-OMIT-CONTEXT
        OMIT Sat Sun
        REM [multitrig(&quot;Mar ~1&quot;, &quot;Jun ~1&quot;, &quot;Sep ~1&quot;, &quot;Dec ~1&quot;)] +7 MSG \
        %&quot;Last working day of [ord($Tm/3)] quarter%&quot; is %b.
        POP-OMIT-CONTEXT</pre>
<p>Note that unlike <b>evaltrig</b>, <b>multitrig</b> always returns a <b>DATE</b> and never a <b>DATETIME</b>. Including an <b>AT</b> clause in a trigger supplied to <b>multitrig</b> will result in an error.</p> <dl> 
<dt><b>ndawn([dq_date])</b></dt> 
<dd>Returns the time of &quot;nautical dawn&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>. If a <i>datetime</i> object is supplied, only the date component is used.</dd> 
<dt><b>ndusk([dq_date])</b></dt> 
<dd>Returns the time of &quot;nautical twilight&quot; on the specified <i>date</i>. If <i>date</i> is omitted, defaults to <b>today()</b>.</dd> 
<dt><b>nonomitted(dq_start, dq_end [, i_step] [,s_wkday...])</b></dt> 
<dd>This function returns the number of <i>non-</i>omitted days between <i>start</i> and <i>end</i>. If <i>start</i> is non-omitted, then it is counted. <i>end</i> is never counted.</dd>
</dl> <p>Note that if <i>end</i> is less than <i>start</i>, the arguments are effectively swapped, so counting always begins from the older date.</p>
<p>If the third argument to <b>nonomitted</b> is an <b>INT</b>, then it must be greater than zero, and is considered to be the <i>step</i> by which <b>nonomitted</b> counts. For example the following expression:</p>

<pre>        nonomitted('2023-07-01', '2023-07-29', 7)</pre>
<p>returns the number of non-omitted Saturdays from 2023-07-01 up to (but not including) 2023-07-29. (Both 2023-07-01 and 2023-07-29 are Saturdays.)</p>
<p>If no <i>step</i> argument is supplied, then a step of 1 is used.</p>
<p>In addition to using the global OMIT context, you can supply additional arguments that are names of weekdays to be omitted. However, in a <b>REM</b> command, any local <b>OMITFUNC</b> clause is <i>not</i> taken into account by this function.</p>
<p>For example, the following line sets a to 11 (assuming no global OMITs):</p>

<pre>	set a nonomitted('2007-08-01', '2007-08-16', &quot;Sat&quot;, &quot;Sun&quot;)</pre>
<p>because Thursday, 16 August 2007 is the 11th working day (not counting Saturday and Sunday) after Wednesday, 1 August 2007.</p>
<p><b>nonomitted</b> has various uses. For example, many schools run on a six-day cycle and the day number is not incremented on holidays. Suppose the school year starts with Day 1 on 4 September 2007. The following reminder will label day numbers in a calendar:</p>

<pre>   IF today() &gt;= '2007-09-04'
       set daynum nonomitted('2007-09-04', today(), &quot;Sat&quot;, &quot;Sun&quot;)
       REM OMIT SAT SUN SKIP CAL Day [(daynum % 6) + 1]
   ENDIF</pre>
<p>Obviously, the answer you get from <b>nonomitted</b> depends on the global OMIT context. If you use movable OMITs, you may get inconsistent results.</p>
<p>Here is a more complex use for <b>nonomitted</b>. My garbage collection follows two interleaved 14-day cycles: One Friday, garbage and paper recycling (&quot;Black Box&quot;) are collected. The next Friday, garbage and plastic recycling (&quot;Blue Box&quot;) are collected. If any of Monday-Friday is a holiday, collection is delayed until the Saturday. Here's a way to encode these rules:</p>

<pre>   fset _garbhol(x) wkdaynum(x) == 5 &amp;&amp; nonomitted(x-4, x+1) &lt; 5
   REM 12 November 1999 *14 AFTER OMITFUNC _garbhol MSG Black Box
   REM 19 November 1999 *14 AFTER OMITFUNC _garbhol MSG Blue Box</pre>
<p>Here's how it works: The _garbhol(x) user-defined function returns 1 if and only if (1) <i>x</i> is a Friday and (2) there is at least one OMITted day from the previous Monday up to and including the Friday.</p>
<p>The first REM statement sets up the 14-day black-box cycle. The AFTER keyword makes it move collection to the Saturday if _garbhol returns 1. The second REM statement sets up the 14-day blue-box cycle with a similar adjustment made by AFTER in conjunction with _garbhol.</p> <dl> 
<dt><b>nonconst(x_arg)</b></dt> 
<dd>Returns the argument <i>arg</i> unchanged, but forces the expression to be considered <i>non-constant</i>. For details, see the section &quot;NON-CONSTANT EXPRESSIONS&quot;</dd> 
<dt><b>now()</b></dt> 
<dd>Returns the current system time, as a <b>TIME</b> type. This may be the actual time, or a time supplied on the command line. Note that in Calendar Mode, <b>now()</b> always returns 00:00.</dd> 
<dt><b>ord(i_num)</b></dt> 
<dd>Returns a string that is the ordinal number <i>num</i>. For example, <b>ord(2)</b> returns &quot;2nd&quot;, and <b>ord(213)</b> returns &quot;213th&quot;.</dd>
</dl> <p>In order to help with localization, if you define a function called <b>ordx</b> that takes a single parameter, then calling <b>ord</b>(<i>n</i>) invokes <b>ordx</b>(<i>n</i>) and returns whatever it does. During the callback to <b>ordx</b>, <b>RUN</b> will be disabled.</p> <dl> 
<dt><b>orthodoxeaster([dqi_arg])</b></dt> 
<dd>If <i>arg</i> is an <b>INT</b>, then returns the date of Orthodox Easter Sunday for the specified year. If <i>arg</i> is a <b>DATE</b> or <b>DATETIME</b>, then returns the date of the next Orthodox Easter Sunday on or after <i>arg</i>. (The time component of a datetime is ignored.) If <i>arg</i> is omitted, then it defaults to <b>today()</b>.</dd>
</dl> <p>Note that <b>orthodoxeaster</b> computes the Orthodox Easter. For the Western Easter date, see <b>easterdate</b>.</p> <dl> 
<dt><b>ostype()</b></dt> 
<dd>Returns &quot;UNIX&quot;. <b>Remind</b> used to run on OS/2 and MS-DOS, but does not any longer.</dd> 
<dt><b>pad(x_arg, s_padstr, i_len [, i_right])</b></dt> 
<dd>Converts the first argument <i>arg</i> to a string if necessary, and then if it is shorter than <i>len</i> bytes, pads to to <i>len</i> bytes using as many copies (including partial copies) of <i>padstr</i> as necessary. By default, the string is left-padded, but if <i>right</i> is supplied and non-zero, the string will be right-padded.</dd>
</dl> <p>Here are some examples:</p>

<pre>    pad(3, &quot;0&quot;, 2)        --&gt;  &quot;03&quot;
    pad(465, &quot;0&quot;, 2)      --&gt;  &quot;465&quot;
    pad(&quot;foo&quot;, &quot; &quot;, 5)    --&gt;  &quot;  foo&quot;
    pad(&quot;foo&quot;, &quot; &quot;, 5, 1) --&gt;  &quot;foo  &quot;
    pad(&quot;foo&quot;, &quot;bar&quot;, 11) --&gt;  &quot;barbarbafoo&quot;</pre> 
<dl> 
<dt><b>mbpad(x_arg, s_padstr, i_len [, i_right])</b></dt> 
<dd>This is the multibyte counterpart to <b>pad</b>. The length is specified in characters rather than bytes. Use <b>mbpad</b> rather than <b>pad</b> if either of the strings contains non-ASCII characters.</dd> 
<dt><b>plural(i_num [,s_str1 [,s_str2]])</b></dt> 
<dd>Can take from one to three arguments. If one argument is supplied, returns &quot;s&quot; if <i>num</i> is not 1, and &quot;&quot; if <i>num</i> is 1.</dd>
</dl> <p>If two arguments are supplied, returns <i>str1</i> + &quot;s&quot; if <i>num</i> is not 1. Otherwise, returns <i>str1</i>.</p>
<p>If three arguments are supplied, returns <i>str1</i> if <i>num</i> is 1, and <i>str2</i> otherwise.</p> <dl> 
<dt><b>psmoon(i_phase [,i_size [,s_note [,i_notesize]]])</b></dt> 
<dd>[DEPRECATED] Returns a <b>STRING</b> consisting of PostScript code to draw a moon in the upper-left hand corner of the calendar box. <i>Phase</i> specifies the phase of the moon, and is 0 (new moon), 1 (first quarter), 2 (full moon) or 3 (third quarter). If <i>size</i> is specified, it controls the radius of the moon in PostScript units (1/72 inch.) If it is not specified or is negative, the size of the day-number font is used.</dd>
</dl>

<p>For example, the following four lines place moon symbols on the PostScript calendar:</p>
<pre>		REM [moondate(0)] PS [psmoon(0)]
		REM [moondate(1)] PS [psmoon(1)]
		REM [moondate(2)] PS [psmoon(2)]
		REM [moondate(3)] PS [psmoon(3)]</pre>
<p>If <i>note</i> is specified, the text is used to annotate the moon display. The font is the same font used for calendar entries. If <i>notesize</i> is given, it specifies the font size to use for the annotation, in PostScript units (1/72 inch.) If <i>notesize</i> is not given, it defaults to the size used for calendar entries. (If you annotate the display, be careful not to overwrite the day number -- <b>Remind</b> does not check for this.) For example, if you want the time of each new moon displayed, you could use this in your reminder script:</p>

<pre>	REM [moondate(0)] PS [psmoon(0, -1, moontime(0)+&quot;&quot;)]</pre>
<p>Note how the time is coerced to a string by concatenating the null string.</p> <dl> 
<dt><b>psshade(i_gray)</b> or <b>psshade(i_red, i_green, i_blue)</b></dt> 
<dd>[DEPRECATED] Returns a <b>STRING</b> that consists of PostScript commands to shade a calendar box. <i>Num</i> can range from 0 (completely black) to 100 (completely white.) If three arguments are given, they specify red, green and blue intensity from 0 to 100. Here's an example of how to use this:</dd>
</dl> 
<pre>		REM Sat Sun PS [psshade(95)]</pre>
<p>The above command emits PostScript code to lightly shade the boxes for Saturday and Sunday in a PostScript calendar.</p>
<p>Note that <b>psmoon</b> and <b>psshade</b> are deprecated; instead you should use the SPECIAL SHADE and SPECIAL MOON reminders as described in &quot;Out-of-Band Reminders.&quot;</p> <dl> 
<dt><b>realcurrent()</b></dt> 
<dd>Returns (as a DATETIME) the true date and time of day as provided by the operating system. This is in contrast to <b>current()</b>, which may return a time supplied on the command line.</dd> 
<dt><b>realnow()</b></dt> 
<dd>Returns the true time of day as provided by the operating system. This is in contrast to <b>now()</b>, which may return a time supplied on the command line, or 00:00 in Calendar Mode.</dd> 
<dt><b>realtoday()</b></dt> 
<dd>Returns the date as provided by the operating system. This is in contrast to <b>Remind</b>'s concept of &quot;today&quot;, which may be changed if it is running in calendar mode, or if a date has been supplied on the command line.</dd> 
<dt><b>rows()</b></dt> 
<dd>If either standard output or standard error is a TTY, returns the height of the terminal in rows. If neither standard output nor standard error is a TTY, attempts to open &quot;/dev/tty&quot; to obtain the terminal size. If this fails, returns -1.</dd> 
<dt><b>sgn(i_num)</b></dt> 
<dd>Returns -1 if <i>num</i> is negative, 1 if <i>num</i> is positive, and 0 if <i>num</i> is zero.</dd> 
<dt><b>shell(s_cmd [,i_maxlen])</b></dt> 
<dd>Executes <i>cmd</i> as a system command, and returns the first 511 characters of output resulting from <i>cmd</i>. Any whitespace character in the output is converted to a space. Note that if <b>RUN</b> <b>OFF</b> has been executed, or the <b>-r</b> command-line option has been used, <b>shell()</b> will result in an error, and <i>cmd</i> will not be executed.</dd>
</dl> <p>When <b>shell</b> runs <i>cmd</i>, it arranges for <i>cmd</i>'s standard input file descriptor to be connected to /dev/null.</p>
<p>If <i>maxlen</i> is specified, then <b>shell()</b> returns the first <i>maxlen</i> characters of output (rather than the first 511). If <i>maxlen</i> is specified as a negative number, then it defaults to the value of the system variable <b>$MaxStringLen</b>.</p> <dl> 
<dt><b>shellescape(s_str)</b></dt> 
<dd>Returns <i>str</i> with all shell metacharacters such as &quot; &quot;, &quot;*&quot;, etc escaped with a backslash. For example:</dd>
</dl>

<pre>        SET a shellescape(&quot;a b*? c&amp;d$e&quot;)</pre> <p>will set <b>a</b> to:</p> 
<pre>        &quot;a\ b\*\?\ c\&amp;d\$e&quot;</pre>

<dl> 
<dt><b>slide(d_start, i_amt [, i_step] [,s_wkday...])</b></dt> 
<dd>This function is the inverse of <b>nonomitted</b>. It adds <i>amt</i> (which can be negative) chunks of <i>step</i> days to <i>start</i>, <i>not counting omitted days</i>. If <i>step</i> is not supplied, then it is assumed to be 1. Note that only every <i>step</i>th day is tested to see if it is omitted. The optional <i>wkday</i> arguments are additional weekday names to omit.</dd>
</dl> <p>Consider this example:</p>

<pre>	OMIT 14 May 2009
	SET a slide('2009-05-13', 5, &quot;Sat&quot;, &quot;Sun&quot;)</pre>
<p>In this case, <i>a</i> is set to 2009-05-21. That's because we slide forward by 5 days, not including Thursday, May 14 or Saturday and Sunday, May 16 and 17. You can go backwards, too, so:</p>

<pre>	OMIT 14 May 2009
	SET a slide('2009-05-21', -5, &quot;Sat&quot;, &quot;Sun&quot;)</pre>
<p>takes <i>a</i> back to 2009-05-13.</p>
<p>Now consider this example:</p>

<pre>        OMIT 14 May 2009
        SET a slide('2009-05-07', 2, 7)</pre>
<p>This sets <i>a</i> to '2009-05-28' because we skip ahead two weeks, not counting a week where the day we land on happens to be omitted. Contrast with this:</p>

<pre>        OMIT 13 May 2009
        SET a slide('2009-05-07', 2, 7)</pre>
<p>which sets <i>a</i> to '2009-05-21'. Although 2009-05-13 is omitted, we don't &quot;land&quot; on it as we step forward in chunks of 7 days, so we never see that it is omitted.</p> <dl> 
<dt><b>soleq(i_which [, dqi_start])</b></dt> 
<dd>The <b>soleq</b> function computes solstices and equinoxes. The <i>which</i> parameter ranges from 0 to 3, and specifies which event we are interested in: 0 is the March equinox; 1 is the June solstice; 2 is the September equinox and 3 is the December solstice.</dd>
</dl> <p>The optional <i>start</i> parameter can either be an integer specifying the year of the event we are interested in, or a <b>DATE</b> or <b>DATETIME</b> object; if the latter, then <b>soleq</b> returns the first event on or after the date part of the <i>start</i> parameter (it ignores the time component if <i>start</i> is a <b>DATETIME</b>.) If <i>start</i> is not supplied, then it defaults to <b>today()</b>.</p>
<p>The return value of <b>soleq()</b> is a <b>DATETIME</b> object specifying the date and time of the solstice or equinox in the local time zone. It should be accurate to within 3 minutes or so in the worst case.</p>
<p>See the included file <b>$SysInclude/seasons.rem</b> for examples of how to use <b>soleq()</b>.</p> <dl> 
<dt><b>stdout()</b></dt> 
<dd>Returns a string representing where Remind's standard output is going. The return values are one of the following: &quot;TTY&quot; if standard-output is a terminal, &quot;BLOCKDEV&quot; if it is a block device (very unlikely), &quot;CHARDEV&quot; if it is a character device (e.g., /dev/null), &quot;DIR&quot; if it is a directory (very unlikely), &quot;PIPE&quot; if it is a pipe or FIFO, &quot;SYMLINK&quot; if it is a symlink (very unlikely), &quot;SOCKET&quot; if it is a socket, or &quot;UNKNOWN&quot; if it could not be determined.</dd>
</dl> <p>The purpose of <b>stdout()</b> is mostly to distinguish between TTY and non-TTY output; you may wish to change or disable colors if the output is not going to a TTY.</p> <dl> 
<dt><b>strlen(s_str)</b></dt> 
<dd>Returns the length of <i>str</i> in bytes. If the length of <i>str</i> is too large to represent as an integer, emits a &quot;Number too high&quot; error. Note that <b>strlen</b> returns the number of <i>bytes</i> in the string, not the number of <i>characters</i>. These numbers are the same for ASCII strings, but may be different for UTF-8 strings.</dd> 
<dt><b>mbstrlen(str)</b></dt> 
<dd>Similar to <b>strlen</b>, but returns the length of the string in <i>characters</i> rather than <i>bytes</i> and is thus safe for use on multi-byte strings.</dd> 
<dt><b>substr(s_str, i_start [,i_end])</b></dt> 
<dd>Returns a <b>STRING</b> consisting of all bytes in <i>str</i> from <i>start</i> up to and including <i>end</i>. Bytes are numbered from 1. If <i>end</i> is not supplied, then it defaults to the length of <i>str</i>. Because <b>substr</b> uses <i>byte</i> indexes rather than <i>character</i> indexes, it should not be used on multi-byte strings.</dd> 
<dt><b>mbsubstr(s_str, i_start [,i_end])</b></dt> 
<dd>Similar to <b>substr</b> but uses <i>character</i> indexes rather than <i>byte</i> indexes, and is thus safe for use on multi-byte strings.</dd> 
<dt><b>sunrise([dq_date])</b></dt> 
<dd>Returns a <b>TIME</b> indicating the time of sunrise on the specified <i>date</i> (default <b>today()</b>.) In high latitudes, there may be no sunrise on a particular day, in which case <b>sunrise()</b> returns the <b>INT</b> 0 if the sun never sets, or 1440 if it never rises.</dd> 
<dt><b>sunset([dq_date])</b></dt> 
<dd>Returns a <b>TIME</b> indicating the time of sunset on the specified <i>date</i> (default <b>today()</b>.) In high latitudes, there may be no sunset on a particular day, in which case <b>sunset()</b> returns the <b>INT</b> 0 if the sun never rises, or 1440 if it never sets.</dd>
</dl> <p>The functions <b>sunrise()</b> and <b>sunset()</b> are based on an algorithm in &quot;Almanac for Computers for the year 1978&quot; by L. E. Doggett, Nautical Almanac Office, USNO. They require the latitude and longitude to be specified by setting the appropriate system variables. (See &quot;System Variables&quot;.) The sun functions should be accurate to within about 4 minutes for latitudes lower than 60 degrees. The functions are available starting from version 03.00.07 of <b>Remind</b>.</p> <dl> 
<dt><b>time(i_hr, i_min)</b></dt> 
<dd>Creates a <b>TIME</b> with the hour and minute components specified by <i>hr</i> and <i>min</i>.</dd> 
<dt><b>timepart(tq_datetime)</b></dt> 
<dd>Returns a <b>TIME</b> object representing the time portion of <i>datetime</i>.</dd> 
<dt><b>timezone([dq_datetime])</b></dt> 
<dd>Returns a string representing the local time zone name of the given <b>DATETIME</b>. If no argument is supplied, <b>Remind</b> uses the value of <b>current()</b>. If a <b>DATE</b> rather than <b>DATETIME</b> is supplied, <b>Remind</b> uses a time part of 00:00.</dd> 
<dt><b>today()</b></dt> 
<dd>Returns <b>Remind</b>'s notion of &quot;today.&quot; This may be the actual system date, or a date supplied on the command line, or (in Calendar Mode) the date of the calendar entry currently being computed.</dd> 
<dt><b>trig(s_1 [,s_2, ...])</b></dt> 
<dd>For each string argument s_<i>n</i>, <b>trig</b> evaluates s_<i>n</i> as if it were a REM or IFTRIG trigger specification. If the trigger would trigger today, then the trigger date is returned and no further triggers are evaluated. If none of the triggers would trigger today, then the zero date 1990-01-01 is returned.</dd>
</dl>
<p><b>trig</b> also has a zero-argument form; this returns the trigger date of the <i>most recent</i> <b>trig</b> function that returned a non-zero trigger date.</p><p><b>trig</b> can be used to make more sophisticated versions of <b>IFTRIG</b>. For example, if you have meetings every Monday in June and July, and you want warnings 3 days in advance, you could use:</p>

<pre>    REM [trig(&quot;Mon Jun +3&quot;, &quot;Mon July +3&quot;)] +3 MSG Meeting %b</pre>
<p>NOTE: We need to repeat the +3 delta outside of the <b>trig</b> function for advance warning to work properly. This is because <b>trig</b> returns a date constant (the trigger date) and the REM command does not know the details of <b>trig</b>'s arguments.</p>
<p>Note that because <b>Remind</b> has short-circuit logical operators, something like:</p>

<pre>    SET a trig(&quot;Mon +7&quot;) || trig(&quot;Fri +7&quot;)</pre>
<p>would set the value of trig() to the date of the following Monday. Because trig(&quot;Mon +7&quot;) always returns true, the logical-OR operator does not bother evaluating trig(&quot;Fri +7&quot;) which therefore does not set <b>trig()</b>.</p>
<p><b>Important Note</b>: Because <b>trig()</b> always returns an absolute date, it will <b>not</b> work properly with a <b>SATISFY</b> clause. Consider this reminder:</p>

<pre>    REM [trig(&quot;Mar&quot;, &quot;Apr&quot;)] SATISFY [$Td == 15] MSG 15 Mar or April</pre>
<p>If we run <b>Remind</b> on 5 March 2022, we might expect the trigger date to be calculated as 15 March 2022... but that's not what happens. Instead, the <b>trig</b> function is evaluated first, and it returns 2022-03-05. So as far as <b>Remind</b> is concerned, the REM statement becomes:</p>

<pre>    REM 2022-03-05 SATISFY [$Td == 15] MSG 15 Mar or April</pre>
<p>and the SATISFY expression is never true. So: <i>Do not mix</i> <i>trig() and SATISFY</i>.</p> <dl> 
<dt><b>trigdate()</b></dt> 
<dd>Returns the calculated trigger date of the last <b>REM</b> or <b>IFTRIG</b> command. If used in the <i>body</i> of a <b>REM</b> command, returns that command's trigger date. If the most recent <b>REM</b> command did not yield a computable trigger date, returns the integer 0.</dd> 
<dt><b>trigdatetime()</b></dt> 
<dd>Similar to trigdate(), but returns a <b>DATETIME</b> if the most recent triggerable <b>REM</b> command had an <b>AT</b> clause. If there was no <b>AT</b> clause, returns a <b>DATE</b>. If no trigger could be computed, returns the integer 0. See &quot;MULTI-DAY EVENTS&quot; for more information.</dd> 
<dt><b>trigeventstart()</b></dt> 
<dd>Returns a <b>DATETIME</b> representing the start of the most recent triggerable <b>REM</b> command that had an <b>AT</b> clause. For events without a <b>DURATION</b> or that do not span multiple days, returns the same as <b>trigdatetime()</b>. If the <b>REM</b> command did not have an <b>AT</b> clause, returns the integer -1 (and differs from <b>trigdatetime()</b> in this respect.) See &quot;MULTI-DAY EVENTS&quot; for more information.</dd> 
<dt><b>trigeventstarttz()</b></dt> 
<dd>Similar to <b>trigeventstart()</b> but returns the DATETIME in the time zone specified by a TZ clause, if one was present. If no TZ clause was present, returns the same value as <b>trigeventstart()</b>.</dd> 
<dt><b>trigeventduration()</b></dt> 
<dd>Returns a <b>TIME</b> representing the duration of the most recent triggerable <b>REM</b> command that had an <b>AT</b> and a <b>DURATION</b> clause. If the event does not span multiple days, returns the same thing as <b>trigduration()</b>. If the <b>REM</b> command lacked an <b>AT</b> or <b>DURATION</b> clause, returns -1. See &quot;MULTI-DAY EVENTS&quot; for more information.</dd> 
<dt><b>trigback()</b></dt> 
<dd>Returns the &quot;back&quot; amount of the last <b>REM</b> or <b>IFTRIG</b> command. Returns a positive integer N if the &quot;back&quot; is of the form -N, or a negative integer if it is of the form --N. If there is no &quot;back&quot;, then returns 0.</dd> 
<dt><b>trigbase()</b></dt> 
<dd>Returns the &quot;base&quot; date of the last <b>REM</b> or <b>IFTRIG</b> command. If the trigger specification includes <i>all three</i> of day, month and year, then the base date is the date formed from those components. If the trigger specification lacks one of those components, then 0 is returned.</dd>
</dl> <p>Here is an example of how <b>trigbase()</b> might be used:</p>

<pre>        REM 2025-05-05 *7 UNTIL 2025-05-26 \
           MSG Meeting: week #[(trigdate() - trigbase())/trigrep()+1]</pre>
<p>On 2025-05-05, it would print: &quot;Meeting: week #1&quot;. On 2025-05-12, it would print: &quot;Meeting: week #2&quot; and so on.</p> <dl> 
<dt><b>trigdelta()</b></dt> 
<dd>Returns the &quot;delta&quot; amount of the last <b>REM</b> or <b>IFTRIG</b> command. Returns a positive integer N if the &quot;delta&quot; is of the form +N, or a negative integer if it is of the form ++N. If there is no &quot;delta&quot;, then returns 0.</dd> 
<dt><b>trigtimedelta()</b></dt> 
<dd>Similar to <b>trigdelta()</b>, but returns the delta used in the <b>AT</b> clause of a timed reminder.</dd> 
<dt><b>trigrep()</b></dt> 
<dd>Returns the &quot;repeat&quot; amount of the last <b>REM</b> or <b>IFTRIG</b> command. Returns a positive integer N if the &quot;repeat&quot; is of the form *N. If there is no &quot;repeat&quot;, then returns 0.</dd> 
<dt><b>trigtimerep()</b></dt> 
<dd>Similar to <b>trigrep()</b>, but returns the repeat used in the <b>AT</b> clause of a timed reminder.</dd> 
<dt><b>trigtz()</b></dt> 
<dd>If a <b>TZ</b> clause was used in the last <b>REM</b> or <b>IFTRIG</b> command, returns the time zone name. Otherwise returns the empty string.</dd> 
<dt><b>trigduration()</b></dt> 
<dd>Returns (as a TIME type) the <b>DURATION</b> parameter of a timed reminder. If there is no <b>DURATION</b> parameter, returns the integer -1. See &quot;MULTI-DAY EVENTS&quot; for more information.</dd> 
<dt><b>trigpriority()</b></dt> 
<dd>Returns the <b>PRIORITY</b> of the last <b>REM</b> or <b>IFTRIG</b> command.</dd> 
<dt><b>triguntil()</b></dt> 
<dd>Returns (as a <b>DATE</b> type) the <b>UNTIL</b> parameter of the last <b>REM</b> or <b>IFTRIG</b> command. If there was no <b>UNTIL</b> parameter, returns the integer -1. If there is a <b>THROUGH</b> parameter, that will be returned by <b>triguntil()</b> since &quot;THROUGH yyyy-mm-dd&quot; is simply syntactic sugar for &quot;*1 UNTIL yyyy-mm-dd&quot;.</dd> 
<dt><b>trigscanfrom()</b></dt> 
<dd>Returns (as a <b>DATE</b> type) the <b>SCANFROM</b> parameter of the last <b>REM</b> or <b>IFTRIG</b> command. If there was no <b>SCANFROM</b> parameter, returns the integer -1. Note that <b>FROM</b> and <b>SCANFROM</b> interact; a reminder that has a &quot;FROM yyyy-mm-dd&quot; parameter will act as if it has a <b>SCANFROM</b> parameter whose value is the maximum of &quot;yyyy-mm-dd&quot; and today.</dd> 
<dt><b>trigfrom()</b></dt> 
<dd>Returns (as a <b>DATE</b> type) the <b>FROM</b> parameter of the last <b>REM</b> or <b>IFTRIG</b> command. If there was no <b>FROM</b> parameter, returns the integer -1.</dd> 
<dt><b>triginfo(s_header)</b></dt> 
<dd>Returns a <b>STRING</b> that is the INFO item associated with the header <i>header</i>. The header should <i>not</i> contain a colon. Header name comparisons are case-insensitive.</dd>
</dl> <p>For example, the following will assign &quot;At home&quot; to the variable a and the empty string to variable b:</p>

<pre>        REM INFO &quot;Location: At home&quot; MSG test
        SET a triginfo(&quot;location&quot;)
        SET b triginfo(&quot;no_such_header&quot;)</pre> <dl> 
<dt><b>trigistodo()</b></dt> 
<dd>Returns 1 if the last REM command was a <b>TODO</b> type or 0 if not.</dd> 
<dt><b>trigcompletethrough()</b></dt> 
<dd>Returns a <b>DATE</b> object that is the COMPLETE-THROUGH date of the most recent <b>REM</b> command. If there was no COMPLETE-THROUGH date, returns the <b>INT</b> 0.</dd> 
<dt><b>trigmaxoverdue()</b></dt> 
<dd>Returns an <b>INT</b> that is the MAX-OVERDUE value of the most recent <b>REM</b> command. If there was no MAX-OVERDUE clause, returns -1.</dd> 
<dt><b>trigger(d_date [,t_time [,i_utcflag]]) or<b> trigger(q_datetime [,i_utcflag])</b></b></dt> 
<dd>Returns a string suitable for use in a <b>REM</b> command or a <b>SCANFROM</b> or UNTIL clause, allowing you to calculate trigger dates in advance. Note that in earlier versions of <b>Remind</b>, <b>trigger</b> was required to convert a date into something the <b>REM</b> command could consume. However, in this version of <b>Remind</b>, you can omit it. Normally, the <i>date</i> and <i>time</i> are the local date and time; however, if <i>utcflag</i> is non-zero, the <i>date</i> and <i>time</i> are interpreted as UTC times, and are converted to local time. Examples:</dd>
</dl> <p> <br/> trigger('1993/04/01')</p>
<p>returns &quot;1 April 1993&quot;,</p>
<p> <br/> trigger('1994/08/09', 12:33)</p>
<p>returns &quot;9 August 1994 AT 12:33&quot;, as does:</p>
<p> <br/> trigger('1994/08/09@12:33').</p>
<p>Finally:</p>
<p> <br/> trigger('1994/12/01', 03:00, 1)</p>
<p>returns &quot;30 November 1994 AT 22:00&quot; for EST, which is 5 hours behind UTC. The value for your time zone may differ.</p>
<p><b>trigger()</b> will <i>never</i> return a date earlier than &quot;1 January 1990&quot; even if the UTC flag dictates that it should. So do not use it for reminders before about 2 January 1990 in your local time zone. I do not anticipate this restriction being a real problem.</p> <dl> 
<dt><b>trigtags()</b></dt> 
<dd>Returns a comma-separated list of the TAGs associated with the most recent <b>REM</b> command that was triggered. Returns the empty string if there were no TAGs. If there are multiple tags, they are each separated by a single comma, not a comma and a space.</dd> 
<dt><b>trigtime()</b></dt> 
<dd>Returns the time of the last <b>REM</b> command with an <b>AT</b> clause <i>in the system default time zone</i>. If the last <b>REM</b> did not have an <b>AT</b> clause, returns the integer 0. If a <b>REM</b> command has an <b>AT</b> clause with a <b>DURATION</b>, then you can compute the end time as <b>trigtime() + trigduration()</b>.</dd> 
<dt><b>trigtimetz()</b></dt> 
<dd>Similar to <b>trigtime()</b> but returns the time in the time zone specified by a TZ clause, if one was present. If no TZ clause was present, returns the same value as <b>trigtime()</b>.</dd> 
<dt><b>trigvalid()</b></dt> 
<dd>Returns 1 if the value returned by <b>trigdate()</b> is valid for the most recent <b>REM</b> command, or 0 otherwise. Sometimes <b>REM</b> commands cannot calculate a trigger date. For example, the following <b>REM</b> command can never be triggered:</dd>
</dl>

<pre>		REM Mon OMIT Mon SKIP MSG Impossible!</pre>
<dl> 
<dt><b>typeof(x_arg)</b></dt> 
<dd>Returns &quot;STRING&quot;, &quot;INT&quot;, &quot;DATE&quot;, &quot;TIME&quot; or &quot;DATETIME&quot;, depending on the type of <i>arg</i>.</dd> 
<dt><b>tzconvert(q_datetime, s_srczone [,s_dstzone])</b></dt> 
<dd>Converts <b>datetime</b> from the time zone named by <b>srczone</b> to the time zone named by <b>dstzone</b>. If <b>srczone</b> is the empty string, then the default system time zone is used as the source zone. If <b>dstzone</b> is omitted or is the empty string, the default system time zone is used as the destination zone. The return value is a DATETIME. Time zone names are system-dependent; consult your operating system for legal values. Here is an example:</dd>
</dl> 
<pre>    tzconvert('2007-07-08@01:14', &quot;Canada/Eastern&quot;, &quot;Canada/Pacific&quot;)
          returns
    2007-07-07@22:14</pre>
<p>If your system includes the directory /usr/share/zoneinfo, <b>Remind</b> will warn you if you use an invalid time zone name for <b>srczone</b> or <b>dstzone</b>. To suppress these warnings, add a &quot;!&quot; to the beginning of the time zone name.</p> <dl> 
<dt><b>upper(s_string)</b></dt> 
<dd>Returns a <b>STRING</b> with all lower-case bytes in <i>string</i> converted to upper-case. <b>Note:</b> This function works correctly only for ASCII strings. If you are using Unicode characters outside the ASCII set, use <b>mbupper</b> instead.</dd> 
<dt><b>mbupper(s_string)</b></dt> 
<dd>Returns a <b>STRING</b> with all lower-case characters in <i>string</i> converted to upper-case. This function works correctly on any Unicode string.</dd> 
<dt><b>utctolocal(q_datetime)</b></dt> 
<dd>Given a <b>DATETIME</b> object interpreted in UTC, return a <b>DATETIME</b> object that expresses the same time in the local time zone.</dd> 
<dt><b>value(s_varname [,x_default])</b></dt> 
<dd>Returns the value of the specified variable. For example, value(&quot;X&quot;+&quot;Y&quot;) returns the value of variable XY, if it is defined. If XY is not defined, an error results.</dd>
</dl> <p>However, if you supply a second argument, it is returned if the <i>varname</i> is not defined. The expression value(&quot;XY&quot;, 0) will return 0 if XY is not defined, and the value of XY if it is defined. Note that <b>value</b> evaluates the second argument lazily; it is <i>not</i> evaluated if <i>varname</i> is defined.</p> <dl> 
<dt><b>version()</b></dt> 
<dd>Returns a string specifying the version of <b>Remind</b>. For version 06.02.10, returns &quot;06.02.10&quot;. It is guaranteed that as new versions of <b>Remind</b> are released, the value returned by <b>version()</b> will strictly increase, according to the rules for string ordering.</dd> 
<dt><b>weekno([dq_date, [i_wkstart, [i_daystart]]])</b></dt> 
<dd>Returns the week number of the year. If no arguments are supplied, returns the ISO 8601 week number for <b>today()</b>. If one argument <i>date</i> is supplied, then returns the ISO 8601 week number for that date. If two arguments are supplied, then <i>wkstart</i> must range from 0 to 6, and represents the first day of the week (with 0 being Sunday and 6 being Saturday.). If <i>wkstart</i> is not supplied, then it defaults to 1. If the third argument <i>daystart</i> is supplied, then it specifies when Week 1 starts. If <i>daystart</i> is less than or equal to 7, then Week 1 starts on the first <i>wkstart</i> on or after January <i>daystart</i>. Otherwise, Week 1 starts on the first <i>wkstart</i> on or after December <i>daystart</i>. If omitted, <i>daystart</i> defaults to 29 (following the ISO 8601 definition.)</dd> 
<dt><b>wkday(dqi_arg)</b></dt> 
<dd>If <i>arg</i> is a <b>DATE</b> or <b>DATETIME</b>, returns a string representing the day of the week of the date. If <i>arg</i> is an <b>INT</b> from 0 to 6, returns the corresponding weekday (&quot;Sunday&quot; to &quot;Saturday&quot;).</dd> 
<dt><b>wkdaynum(dq_date) or <b>wkdaynum(s_str)</b></b></dt> 
<dd>Returns a number from 0 to 6 representing the day-of-week of the specified <i>date</i>. (0 represents Sunday, and 6 represents Saturday.) If a <b>STRING</b> is supplied, then if <i>str</i> is a valid weekday name (or minimum 3-character abbreviation thereof) then the corresponding weekday number is returned. If <i>str</i> is not a valid weekday name, then an error occurs.</dd> 
<dt><b>year(dq_date)</b></dt> 
<dd>Returns a <b>INT</b> that is the year component of <i>date</i>.  </dd>
</dl> <h2>MACHINES WITH A 32-BIT TIME_T TYPE</h2>
<p>Internally, the standard C library represents times as a <b>time_t</b> type. This is a signed integer type that counts seconds since midnight, 1 January 1970 UTC. If the <b>time_t</b> type is only 32 bits in size, then the C library cannot represent times after 19 January 2038 at 03:14:07 UTC.</p>
<p>To work around this limitation, <b>Remind</b> will &quot;fold&quot; years greater than 2037 to a smaller year that begins on the same day and has the same number of days. This results in a year that's very likely to have the same daylight saving rules as the original year, unless the rules have changed in the interim (in which case the rule change could not even be represented on a 32-bit machine, so it's moot.)</p>
<p><b>Remind</b> then does UTC-to-local or local-to-UTC conversions with the folded year, and then post-conversion corrects it back. This should give correct results for astronomical functions and conversions between local and UTC time, providing the daylight saving time rules have not changed between the folded year and the original year.</p>
<p>Note that the $FoldYear system variable is no longer that useful; <b>Remind</b> <i>always</i> folds years if it's necessary on a 32-bit system. You can set $FoldYear to 1 to force <b>Remind</b> to fold years even on a 64-bit system, but that's useful only for testing and not for production.</p>
 <h2>MULTI-DAY EVENTS</h2>
<p>If you specify a start time with <b>AT</b> and a duration with <b>DURATION</b>, you can create events that span multiple days. Consider these two REM statements:</p>

<pre>    REM 1991-02-13 AT 16:00 DURATION 72:00 MSG 72-hour event
    REM 1991-02-13 THROUGH 1991-02-16 AT 16:00 MSG Four events</pre>
<p>The first statement creates a <i>single</i> event that starts on 13 February 1991 at 16:00 and runs through 16 February 1991 at 16:00</p>
<p>The second statements creates <i>four separate</i> events that start at 16:00 on 13, 14, 15 and 16 February 1991 and have indefinite duration.</p>
<p><b>Remind</b> handles multi-day events specially. These are the rules:</p>
<p>On the <i>first</i> day of a multi-day event, <b>trigdatetime()</b> will return the starting date and time of the event, and <b>trigduration()</b> will return the original DURATION.</p>
<p>On each <i>subsequent</i> day of a multi-day event, <b>trigdatetime()</b> will return midnight on the day in question, and <b>trigduration()</b> will return the <i>remaining</i> duration. Consider this example:</p>

<pre>    #!/bin/sh
    remind - 12 feb 1991 '*6' &lt;&lt;'EOF'
    BANNER %
    REM 1991-02-13 AT 16:00 DURATION 72:00 SATISFY 1
    set a trigdatetime()
    set b trigduration()
    set c trigeventstart()
    set d trigeventduration()
    MSG now=[today()] dt=[a] dur=[b] estart=[c] edur=[d]%
    EOF</pre>
<p>The output is:</p>

<pre>now=1991-02-12 dt=1991-02-13@16:00 dur=72:00 estart=1991-02-13@16:00 edur=72:00
now=1991-02-13 dt=1991-02-13@16:00 dur=72:00 estart=1991-02-13@16:00 edur=72:00
now=1991-02-14 dt=1991-02-14@00:00 dur=64:00 estart=1991-02-13@16:00 edur=72:00
now=1991-02-15 dt=1991-02-15@00:00 dur=40:00 estart=1991-02-13@16:00 edur=72:00
now=1991-02-16 dt=1991-02-16@00:00 dur=16:00 estart=1991-02-13@16:00 edur=72:00
now=1991-02-17 dt=1991-02-13@16:00 dur=72:00 estart=-1 edur=-1</pre>
<p>As you see, the <b>trigdatetime()</b> and <b>trigduration()</b> functions return the start time and duration of the <i>remaining</i> portion of a multi-day event, whereas <b>trigeventstart</b> and <b>trigeventduration</b> always return the original start and duration of the multi-day event. Note also that the return value for expired reminders is not reliable; the fact that <b>trigeventstart</b> and <b>trigeventduration</b> return -1 in that case is an implementation artifact.</p>
<p><b>SELF-OVERLAPPING EVENTS</b></p>
<p>A multi-day event has the possibility of &quot;overlapping itself&quot;. When this happens, <b>Remind</b> prefers the <i>later</i> event (only one copy of an event is ever triggered for a given date.) Consider this example:</p>

<pre>   #!/bin/sh
   remind - '*5' 10 Feb 1991 &lt;&lt;'EOF'
   BANNER %
   REM MON at 0:00 DURATION 192:0 MSG [today()] [trigeventstart()] [trigduration()]%
   EOF</pre>
<p>The output is:</p>

<pre>   1991-02-10 1991-02-04@00:00 48:00
   1991-02-11 1991-02-11@00:00 192:00
   1991-02-12 1991-02-11@00:00 168:00
   1991-02-13 1991-02-11@00:00 144:00
   1991-02-14 1991-02-11@00:00 120:00</pre>
<p>Although the event from 1991-02-04 still has 24 hours left on 1991-02-11, the fresh occurrence on 1991-02-11 takes precedences and is the one that is triggered.</p>
<p>I do not recommend constructing self-overlapping multi-day events.</p> <h2>EXPRESSION PASTING</h2>
<p>An extremely powerful feature of <b>Remind</b> is its macro capability, or &quot;expression pasting.&quot;</p>
<p>In almost any situation where <b>Remind</b> is not expecting an expression, you can &quot;paste&quot; an expression in. To do this, surround the expression with square brackets. For example:</p>

<pre>	REM [mydate] MSG foo</pre>
<p>This evaluates the expression &quot;mydate&quot;, where &quot;mydate&quot; is presumably some pre-computed variable, and then &quot;pastes&quot; the result into the command-line for the parser to process.</p>
<p>If you want a literal &quot;[&quot; character for some reason, simply use &quot;[[&quot;. For example:</p>

<pre>        REM MSG Here are [[square] brackets!</pre>

<p>A formal description of this is: When <b>Remind</b> encounters a &quot;pasted-in&quot; expression, it evaluates the expression, and coerces the result to a <b>STRING</b>. It then substitutes the string for the pasted-in expression, and continues parsing. Note, however, that expressions are evaluated only once, not recursively. Thus, writing:</p>

<pre>	[&quot;[a+b]&quot;]</pre>
<p>causes <b>Remind</b> to read the token &quot;[a+b]&quot;. It does not interpret this as a pasted-in expression.</p>
<p>You can use expression pasting almost anywhere. However, there are a few exceptions:</p>
<dl> 
<dt>o</dt> 
<dd>If <b>Remind</b> is expecting an expression, as in the <b>SET</b> command, or the <b>IF</b> command, you should <b>not</b> include square brackets. For example, use:</dd>
</dl>

<pre>		SET a 4+5</pre><p>and not:</p><pre>		SET a [4+5]</pre>
<dl> 
<dt>o</dt> 
<dd>You cannot use expression pasting for the first token on a line. For example, the following will not work:</dd>
</dl>

<pre>		[&quot;SET&quot;] a 1</pre> <p>This restriction is because <b>Remind</b> must be able to unambiguously determine the first token of a line for the flow-control commands (to be discussed later.)</p>
<p>In fact, if <b>Remind</b> cannot determine the first token on a line, it assumes that it is a <b>REM</b> command. If expression-pasting is used, <b>Remind</b> assumes it is a <b>REM</b> command. Thus, the following three commands are equivalent:</p>

<pre>		REM 12 Nov 1993 AT 13:05 MSG BOO!
		12 Nov 1993 AT 13:05 MSG BOO!
		[12] [&quot;Nov &quot; + 1993] AT [12:05+60] MSG BOO!</pre> <dl> 
<dt>o</dt> 
<dd>You cannot use expression-pasting to determine the type (<b>MSG</b>, <b>CAL</b>, etc.) of a <b>REM</b> command. You can paste expressions before and after the <b>MSG</b>, etc. keywords, but cannot do something like this:</dd>
</dl> 
<pre>        REM [&quot;12 Nov 1993 AT 13:05 &quot; + &quot;MSG&quot; + &quot; BOO!&quot;]</pre>
<p>However, as an escape hatch, the sequence <b>SPECIAL</b> <i>type</i> means the same thing as just <i>type</i> where <i>type</i> is one of MSG, MSF, RUN, CAL, PS and PSFILE. This lets you do something like this:</p>

<pre>        SET type &quot;MSG&quot;
        REM 12 Nov 2024 SPECIAL [type] Hello</pre>
<p>You can use this to control the types of your reminders based on variables you set, how <b>Remind</b> is invoked, etc.</p> <p><b>COMMON PITFALLS WITH EXPRESSION PASTING</b></p>
<p>Remember that extra spaces are not inserted when an expression is pasted. Thus, something like:</p>

<pre>	REM[expr]MSG[expr]</pre>
<p>will probably fail.</p>
<p>If you use an expression to calculate a <i>delta</i> or <i>back</i>, ensure that the result is a positive number. Something like:</p>

<pre>	REM +[mydelta] Nov 12 1993 MSG foo</pre>
<p>will fail if <i>mydelta</i> happens to be negative.</p> <h2>FLOW CONTROL COMMANDS</h2>
<p><b>Remind</b> has commands that control the flow of a reminder script. Normally, reminder scripts are processed sequentially. However, <b>IF</b> and related commands allow you to process files conditionally, and skip sections that you don't want interpreted.</p>
<p><b>THE IF COMMAND</b></p>
<p>The <b>IF</b> command has the following form:</p>

<pre>	IF expr
		t-command
		t-command...
	ELSE
		f-command
		f-command...
	ENDIF</pre>
<p>Note that the commands are shown indented for clarity. Also, the <b>ELSE</b> portion can be omitted. <b>IF</b> commands can be nested up to a depth of 64, across <i>all</i> levels of INCLUDE.</p>
<p>If the <i>expr</i> evaluates to a non-zero <b>INT</b>, a <b>DATE</b> that is not 1990-01-01, a <b>TIME</b> that is not 00:00, a <b>DATETIME</b> that is not 1990-01-01@00:00, or a non-null <b>STRING</b>, then the <b>IF</b> portion is considered true, and the <i>t-commands</i> are executed. If <i>expr</i> evaluates to zero or null, then the <i>f-commands</i> (if the <b>ELSE</b> portion is present) are executed.</p>
<p>Examples:</p>

<pre>	IF defined(&quot;want_hols&quot;)
		INCLUDE /usr/share/remind/holidays
	ENDIF
	IF today() &gt; '1992/2/10'
		set missed_ap &quot;You missed it!&quot;
	ELSE
		set missed_ap &quot;Still have time...&quot;
	ENDIF</pre>
<p><b>THE IFTRIG COMMAND</b></p>
<p>The <b>IFTRIG</b> command is similar to an <b>IF</b> command, except that it computes a trigger (as in the <b>REM</b> command), and evaluates to true if a corresponding <b>REM</b> command would trigger. Examples:</p>

<pre>	IFTRIG 1 Nov
		; Executed on 1 Nov
	ELSE
		; Executed except on 1 Nov
	ENDIF
	IFTRIG 1 -1 OMIT Sat Sun +4
		; Executed on last working day of month,
		; and the 4 working days preceding it
	ELSE
		; Executed except on above days
	ENDIF</pre>
<p>Note that the <b>IFTRIG</b> command computes a trigger date, which can be retrieved with the <b>trigdate()</b> function. You can use all of the normal trigger components, such as <b>UNTIL</b>, <i>delta</i>, etc. in the <b>IFTRIG</b> command. However, you cannot use a type specifier such as <b>CAL</b>, <b>MSG</b> or <b>SATISFY</b>; attempting to do so yields a parse error.</p> <h2>USER-DEFINED FUNCTIONS</h2>
<p>In addition to the built-in functions, <b>Remind</b> allows you to define your own functions. The <b>FSET</b> command does this for you:</p>
<p><b>FSET</b> <i>fname</i>(<i>args</i>) <i>expr</i></p>
<p><i>Fname</i> is the name of the function, and follows the convention for naming variables. <i>Args</i> is a comma-separated list of arguments, and <i>expr</i> is an expression. <i>expr</i> is not evaluated at the time the function is defined; instead, it is evaluated each time the function is called. <i>Args</i> can be empty, in which case you define a function taking no parameters. Here are some examples:</p>

<pre>	FSET double(x) 2*x
	FSET yeardiff(date1, date2) year(date1) - year(date2)
	FSET since(x) ord($Ty - x)</pre>
<p>The last function is useful in birthday reminders. For example:</p>

<pre>	REM 1 Nov +12 MSG Dean's [since(1984)] birthday is %b.</pre>
<p>Dean was born in 1984. The above example, on 1 November 1992, would print:</p>

<pre>	Dean's 8th birthday is today.</pre>
<p>Similarly, the function is useful in anniversary reminders. For example:</p>

<pre>        REM 4 June MSG [since(1989)] anniversary of the Tienanmen Square massacre</pre>
<p>Notes:</p>
<dl> 
<dt>o</dt> 
<dd>If you access a variable in <i>expr</i> that is not in the list of arguments, the global value (if any) is used.</dd> 
<dt>o</dt> 
<dd>Function and parameter names are significant to 64 characters.</dd> 
<dt>o</dt> 
<dd>The <b>value()</b> function <i>always</i> accesses the global value of a variable, even if it has the same name as an argument. For example:</dd>
</dl> 
<pre>		fset func(x) value(&quot;x&quot;)
		set x 1
		set y func(5)</pre>
<p>The above sequence sets y to 1, which is the global value of x.</p> <dl> 
<dt>o</dt> 
<dd>User-defined functions may call other functions, including other user-defined functions. Recursive calls are allowed, but they must terminate (for example, by using a short-circuit operator or function that breaks the recursion) or an error will result after a certain maximum number of recursive calls (by default, 1000.)</dd> 
<dt>o</dt> 
<dd>If a user-defined function has the same name as a built-in function, it is ignored and the built-in function is used. To prevent conflicts with future versions of <b>Remind</b> (which may define more built-in functions), you may wish to name all user-defined functions beginning with an underscore.</dd> 
<dt>o</dt> 
<dd>If a user-defined function is defined in a context where <b>RUN</b> is disabled, then whenever that function is called, <b>RUN</b> will be disabled during its evaluation, <i>even if</i> it is called from a context where <b>RUN</b> is enabled.  </dd>
</dl>
<p>To delete a user-defined function, use <b>FUNSET</b>. This takes a space-separated list of user-defined functions to delete. For example, after the command:</p>

<pre>        FUNSET myfunc1 otherfunc thirdfunc</pre>
<p>it is guaranteed that no user-defined functions named myfunc1, otherfunc or thirdfunc will exist. <b>Remind</b> does not issue an error if you try to <b>FUNSET</b> a nonexistent user-defined function; it simply does nothing in that case.</p>
<p>You can rename a user-defined function with <b>FRENAME</b>. This takes two names: An old name and a new name. Consider this command:</p>

<pre>        FRENAME func_a func_b</pre>
<p>If <i>func_a</i> does not exist, the command unsets <i>func_b</i> if it is defined. However, if <i>func_a</i> exists, then it is renamed to <i>func_b</i>, and <i>func_a</i> is no longer defined. If <i>func_b</i> was defined prior to the <b>FRENAME</b> command, then that old definition is lost.</p>
<p>If either argument to the <b>FRENAME</b> command is the name of a built-in function, the command fails with an error message and does nothing.</p>
<p>If you define a user-defined function and then later on redefine it, <b>Remind</b> will issue a warning. If you do not want this warning, then use <b>FUNSET</b> to remove the existing definition before you redefine the function. Alternatively, you can use a &quot;-&quot; token before the function name to suppress &quot;redefined function&quot; warnings, as in the following example:</p>

<pre>        FSET - f(x) 2*x
        # You must have space before and after the &quot;-&quot;
        # This will NOT work:
        # FSET -f(x) 2*x</pre> <h2>SAVING AND RESTORING FUNCTIONS</h2>
<p>Occasionally, it is useful to redefine a function for a specific block of reminders, but to restore its original definition at the end of that block. Just as with variables, functions can be pushed onto and popped off an internal stack. Here is an example:</p>

<pre>        PUSH-FUNCS msgprefix
        FSET msgprefix(x) &quot;My new prefix: &quot;
        INCLUDE block_of_reminders.rem
        POP-FUNCS</pre>
<p>The file <b>block_of_reminders.rem</b> would be executed with the <b>msgprefix</b> function defined above. After the POP-FUNCS <b>msgprefix</b> would be restored to its previous definition if it had one, or simply unset if it was not previously defined.</p>
<p>The command PUSH-FUNCS takes a space-separated list of function names. All of the named user-defined functions will be saved to an internal stack. You can even push names that are not defined as any function.</p>
<p>After a function name has been pushed, <b>Remind</b> will not issue a warning if you redefine it, because presumably the purpose of pushing it in the first place is to redefine it.</p>
<p>The command POP-FUNCS restores the definitions of all the user-defined functions in the corresponding PUSH-FUNCS command. If undefined functions were pushed onto the stack, then POP-FUNCS makes those functions undefined again. Here's one more example:</p>

<pre>        FUNSET a
        FSET b(x) 2*x
        REM MSG [b(3)]   # Outputs 6
        PUSH-FUNCS a b
        FSET a(x) 22*x
        FSET b(x) 3*x
        REM MSG [a(3)] [b(3)] # Outputs 66 9
        POP-FUNCS
        REM MSG [a(3)]   # Undefined function &quot;a&quot;
        REM MSG [b(3)]   # Outputs 6</pre> <h2>PRECISE SCHEDULING</h2>
<p>The <b>WARN</b> keyword allows precise control over advance warning in a more flexible manner than the <i>delta</i> mechanism. It should be followed by the name of a user-defined function, <i>warn_function</i>.</p>
<p>If a <i>warn_function</i> is supplied, then it must take one argument of type <b>INT</b>. <b>Remind</b> ignores any delta, and instead calls <i>warn_function</i> successively with the arguments 1, 2, 3, ...</p>
<p><i>Warn_function</i>'s return value <i>n</i> is interpreted as follows:</p>
<dl> 
<dt>o</dt> 
<dd>If <i>n</i> is positive, then the reminder is triggered exactly <i>n</i> days before its trigger date.</dd> 
<dt>o</dt> 
<dd>If <i>n</i> is negative, then it is triggered <i>n</i> days before its trigger date, <i>not counting</i> <b>OMIT</b>ted days.</dd>
</dl>
<p>As an example, suppose you wish to be warned of American Independence Day 5, 3, and 1 days in advance. You could use this:</p>

<pre>	FSET _wfun(x) choose(x, 5, 3, 1, 0)
	REM 4 July WARN _wfun MSG American Independence Day is %b.</pre>
<p><b>NOTES</b></p>
<dl> 
<dt>1</dt> 
<dd>If an error occurs during the evaluation of <i>warn_function</i>, then <b>Remind</b> stops calling it and simply issues the reminder on its trigger date.</dd> 
<dt>2</dt> 
<dd>If the absolute-values of the return values of <i>warn_function</i> are not monotonically decreasing, <b>Remind</b> stops calling it and issues the reminder on its trigger date.</dd> 
<dt>3</dt> 
<dd><i>Warn_function</i> should (as a matter of good style) return 0 as the final value in its sequence of return values. However, a reminder will <i>always</i> be triggered on its trigger date, regardless of what <i>warn_function</i> does.</dd>
</dl>
<p>Similarly to <b>WARN</b>, the <b>SCHED</b> keyword allows precise control over the scheduling of timed reminders. It should be followed by the name of a user-defined function, <i>sched_function</i>. Note that if you use <b>SCHED</b>, then any <i>tdelta</i> and <i>trep</i> are <i>ignored</i>.</p>
<p>If a scheduling function is supplied, then it must take one argument of type <b>INT</b>. Rather than using the <b>AT</b> time, time <i>delta</i>, and time <i>repeat</i>, <b>Remind</b> calls the scheduling function to determine when to trigger the reminder. The first time the reminder is queued, the scheduling function is called with an argument of 1. Each time the reminder is triggered, it is re-scheduled by calling the scheduling function again. On each call, the argument is incremented by one.</p>
<p>The return value of the scheduling function must be an <b>INT</b> or a <b>TIME</b>. If the return value is a <b>TIME</b>, then the reminder is re-queued to trigger at that time. If it is a positive integer <i>n</i>, then the reminder is re-queued to trigger at the previous trigger time plus <i>n</i> minutes. Finally, if it is a negative integer or zero, then the reminder is re-queued to trigger <i>n</i> minutes before the <b>AT</b> time. Note that there must be an <b>AT</b> clause for the <b>SCHED</b> clause to do anything.</p>
<p>Here's an example:</p>

<pre>	FSET _sfun(x) choose(x, -60, 30, 15, 10, 3, 1, 1, 1, 1, 0)
	REM AT 13:00 SCHED _sfun MSG foo</pre>
<p>The reminder would first be triggered at 13:00-60 minutes, or at 12:00. It would next be triggered 30 minutes later, at 12:30. Then, it would be triggered at 12:45, 12:55, 12:58, 12:59, 13:00, 13:01 and 13:02.</p>
<p><b>NOTES</b></p>
<dl> 
<dt>1</dt> 
<dd>If an error occurs during the evaluation of <i>sched_func</i>, then <b>Remind</b> reverts to using the <b>AT</b> time and the <i>delta</i> and <i>repeat</i> values, and never calls <i>sched_func</i> again.</dd> 
<dt>2</dt> 
<dd>If processing <i>sched_func</i> yields a time earlier than the current system time, it is repeatedly called with increasing argument until it yields a value greater than or equal to the current time. However, if the sequence of values calculated during the repetition is not strictly increasing, then <b>Remind</b> reverts to the default behaviour and never calls <i>sched_func</i> again.</dd> 
<dt>3</dt> 
<dd>It is quite possible using <i>sched_func</i> to keep triggering a reminder even after the <b>AT</b>-time. Also, it is quite possible to <b>not</b> trigger a reminder on the <b>AT</b> time when you use a scheduling function. However, if your scheduling function is terminated (for reasons 1 and 2) before the <b>AT</b> time of the reminder, it <i>will</i> be triggered at the <b>AT</b> time, because normal processing takes over.</dd> 
<dt>4</dt> 
<dd>Your scheduling functions should (as a matter of good style) return 0 when no more scheduling is required. See the example.</dd> 
<dt>5</dt> 
<dd>All scheduling functions are evaluated <i>after</i> the entire Remind script has been read in. So whatever function definitions are in effect at the end of the script are used.</dd>
</dl> <h2>THE SATISFY CLAUSE</h2>
<p>The form of <b>REM</b> that uses <b>SATISFY</b> is as follows:</p>
<p><b>REM</b> <i>trigger</i> <b>SATISFY</b> <i>expr</i></p>
<p>The way this works is as follows: <b>Remind</b> first calculates a trigger date, in the normal fashion. Next, it sets <b>trigdate()</b> to the calculated trigger date. It then evaluates <i>expr</i>. If the result is not the null string or zero, processing ends. Otherwise, <b>Remind</b> computes the next trigger date, and re-tests <i>expr</i>. This iteration continues until <i>expr</i> evaluates to non-zero or non-null, or until the iteration limit specified with the <b>-x</b> command-line option is reached.</p>
<p>If <i>expr</i> is not satisfied, then <b>trigvalid()</b> is set to 0 and the error message &quot;Can't compute trigger&quot; is issued. Otherwise, <b>trigvalid()</b> is set to 1.</p>
<p>This is really useful only if <i>expr</i> involves a call to the <b>trigdate()</b> or related functions or system variables; otherwise, <i>expr</i> will not change as <b>Remind</b> iterates. In fact, if <i>expr</i> is not a constant and does not call <b>trigdate()</b> or related functions or system variables, then <b>Remind</b> will issue a warning.</p>
<p>An example of the usefulness of <b>SATISFY</b>: Suppose you wish to be warned of every Friday the 13th. Your first attempt may be:</p>

<pre>	# WRONG!
	REM Fri 13 +2 MSG Friday the 13th is %b.</pre>
<p>But this won't work. This reminder triggers on the first Friday on or after the 13th of each month. The way to do it is with a more complicated sequence:</p>

<pre>	REM 13 SATISFY wkdaynum(trigdate()) == 5
	IF trigvalid()
		REM [trigdate()] +2 MSG \
		Friday the 13th is %b.
	ENDIF</pre>
<p>You can write the REM statement a little more concisely:</p>

<pre>	REM 13 SATISFY $Tw == 5</pre>
<p>Let's see how this works. The <b>SATISFY</b> clause iterates through all the 13ths of successive months, until a trigger date is found whose day-of-week is Friday (== 5). If a valid date was found, we use the calculated trigger date to set up the next reminder.</p>
<p>We could also have written:</p>

<pre>	REM Fri SATISFY day(trigdate()) == 13</pre>
<p>but this would result in more iterations, since &quot;Fridays&quot; occur more often than &quot;13ths of the month.&quot;</p>
<p>Here is another example: Suppose you want to be reminded of something on the 15th of January, April, July, and October. You could make four separate reminders, or you could use:</p>

<pre>        REM 15 SATISFY [isany($Tm, 1, 4, 7, 10)] MSG 15th Reminder!</pre>
<p>This technique of using one <b>REM</b> command to calculate a trigger date to be used by another command is quite powerful. For example, suppose you wanted to OMIT Labour day, which is the first Monday in September. You could use:</p>

<pre>	# Note: SATISFY 1 is an idiom for &quot;do nothing&quot;
	REM Mon 1 Sept SATISFY 1
	OMIT [trigdate()]</pre>
<p><b>CAVEAT:</b> This <i>only</i> omits the <i>next</i> Labour Day, not all Labour Days in the future. This could cause strange results, as the <b>OMIT</b> context can change depending on the current date. For example, if you use the following command after the above commands:</p>

<pre>	REM Mon AFTER msg hello</pre>
<p>the result will not be as you expect. Consider producing a calendar for September, 1992. Labour Day was on Monday, 7 September, 1992. However, when <b>Remind</b> gets around to calculating the trigger for Tuesday, 8 September, 1992, the <b>OMIT</b> command will now be omitting Labour Day for 1993, and the &quot;Mon AFTER&quot; command will not be triggered. (But see the description of <b>SCANFROM</b> in the section &quot;DETAILS ABOUT TRIGGER COMPUTATION.&quot;)</p>
<p>It is probably best to stay away from computing <b>OMIT</b> trigger dates unless you keep these pitfalls in mind.</p>
<p>For versions of <b>Remind</b> starting from 03.00.07, you can include a <b>MSG</b>, <b>RUN</b>, etc. clause in a <b>SATISFY</b> clause as follows:</p>

<pre>	REM trigger_stuff SATISFY [expr] MSG body</pre>
<p>Note that for this case only, the <i>expr</i> after <b>SATISFY</b> <i>must</i> be enclosed in square brackets. It must come after all the other components of the trigger, and immediately before the <b>MSG</b>, <b>RUN</b>, etc. keyword. If <i>expr</i> cannot be satisfied, then the reminder is not triggered.</p>
<p>Thus, the &quot;Friday the 13th&quot; example can be expressed more compactly as:</p>

<pre>	REM 13 +2 SATISFY [$Tw == 5] MSG Friday the 13th is %b.</pre>
<p>And you can trigger a reminder on Mondays, Wednesdays and Thursdays occurring on odd-numbered days of the month with the following:</p>

<pre>	REM Mon Wed Thu SATISFY [$Td %2 ] MSG Here it is!!!</pre>
<p>Note that <b>SATISFY</b> and <b>OMITFUNC</b> can often be used to solve the same problem, though in different ways. Sometimes a <b>SATISFY</b> is cleaner and sometimes an <b>OMITFUNC</b>; experiment and use whichever seems clearer.</p> <h2>POSSIBLY-UNCOMPUTABLE TRIGGERS</h2>
<p>Occasionally, you may wish to suppress the &quot;Can't compute trigger&quot; warnings for reminders for which a trigger date cannot be computed. For example, the following reminder is triggered on a Monday that is not a holiday if the following Tuesday is a holiday:</p>

<pre>        REM Mon SKIP SATISFY [isomitted($T+1)] MSG Work between holidays</pre>
<p>However, if there are no Mondays after today's date that satisfy the condition, <b>Remind</b> will print the &quot;Can't compute trigger&quot; error. To suppress this, use the <b>MAYBE-UNCOMPUTABLE</b> keyword:</p>

<pre>        REM MAYBE-UNCOMPUTABLE Mon SKIP SATISFY [isomitted($T+1)] MSG Work between holidays</pre>
<p>It's almost never appropriate to use <b>MAYBE-UNCOMPUTABLE</b>, but it is provided for those rare occasions when it makes sense. If you use <b>MAYBE-UNCOMPUTABLE</b> inside the <b>evaltrig()</b> function, then untriggerable triggers return -1. For example:</p>

<pre>        SET a evaltrig(&quot;MAYBE-UNCOMPUTABLE Mon SKIP OMIT Mon&quot;)</pre>
<p>will set a to -1.</p> <h2>DEBUGGING REMINDER SCRIPTS</h2>
<p>Although the command-line <b>-d</b> option is useful for debugging, it is often overkill. For example, if you turn on the <b>-dx</b> option for a reminder file with many complex expressions, you'll get a huge amount of output. The <b>DEBUG</b> command allows you to control the debugging flags under program control. The format is:</p>
<p><b>DEBUG</b> [+<i>flagson</i>] [-<i>flagsoff</i>]</p>
<p><i>Flagson</i> and <i>flagsoff</i> consist of strings of the characters &quot;shextvlfqnu&quot; that correspond to the debugging options discussed in the command-line options section. If preceded with a &quot;+&quot;, the corresponding group of debugging options is switched on. Otherwise, they are switched off. For example, you could use this sequence to debug a complicated expression:</p>

<pre>	DEBUG +x
	set a very_complex_expression(many_args)
	DEBUG -x</pre>
<p><b>THE DUMPVARS COMMAND</b></p>
<p>The command <b>DUMPVARS</b> displays the values of variables in memory. Its format is:</p>
<p><b>DUMPVARS</b> [<b>-c</b>] [<i>var</i>...]</p>
<p>If you supply a space-separated list of variable names, the corresponding variables are displayed. If you do not supply a list of variables, then all variables in memory are displayed. To dump a system variable, put its name in the list of variables to dump. If you put a lone dollar sign in the list of variables to dump, then all system variables will be dumped.</p>
<p>If you supply the <b>-c</b> flag, then any variable determined to be constant will have its value followed by &quot;&lt;const&gt;&quot;</p>
<p><b>THE ERRMSG COMMAND</b></p>
<p>The <b>ERRMSG</b> command has the following format:</p>
<p><b>ERRMSG</b> <i>body</i></p>
<p>The <i>body</i> is passed through the substitution filter (with an implicit trigger date of <b>today()</b>) and printed to the error output stream. Example:</p>

<pre>	IF !defined(&quot;critical_var&quot;)
		ERRMSG You must supply a value for &quot;critical_var&quot;
		EXIT
	ENDIF</pre>
<p><b>THE EXIT COMMAND</b></p>
<p>The above example also shows the use of the <b>EXIT</b> command. This causes an unconditional exit from script processing. Any queued timed reminders are discarded. If you are in calendar mode (described next), then the calendar processing is aborted.</p>
<p>If you supply an <b>INT</b>-type expression after the <b>EXIT</b> command, it is returned to the calling program as the exit status. Otherwise, an exit status of 99 is returned.</p>
<p><b>THE FLUSH COMMAND</b></p>
<p>This command simply consists of the word <b>FLUSH</b> on a line by itself. The command flushes the standard output and standard error streams used by <b>Remind</b>. This is not terribly useful to most people, but may be useful if you run <b>Remind</b> as a subprocess of another program, and want to use pipes for communication.</p> <h2>AGENDA MODE JSON OUTPUT</h2>
<p>If you supply the <b>--json</b> argument, then Remind outputs JSON instead of the normal text output. The JSON output consists of a single JSON array of zero or more objects. There are three possible types of objects in the array:</p>
<dl> 
<dt><b>banner</b></dt> 
<dd>The <b>banner</b> object, if present, will be the first object in the array. There will be at most one <b>banner</b> object. It contains a single key, <b>banner</b>, whose value is the banner that <b>Remind</b> would normally print in Agenda Mode.</dd> 
<dt><b>noreminders</b></dt> 
<dd>The <b>noreminders</b> object, if present, will be the final object in the array. There will be at most one <b>noreminders</b> object. It contains a single keym, <b>noreminders</b>, whose value is the phrase &quot;No reminders.&quot;, possibly localized into a different language.</dd> 
<dt><b>event</b></dt> 
<dd>All other objects in the array are <b>event</b> objects. They are JSON objects that contain all of the keys described in the <b>rem2ps</b>(1) man page section &quot;CALENDAR ENTRIES&quot;. However, the <b>calendar_body</b>, <b>plain_body</b> and <b>raw_body</b> keys will not be present.</dd>
</dl>
<p>JSON output can be used by a front-end to display an attractive list of reminders in Agenda Mode. The &quot;show today's reminders&quot; feature of <b>tkremind</b> uses the JSON output.</p> <h2>CALENDAR MODE</h2>
<p>If you supply the <b>-c</b>, <b>-s</b> or <b>-p</b> command-line option, then <b>Remind</b> runs in &quot;calendar mode.&quot; In this mode, <b>Remind</b> interprets the script repeatedly, performing one iteration through the whole file for each day in the calendar. Reminders that trigger are saved in internal buffers, and then inserted into the calendar in the appropriate places.</p>
<p>If you also supply the <b>-a</b> option, then <b>Remind</b> will not include timed reminders in the calendar.</p>
<p>The <b>-p</b> option is used in conjunction with the <b>Rem2PS</b> program to produce a calendar in PostScript format. For example, the following command will send PostScript code to standard output:</p>

<pre>	remind -p .reminders | rem2ps</pre>
<p>You can print a PostScript calendar by piping this to the <b>lpr</b> command.</p>
<p>If you have a reminder script called &quot;.reminders&quot;, and you execute this command:</p>

<pre>	remind -c .reminders jan 1993</pre>
<p>then <b>Remind</b> executes the script 31 times, once for each day in January. Each time it executes the script, it increments the value of <b>today()</b>. Any reminders whose trigger date matches <b>today()</b> are entered into the calendar.</p>
<p><b>MSG</b> and <b>CAL</b>-type reminders, by default, have their entire body inserted into the calendar. <b>RUN</b>-type reminders are not normally inserted into the calendar. However, if you enclose a portion of the body in the %&quot;...%&quot; sequence, only that portion is inserted. For example, consider the following:</p>

<pre>	REM 6 Jan MSG %&quot;Dianne's birthday%&quot; is %b</pre>
<p>In agenda mode, <b>Remind</b> would print &quot;Dianne's birthday is today&quot; on 6 January. However, in the calendar mode, only the text &quot;Dianne's birthday&quot; is inserted into the box for 6 January.</p>
<p>If you explicitly use the %&quot;...%&quot; sequence in a <b>RUN</b>-type reminder, then the text between the delimiters is inserted into the calendar. If you use the sequence %&quot;%&quot; in a <b>MSG</b> or <b>CAL</b>-type reminder, then no calendar entry is produced for that reminder.</p>
<p><b>PRESERVING VARIABLES</b></p>
<p>Because <b>Remind</b> iterates through the script for each day in the calendar, slow operations may severely reduce the speed of producing a calendar.</p>
<p>For example, suppose you set the variables &quot;me&quot; and &quot;hostname&quot; as follows:</p>

<pre>	SET me shell(&quot;whoami&quot;)
	SET hostname shell(&quot;hostname&quot;)</pre>
<p>Normally, <b>Remind</b> clears all variables between iterations in calendar mode and between iterations if a '*N' parameter was supplied on the command-line. However, if certain variables are slow to compute, and will not change between iterations, you can &quot;preserve&quot; their values with the <b>PRESERVE</b> command. Also, since function definitions are preserved between iterations, there is no need to redefine them on each iteration. Thus, you could use the following sequence:</p>

<pre>	IF ! defined(&quot;initialized&quot;)
		set initialized 1
		set me shell(&quot;whoami&quot;)
		set hostname shell(&quot;hostname&quot;)
		fset func(x) complex_expr
		preserve initialized me hostname
	ENDIF</pre>
<p>The operation is as follows: On the first iteration through the script, &quot;initialized&quot; is not defined. Thus, the commands between <b>IF</b> and <b>ENDIF</b> are executed. The <b>PRESERVE</b> command ensures that the values of initialized, me and hostname are preserved for subsequent iterations. On the next iteration, the commands are skipped, since initialized has remained defined. Thus, time-consuming operations that do not depend on the value of <b>today()</b> are done only once.</p>
<p>Most system variables (those whose names start with '$') are automatically preserved between calendar iterations.</p>
<p>Note that for efficiency, <b>Remind</b> caches the reminder script (and any <b>INCLUDE</b>d files) in memory when producing a calendar.</p>
<p>Timed reminders are sorted and placed into the calendar in time order. These are followed by non-timed reminders. <b>Remind</b> automatically places the time of timed reminders in the calendar according to the <b>-b</b> command-line option. Reminders in calendar mode are sorted as if the <b>-g</b> option had been used; you can change the sort order in calendar mode by explicitly using the <b>-g</b> option to specify a different order from the default.</p>
<p><b>REPEATED EXECUTION</b></p>
<p>If you supply a <i>repeat</i> parameter on the command line, and do not use the <b>-c</b>, <b>-p</b>, or <b>-s</b> options, <b>Remind</b> operates in a similar manner to calendar mode. It repeatedly executes the reminder script, incrementing <b>today()</b> with each iteration. The same rules about preserving variables and function definitions apply. Note that using <i>repeat</i> on the command line also enables the <b>-q</b> option and disables any <b>-z</b> option. As an example, if you want to see how <b>Remind</b> will behave for the next week, you can type:</p>

<pre>	remind .reminders '*7'</pre>
<p>If you want to print the dates of the next 1000 days, use:</p>

<pre>	(echo 'banner %'; echo 'msg [today()]%') | remind - '*1000'</pre> <h2>INITIALIZING VARIABLES ON THE COMMAND LINE</h2>
<p>The <b>-i</b> option is used to initialize variables on the <b>Remind</b> command line. The format is <b>-i</b><i>var</i><b>=</b><i>expr</i>, where <i>expr</i> is any valid expression. Note that you may have to use quotes or escapes to prevent the shell from interpreting special characters in <i>expr</i>. You can have as many <b>-i</b> options as you want on the command line, and they are processed in order. Thus, if a variable is defined in one <b>-i</b> option, it can be referred to by subsequent <b>-i</b> options.</p>
<p>Note that if you supply a date on the command line, it is not parsed until all options have been processed. Thus, if you use <b>today()</b> in any of the <b>-i</b> expressions, it will return the same value as <b>realtoday()</b> and not the date supplied on the command line.</p>
<p>Any variables defined on the command line are <b>preserved</b> as with the <b>PRESERVE</b> command.</p>
<p>You should not have any spaces between the <b>-i</b> option and the equal sign; otherwise, strange variable names are created that can only be accessed with the <b>value()</b> or <b>defined()</b> functions.</p>
<p>You can also define a function on the command line by using:</p>
<p><b>-i</b><i>func</i>(<i>args</i>)=<i>definition</i></p>
<p>Be sure to protect special characters from shell interpretation.</p> <h2>MORE ABOUT POSTSCRIPT</h2>
<p>The <b>PS</b> and <b>PSFILE</b> reminders pass PostScript code directly to the printer. They differ in that the <b>PS</b>-type reminder passes its body directly to the PostScript output (after processing by the substitution filter) while the <b>PSFILE</b>-type's body should simply consist of a filename. The <b>Rem2PS</b> program will open the file named in the <b>PSFILE</b>-type reminder, and include its contents in the PostScript output.</p>
<p>The PostScript-type reminders for a particular day are included in the PostScript output in sorted order of priority. Note that the order of PostScript commands has a <i>major</i> impact on the appearance of the calendars. For example, PostScript code to shade a calendar box will obliterate code to draw a moon symbol if the moon symbol code is placed in the calendar first. For this reason, you should not provide <b>PS</b> or <b>PSFILE</b>-type reminders with priorities; instead, you should ensure that they appear in the reminder script in the correct order. PostScript code should draw objects working from the background to the foreground, so that foreground objects properly overlay background ones. If you prioritize these reminders and run the script using descending sort order for priorities, the PostScript output will not work.</p>
<p>All of the PostScript code for a particular date is enclosed in a <b>save</b>-<b>restore</b> pair. However, if several PostScript-type reminders are triggered for a single day, each section of PostScript is not enclosed in a <b>save</b>-<b>restore</b> pair - instead, the entire body of included PostScript is enclosed.</p>
<p>PostScript-type reminders are executed by the PostScript printer before any regular calendar entries. Thus, regular calendar entries will overlay the PostScript-type reminders, allowing you to create shaded or graphical backgrounds for particular days.</p>
<p>Before executing your PostScript code, the origin of the PostScript coordinate system is positioned to the bottom left-hand corner of the &quot;box&quot; in the calendar representing <b>today()</b>. This location is exactly in the middle of the intersection of the bottom and left black lines delineating the box - you may have to account for the thickness of these lines when calculating positions.</p>
<p>Several PostScript variables are available to the PostScript code you supply. All distance and size variables are in PostScript units (1/72 inch.) The variables are:</p>
<dl> 
<dt>LineWidth</dt> 
<dd>The width of the black grid lines making up the calendar.</dd> 
<dt>Border</dt> 
<dd>The border between the center of the grid lines and the space used to print calendar entries. This border is normally blank space.</dd> 
<dt>BoxWidth and BoxHeight</dt> 
<dd>The width and height of the calendar box, from center-to-center of the black gridlines.</dd> 
<dt>InBoxHeight</dt> 
<dd>The height from the center of the bottom black gridline to the top of the regular calendar entry area. The space from here to the top of the box is used only to draw the day number.</dd> 
<dt>/DayFont, /EntryFont, /SmallFont, /TitleFont and /HeadFont</dt> 
<dd>The fonts used to draw the day numbers, the calendar entries, the small calendars, the calendar title (month, year) and the day-of-the-week headings, respectively.</dd> 
<dt>DaySize, EntrySize, TitleSize and HeadSize</dt> 
<dd>The sizes of the above fonts. (The size of the small calendar font is <i>not</i> defined here.) For example, if you wanted to print the Hebrew date next to the regular day number in the calendar, use:</dd>
</dl>

<pre>	REM PS Border BoxHeight Border sub DaySize sub moveto \
	   /DayFont findfont DaySize scalefont setfont \
	   ([hebday(today())] [hebmon(today())]) show</pre>

<p>Note how /DayFont and DaySize are used.</p>
<p>Note that if you supply PostScript code, it is possible to produce invalid PostScript files. Always test your PostScript thoroughly with a PostScript viewer before sending it to the printer. You should not use any document structuring comments in your PostScript code.</p> <h2>DAEMON MODE</h2>
<p>If you use the <b>-z</b> command-line option, <b>Remind</b> runs in &quot;daemon mode&quot;. In this mode, no &quot;normal&quot; reminders are issued. Instead, only timed reminders are collected and queued, and are then issued whenever they reach their trigger time.</p>
<p>In addition, <b>Remind</b> wakes up every few minutes to check the modification date on the reminder script (the filename supplied on the command line.) If <b>Remind</b> detects that the script has changed, it re-executes itself in daemon mode, and interprets the changed script. If <b>Remind</b> was compiled with support for <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), then if the command-line reminder script is really a directory, <b>Remind</b> also re-executes itself if any of the files in the directory is changed.</p>
<p>In daemon mode, <b>Remind</b> also re-reads the remind script when it detects that the system date has changed.</p>
<p>In daemon mode, <b>Remind</b> acts as if the <b>-f</b> option had been used, so to run in daemon mode in the background, use:</p>

<pre>	remind -z .reminders &amp;</pre>
<p>If you use <b>sh</b> or <b>bash</b>, you may have to use the &quot;nohup&quot; command to ensure that the daemon is not killed when you log out.</p>
 <h2>PURGE MODE</h2>
<p>If you supply the <b>-j</b> command-line option, <b>Remind</b> runs in <i>purge mode</i>. In this mode, it tries to purge expired reminders from your reminder files.</p>
<p>In purge mode, <b>Remind</b> reads your reminder file and creates a new file by appending &quot;.purged&quot; to the original file name. Note that <b>Remind</b> <i>never</i> edits your original file; it always creates a new .purged file.</p>
<p>If you invoke <b>Remind</b> against a directory instead of a file, then a .purged file is created for each *.rem file in the directory.</p>
<p>Normally, <b>Remind</b> does not create .purged files for INCLUDed files. However, if you supply a numeric argument after <b>-j</b>, then <b>Remind</b> will create .purged files for the specified level of INCLUDE. For example, if you invoke <b>Remind</b> with the argument <b>-j2</b>, then .purged files will be created for the file (or directory) specified on the command line, any files included by them, and any files included by those files. However, .purged files will not be created for third-or-higher level INCLUDE files.</p>
<p>Determining which reminders have expired is extremely tricky. <b>Remind</b> does its best, but you should always compare the .purged file to the original file and hand-merge the changes back in.</p>
<p><b>Remind</b> annotates the .purged file as follows:</p>
<p>An expired reminder is prefixed with: #!P: Expired:</p>
<p>In situations where <b>Remind</b> cannot reliably determine that something was expired, you may see the following comments inserted before the problematic line:</p>

<pre>   #!P: Cannot purge SATISFY-type reminders
   #!P: The next IF evaluated false...
   #!P: REM statements in IF block not checked for purging.
   #!P: The previous IF evaluated true.
   #!P: REM statements in ELSE block not checked for purging
   #!P: The next IFTRIG did not trigger.
   #!P: REM statements in IFTRIG block not checked for purging.
   #!P: Next line has expired, but contains expression...  please verify
   #!P: Next line may have expired, but contains non-constant expression
   #!P: or a relative SCANFROM clause
   #!P! Could not parse next line: Some-Error-Message-Here
   #!P! Problem calculating trigger date</pre>
<p><b>Remind</b> always annotates .purged files with lines beginning with &quot;#!P&quot;. If such lines are encountered in the <i>original</i> file, they are not copied to the .purged file.</p>
<p>If you use the &quot;Hush&quot; flag <b>-h</b> in conjunction with the &quot;Purge&quot; flag <b>-j</b>, then <b>Remind</b> does <i>not</i> create any of the diagnostic comments listed above. Instead, the only change it makes to the .purged file is to mark expired reminders with &quot;#!P: Expired&quot;.</p> <h2>NON-CONSTANT EXPRESSIONS</h2>
<p>In Purge Mode, <b>Remind</b> will not mark a REM statement as expired if its trigger specification contains a non-constant expression. A non-constant expression is defined as one whose value might differ from run to run, usually because it depends on the current date, but also if it depends on something from the environment (such as the output of the <b>shell()</b> function.)</p>
<p>The use of any of the following in an expression causes <b>Remind</b> to consider it non-constant:</p> <dl> 
<dt><b>o</b></dt> 
<dd>A global variable that has been assigned the result of a non-constant expression, or that has been assigned a value in a <i>non-constant</i> <i>context</i> (to be described later.)</dd> 
<dt><b>o</b></dt> 
<dd>A system variable</dd> 
<dt><b>o</b></dt> 
<dd>Certain built-in functions that depend on the current date (for example, <b>today()</b>) or the environment (for example, <b>shell()</b>).</dd>
</dl> <p>In addition, for the purposes of safely expiring reminders in Purge Mode, <b>Remind</b> considers the following to be non-constant:</p> <dl> 
<dt><b>o</b></dt> 
<dd>The use of an OMITFUNC</dd> 
<dt><b>o</b></dt> 
<dd>The use of a relative SCANFROM</dd>
</dl> <p>Whenever a variable is assigned a value, <b>Remind</b> tracks whether or not the expression whose value it was assigned is constant or non-constant. Additionally, variables that are assigned in a non-constant context are always assumed to be non-constant. A non-constant context is the code in the scope of an <b>IF</b> statement where the <b>IF</b> expression is non-constant.</p>
<p>Here are some examples that should make things clear:</p>

<pre>        SET d '2025-06-01'        # d is constant
        REM [d] MSG Hello!        # eligible for purging
        SET d today() - 3         # d is non-constant
        REM [d] MSG Hello!        # not eligible for purging
        IF wkdaynum(today()) == 3
            set d '2025-06-01'    # d is non-constant
        ELSE
            set d '2026-01-01'    # d is non-constant
        ENDIF
        SET d '2025-06-01'        # d is constant
        IF today() &gt; today() + 3  # This branch is never taken, but...
            SET d '2029-01-01'    # d is still marked non-constant
        ENDIF
        # Although here d is still '2025-06-01', it is marked
        # non-constant because as far as Remind is concerned,
        # the IF body *might* have been executed depending on today()</pre>
<p>Note that within the <b>IF</b>...<b>ENDIF</b> scope, any assignments are non-constant because the code flow depends on today's date, which could change in subsequent <b>Remind</b> runs. If you want to force a variable to be treated as constant, no matter what, then use the following just before you use the variable:</p>

<pre>        SET var const(var)</pre>
<p>Variables initialized on the command-line with the <b>-i</b> flag are <i>always</i> considered to be non-constant.</p>
<p>If you have an expired reminder that for some reason you never want purged, simply use the built-in function <b>nonconst</b> somewhere in the trigger. For example:</p>

<pre>        REM 1992-01-01 MSG This will be purged after Jan 1 1992
        REM [nonconst('1992-01-01')] MSG This will never be purged
        REM Wed UNTIL 1993-12-31 MSG This will be purged after 1993
        REM Wed UNTIL [nonconst('1993-12-31')] MSG Never purged</pre>
<p>The <b>n</b> debugging flag prints a message to standard error whenever <b>Remind</b> decides that an expression is non-constant. This can produce a large amount of output, so if you want to find out why <b>Remind</b> considers a specific expression to be non-constant, it's best to use <b>DEBUG +n</b> before it and <b>DEBUG -n</b> after it to limit the amount of output.</p> <h2>SORTING REMINDERS</h2>
<p>The <b>-g</b> option causes <b>Remind</b> to sort reminders by trigger date, time and priority before issuing them. Note that reminders are still calculated in the order encountered in the script. However, rather than being issued immediately, they are saved in an internal buffer. When <b>Remind</b> has finished processing the script, it issues the saved reminders in sorted order. The <b>-g</b> option can be followed by up to four characters that must all be &quot;a&quot; or &quot;d&quot;. The first character specifies the sort order by trigger date (ascending or descending), the second specifies the sort order by trigger time and the third specifies the sort order by priority. If the fourth character is &quot;d&quot;, the untimed reminders are sorted before timed reminders. The default is to sort all fields in ascending order and to sort untimed reminders after timed reminders.</p>
<p>In ascending order, reminders are issued with the most imminent first. Descending order is the reverse. Reminders are always sorted by trigger date, and reminders with the same trigger date are then sorted by trigger time. If two reminders have the same date and time, then the priority is used to break ties. Reminders with the same date, time and priority are issued in the order they were encountered.</p>
<p>You can define a user-defined function called SORTBANNER that takes one <b>DATE</b>-type argument. In sort mode, the following sequence happens:</p>
<p>If <b>Remind</b> notices that the next reminder to issue has a different trigger date from the previous one (or if it is the first one to be issued), then SORTBANNER is called with the trigger date as its argument. The result is coerced to a string, and passed through the substitution filter with the appropriate trigger date. The result is then displayed.</p>
<p>Here's an example - consider the following fragment:</p>

<pre>	# Switch off the normal banner
	BANNER %
	REM 11 March 1993 ++1 MSG Not so important
	REM 17 March 1993 ++7 MSG Way in the future
	REM 10 March 1993 MSG Important Reminder
	REM 11 March 1993 ++1 MSG Not so important - B
	FSET sortbanner(x) iif(x == today(), \
		&quot;***** THINGS TO DO TODAY *****&quot;, \
		&quot;----- Things to do %b -----&quot;)</pre>
<p>Running this with the <b>-gaa</b> option on 10 March 1993 produces the following output:</p>

<pre>	***** THINGS TO DO TODAY *****
	Important Reminder
	----- Things to do tomorrow -----
	Not so important
	Not so important - B
	----- Things to do in 7 days' time -----
	Way in the future</pre>
<p>You can use the <b>args()</b> built-in function to determine whether or not SORTBANNER has been defined. (This could be used, for example, to provide a default definition for SORTBANNER in a system-wide file included at the end of the user's file.) Here's an example:</p>

<pre>	# Create a default sortbanner function if it hasn't already
	# been defined
	if args(&quot;sortbanner&quot;) != 1
		fset sortbanner(x) &quot;--- Things to do %b ---&quot;
	endif</pre> <h2>MSGPREFIX() AND MSGSUFFIX()</h2>
<p>You can define two functions in your script called <b>msgprefix()</b> and <b>msgsuffix()</b>. They should each accept one argument, a number from 0 to 9999.</p>
<p>In agenda mode, for <b>MSG</b>- and <b>MSF</b>-type reminders, the following sequence occurs when <b>Remind</b> triggers a reminder:</p>
<dl> 
<dt>o</dt> 
<dd>If <b>msgprefix()</b> is defined, it is evaluated with the priority of the reminder as its argument. The result is printed. It is <i>not</i> passed through the substitution filter.</dd> 
<dt>o</dt> 
<dd>The body of the reminder is printed.</dd> 
<dt>o</dt> 
<dd>If <b>msgsuffix()</b> is defined, it is evaluated with the priority of the reminder as its argument. The result is printed. It is <i>not</i> passed through the substitution filter.</dd>
</dl>
<p>Here's an example: The following definition causes priority-0 reminders to be preceded by &quot;URGENT&quot;, and priority-6000 reminders to be preceded by &quot;(not important)&quot;.</p>

<pre>	fset msgprefix(x) iif(x==0, &quot;URGENT: &quot;, \
	     x==6000, &quot;(not important) &quot;, &quot;&quot;)</pre>
<p>In Calendar Mode (with the <b>-c</b>, <b>-s</b> or <b>-p</b> options), an analogous pair of functions named <b>calprefix()</b> and <b>calsuffix()</b> can be defined. They work with all reminders that produce an entry in the calendar (i.e., <b>CAL</b>- and possibly <b>RUN</b>-type reminders as well as <b>MSG</b>-type reminders.)</p>
<p><b>NOTES</b></p>
<p>Normally, the body of a reminder is followed by a carriage return. Thus, the results of <b>msgsuffix()</b> will appear on the next line. If you don't want this, make sure the output of <b>msgsuffix</b> begins with a backspace. This places the suffix <i>before</i> rather than after the carriage return. (The backspace character itself is stripped out.) Here is an example:</p>

<pre>        FSET msgsuffix(x) char(8) + &quot; - suffix on same line&quot;</pre>
<p>If <b>Remind</b> has problems evaluating <b>msgprefix()</b>, <b>msgsuffix()</b> or <b>sortbanner()</b>, you will see a lot of error messages. For an example of this, define the following:</p>

<pre>	fset msgprefix(x) x/0</pre> <h2>COMPILE-TIME SUPPORT FOR OTHER LANGUAGES</h2>
<p><b>Remind</b> used to support compile-time localization to other languages, but no longer does. All localization is now done at run-time.</p> <h2>RUN-TIME SUPPORT FOR OTHER LANGUAGES</h2>
<p><b>Remind</b> has run-time support for other languages, and compile-time support has been removed in favour of run-time support.</p>
<p>A number of system variables let you translate various phrases to other languages. These system variables are:</p>
<dl> 
<dt><b>$Monday, $Tuesday, $Wednesday, $Thursday, $Friday, $Saturday, $Sunday</b></dt> 
<dd>Set each of these system variables to a string representing the corresponding day's name in your language. Strings must be valid UTF-8 strings.</dd> 
<dt><b>$January, $February, $March, $April, $May, $June, $July, $August, $September, $October, $November, $December</b></dt> 
<dd>Set each of these system variables to a string representing the corresponding month's name in your language. Strings must be valid UTF-8 strings.</dd> 
<dt><b>$Ago, $Am, $And, $At, $Hour, $Is, $Minute, $Now, $On, $Pm, $Today, $Tomorrow, $Was</b></dt> 
<dd>Set each of these system variables to the translation of the corresponding English word into your language. Note that <b>$Am</b> and <b>$Pm</b> should be the translations of &quot;AM&quot; and &quot;PM&quot; (morning and afternoon time indicators) respectively.</dd> 
<dt><b>$Hplu, $Mplu</b></dt> 
<dd>Set these to the suffix to add to the word for &quot;hour&quot; and &quot;minute&quot; to make them plural. In English, both would be set to &quot;s&quot;.</dd> 
<dt><b>$Fromnow</b></dt> 
<dd>Set this to the translation of the English phrase &quot;from now&quot;</dd>
</dl>
<p>Note that if you set any of the language-related system variables, they should be set in a section of your script that always is evaluated. If you set them inside an <b>IF</b> statement, for example, results are unpredictable.</p>
<p>Note also that the <b>Rem2PS</b> back-end does not support the full range of UTF-8 characters. The <b>TkRemind</b>, <b>rem2html</b> and <b>rem2pdf</b> back-ends all do support the full UTF-8 range.</p> <h2>RUN-TIME MODIFICATION OF THE SUBSTITUTION FILTER</h2>
<p>The system variables mentioned in the previous section are not typically sufficient to properly translate Remind's output to another language. Some languages have complicated rules for AM vs PM times and others have complex rules for making words plural. <b>Remind</b> therefore allows you to define a number of functions that modify the behavior of the substitution filter at run-time. The functions are:</p>
<dl> 
<dt><b>subst_ampm(h)</b></dt> 
<dd>This function is passed a single integer, namely an hour from 0 to 23. It should return a string that indicates &quot;AM&quot; or &quot;PM&quot; or even finer gradations in some languages.</dd> 
<dt><b>subst_ordinal(d)</b></dt> 
<dd>This function is passed a single integer, namely a day of the month from 1 to 31. It should return a string that is suffixed to the day number to turn it into an ordinal number. In English, for example, the function might return &quot;st&quot;, &quot;nd&quot;, &quot;rd&quot; or &quot;th&quot;, depending on <i>d</i>.</dd> 
<dt><b>subst_<i>N</i><b>(alt, date, time)</b></b></dt> 
<dd>This is actually a <i>family</i> of functions, where <i>N</i> is a letter or number. This function <i>completely overrides</i> the substitution sequence &quot;%N&quot;. The three arguments are an integer <i>alt</i> which, if non-zero, indicates that the alternate-mode substitution sequence &quot;%*N&quot; was encountered; <i>date</i> which is the trigger date of the reminder and <i>time</i> which is the trigger time.</dd> 
<dt><b>subst_<i>N</i><b>x(alt, date, time)</b></b></dt> 
<dd>Again, this is a <i>family</i> of functions. It is similar to the <b>subst_</b><i>N</i> family except it is only called if <i>date</i> is two or more days away from <i>today()</i>. This is useful if you don't want to override the &quot;today&quot; or &quot;tomorrow&quot; output for most substitution sequences.</dd>
</dl>
<p>Here's an example of how you might customize your substitution filter. Suppose you want to change the &quot;%b&quot; sequence to substitute &quot;the day after tomorrow&quot; for an event two days from now. You could do this:</p>

<pre>    FSET subst_bx(a,d,t) iif(d==today()+2, &quot;the day after tomorrow&quot;, \
                             &quot;in &quot; + (d-today()) + &quot; days' time&quot;)
    REM [today()+3] ++3 MSG Event 1 is %b%
    REM [today()+2] ++3 MSG Event 2 is %b%
    REM [today()+1] ++3 MSG Event 3 is %b%
    REM [today()]   ++3 MSG Event 4 is %b%</pre>
<p>The output of this script is:</p>

<pre>    Event 1 is in 3 days' time
    Event 2 is the day after tomorrow
    Event 3 is tomorrow
    Event 4 is today</pre>
<p>Note how Event 2's wording was changed from the normal &quot;in 2 days' time&quot;, and note also that the &quot;tomorrow&quot; and &quot;today&quot; events used the normal substitution---<b>subst_bx</b> is not called for trigger days of today or tomorrow.</p>
<p>As a special case, if a <b>subst_Nx</b><b> or </b><b>subst_N</b> function returns the integer zero, then the normal substitution mechanism is used. Therefore, the previous example could have been written more simply as:</p>

<pre>    FSET subst_bx(a,d,t) iif(d==today()+2, &quot;the day after tomorrow&quot;, 0)</pre>
<p>You can override substitution sequences that are not alphanumeric as follows:</p> <p>Override %: with <b>subst_colon</b></p>
<p>Override %! with <b>subst_bang</b></p>
<p>Override %? with <b>subst_question</b></p>
<p>Override %@ with <b>subst_at</b></p>
<p>Override %# with <b>subst_hash</b></p> <p>You can define your own substitution sequences in addition to the built-in ones as follows: If you define a function named <b>subst_</b><i>name</i><b>(alt, date, time)</b>, then the sequence <b>%{name}</b> calls the function with <b>alt</b> set to 0 and <b>date</b> and <b>time</b> to the trigger date and time, respectively. The <b>%{name}</b> sequence is replaced with whatever the function returns. The sequence <b>%*{name}</b> is similar, but calls the function with <b>alt</b> set to 1.</p>
<p>If you use a <b>%{name}</b> sequence and the function <b>subst_</b><i>name</i> is not defined or returns an error, then <b>%{name}</b> is replaced with the empty string.</p>
<p>Note that when <b>Remind</b> invokes any callback function for a substitution sequence, <b>RUN</b> will be disabled.</p> <h2>THE TRANSLATION TABLE</h2>
<p>To assist with localizing reminder files, <b>Remind</b> maintains a table of translations. This is simple a lookup table that maps one string (the original string) to a new string (the translated string.) When <b>Remind</b> starts executing, the translation table is empty.</p>
<p>To add a message to the translation table, use the <b>TRANSLATE</b> command (which may be abbreviated to <b>TRANS</b>.) The <b>TRANSLATE</b> command must be followed by two quoted strings, separated from each other and from the command by whitespace. For example, a Dutch language file might contain something like this:</p>

<pre>        TRANSLATE &quot;New Moon&quot; &quot;Nieuwe maan&quot;
        TRANSLATE &quot;First Quarter&quot; &quot;Eerste kwartier&quot;
        TRANSLATE &quot;Full Moon&quot; &quot;Volle maan&quot;
        TRANSLATE &quot;Last Quarter&quot; &quot;Laatste kwartier&quot;</pre>
<p>To actually use the translation table, make use of the <b>_</b> built-in function, as follows:</p>

<pre>        REM NOQUEUE [moondatetime(0)] MSG [_(&quot;New Moon&quot;)] (%2)
        REM NOQUEUE [moondatetime(1)] MSG [_(&quot;First Quarter&quot;)] (%2)
        REM NOQUEUE [moondatetime(2)] MSG [_(&quot;Full Moon&quot;)] (%2)
        REM NOQUEUE [moondatetime(3)] MSG [_(&quot;Last Quarter&quot;)] (%2)</pre>
<p>By using <b>TRANSLATE</b> and <b>_</b> judiciously, you can make your reminder files easy to translate.</p>
<p><b>TRANSLATE</b> has four additional forms: If it is followed by <i>one</i> quoted string instead of two, then <b>Remind</b> deletes the translation table entry for that string. If it is followed by the keyword <b>DUMP</b>, then <b>Remind</b> dumps all translation table entries to standard output. And if it is followed by <b>CLEAR</b>, then <b>Remind</b> deletes all of the translation table entries.</p>
<p>The fourth form, <b>TRANSLATE GENERATE</b>, dumps all of the strings that can be localized (as a series of TRANSLATE commands) to standard output. Strings that are already localized are output with their localization; strings that are not localized are output as:</p>

<pre>        TRANSLATE &quot;untranslated&quot; &quot;&quot;
</pre>
<pre>If you want to add a new language, you can obtain a skeleton translation
file by running:</pre>
<pre>
        echo &quot;TRANSLATE GENERATE&quot; | remind -h - &gt; /tmp/skeleton.rem</pre>
<p>If you have an existing language file that is missing some translations, you can update it by running:</p>

<pre>        (echo INCLUDE mylang.rem; echo TRANSLATE GENERATE) | \
            remind -h - &gt; /tmp/mylang-update.rem</pre>
<p>and then editing <b>mylang-update.rem</b> to add in the missing translations.</p>
<p>If you have some reminder scripts that use the <b>_()</b> built-in function or <b>%(...)</b> substitution sequence, you can generate a list of needed TRANSLATE commands by running:</p>

<pre>        remind -q -n -dq myscript.rem 2&gt;&amp;1 | grep ^TRANSLATE | sort | uniq</pre>
<p>Note that if you <b>SET</b> various translation-related system variables such as <b>$Monday</b>, <b>$December</b>, <b>$Ago</b>, etc, then <b>Remind</b> <i>also</i> makes a corresponding translation table entry automatically. This is done for all of the translation-related system variables <i>except for</i> <b>$Hplu</b> and <b>$Mplu</b>.</p>
<p>The converse applies too; creating a translation table for &quot;December&quot; automatically sets <b>$December</b>. And if you invoke <b>TRANSLATE CLEAR</b>, then all translation-related system variables are set to their default values as well.</p>
<p>The translation table always contains a special entry <b>LANGID</b> whose default value is <b>en</b>. Translators are encouraged to add a <b>LANGID</b> entry in their language files; the value should be the two-characters ISO 639 language code.</p>
<p>For example, if you write a translation file for the Dutch language, add this line:</p>

<pre>        TRANSLATE &quot;LANGID&quot; &quot;nl&quot;</pre>
<p>Scripts can use <b>_(&quot;LANGID&quot;)</b> to query the translation language that is in effect.</p>
<p>The <b>_()</b> function uses the following procedure to obtain the translation for a string:</p> <dl> 
<dt>1</dt> 
<dd>Look for an exact match. If found, return.</dd> 
<dt>2</dt> 
<dd>If the original string had an upper-case letter, search for the all-lower-case equivalent. If found, make the first letter of the result upper-case and return.</dd> 
<dt>3</dt> 
<dd>If the original string started with a lower-case letter, search for an equivalent whose first letter is upper-case and the rest lower-case. If found, make the first letter of the result lower-case and return.</dd> 
<dt>4</dt> 
<dd>No translation was found. Return the original string.</dd>
</dl> <h2>LANGUAGE PACKS</h2>
<p><b>Remind</b> ships with a number of language packs, which are simply reminder scripts located in <b>[$SysInclude]/lang</b>. The currently-shipping language packs are:</p>
<p>da.rem (Danish), de.rem (German), es.rem (Spanish), fr.rem (French), is.rem (Icelandic), it.rem (Italian), nl.rem (Dutch), no.rem (Norwegian), pl.rem (Polish), pt.rem (Portuguese) and ro.rem (Romanian).</p>
<p>To use a language pack (in this example, de.rem), simply place this at the top of your reminders file:</p>

<pre>    SYSINCLUDE lang/de.rem</pre>
<p>If you want <b>Remind</b> to try to find the language pack appropriate for your locale settings, use:</p>

<pre>    SYSINCLUDE lang/auto.rem</pre>
<p>You are encouraged to study the language packs to see how to translate <b>Remind</b> into additional languages.</p> <h2>THE HEBREW CALENDAR</h2>
<p><b>Remind</b> has support for the Hebrew calendar, which is a luni-solar calendar. This allows you to create reminders for Jewish holidays, jahrzeits (anniversaries of deaths) and smachot (joyous occasions.)</p>
<p><b>THE HEBREW YEAR</b></p>
<p>The Hebrew year has 12 months, alternately 30 and 29 days long. The months are: Tishrey, Heshvan, Kislev, Tevet, Shvat, Adar, Nisan, Iyar, Sivan, Tamuz, Av and Elul. If you are in a UTF-8 locale, you can <i>also</i> use the UTF-8-encoded Hebrew spellings for the month names, namely:</p>
<p>תשרי, חשוון, כסלו, טבת, שבט, אדר, ניסן, אייר, סיון, תמוז, אב, אלול.</p>
<p>In a cycle of 19 years, there are 7 leap years, being years 3, 6, 8, 11, 14, 17 and 19 of the cycle. In a leap year, an extra month of 30 days is added before Adar. The two Adars are called Adar A and Adar B, or in Hebrew, 'אדר א and 'אדר ב.</p>
<p><b>Remind</b> also permits the following alternative spellings for Hebrew month names:</p>
<dl> 
<dt><b>Tishrey</b></dt> 
<dd>Can also be spelled Tishri or Tishrei</dd> 
<dt><b>Heshvan</b></dt> 
<dd>Can also be spelled Cheshvan or Kheshvan</dd> 
<dt><b>Shvat</b></dt> 
<dd>Can also be spelled Shevat</dd> 
<dt><b>Tamuz</b></dt> 
<dd>Can also be spelled Tammuz</dd> 
<dt><b>Adar A</b></dt> 
<dd>Can also be spelled Adar 1, Adar I, אדר א or אדר 1.</dd> 
<dt><b>Adar B</b></dt> 
<dd>Can also be spelled Adar 2, Adar II, אדר ב or אדר 2.</dd> 
<dt><b>Iyar</b></dt> 
<dd>Can also be spelled Iyyar.  </dd>
</dl>
<p>For certain religious reasons, the year cannot start on a Sunday, Wednesday or Friday. To adjust for this, a day is taken off Kislev or added to Heshvan. Thus, a regular year can have from 353 to 355 days, and a leap year from 383 to 385.</p>
<p>When Kislev or Heshvan is short, it is called <i>chaser</i>, or lacking. When it is long, it is called <i>shalem</i>, or full.</p>
<p>The Jewish date changes at sunset. However, <b>Remind</b> will change the date at midnight, not sunset. So in the period between sunset and midnight, <b>Remind</b> will be a day earlier than the true Jewish date. This should not be much of a problem in practice.</p>
<p>The computations for the Jewish calendar were based on the program &quot;hdate&quot; written by Amos Shapir of the Hebrew University of Jerusalem, Israel. He also supplied the preceding explanation of the calendar.</p>
<p><b>HEBREW DATE FUNCTIONS</b></p>
<dl> 
<dt><b>hebday(d_date)</b></dt> 
<dd>Returns the day of the Hebrew month corresponding to the <i>date</i> parameter. For example, 12 April 1993 corresponds to 21 Nisan 5753. Thus, hebday('1993/04/12') returns 21.</dd> 
<dt><b>hebmon(d_date)</b></dt> 
<dd>Returns the name of the Hebrew month corresponding to <i>date</i>. For example, hebmon('1993/04/12') returns &quot;Nisan&quot;.</dd> 
<dt><b>ivritmon(d_date)</b></dt> 
<dd>Returns the name of the Hebrew month corresponding to <i>date</i>, in UTF-8-encoded Hebrew script. For example, ivritmon('1993/04/12') returns &quot;ניסן&quot;.</dd> 
<dt><b>hebyear(d_date)</b></dt> 
<dd>Returns the Hebrew year corresponding to <i>date</i>. For example, hebyear('1993/04/12') returns 5753.</dd> 
<dt><b>hebdate(i_day, s_hebmon [,id_yrstart [,i_jahr [,i_aflag]]])</b></dt> 
<dd>The <b>hebdate()</b> function is the most complex of the Hebrew support functions. It can take from 2 to 5 arguments. It returns a <b>DATE</b> corresponding to the Hebrew date.</dd>
</dl>

<p>The <i>day</i> parameter can range from 1 to 30, and specifies the day of the Hebrew month. The <i>hebmon</i> parameter is a string that must name one of the Hebrew months specified above. Note that the month must be spelled out in full, and use either the English transliteration shown previously, or the Hebrew spelling <i>encoded in UTF-8</i>. You can also specify &quot;Adar A&quot; and &quot;Adar B.&quot; Month names are not case-sensitive.</p><p>The <i>yrstart</i> parameter can either be a <b>DATE</b> or an <b>INT</b>. If it is a <b>DATE</b>, then the <b>hebdate()</b> scans for the first Hebrew date on or after that date. For example:</p>

<pre>		hebdate(15, &quot;Nisan&quot;, '1990/01/01')</pre>
<p>returns 1990/03/30, because that is the first occurrence of 15 Nisan on or after 1 January 1990.</p>
<p>If <i>yrstart</i> is an <b>INT</b>, it is interpreted as a Hebrew year. Thus:</p>

<pre>		hebdate(22, &quot;Kislev&quot;, 5756)</pre>
<p>returns 1995/12/15, because that date corresponds to 22 Kislev, 5756. Note that none of the Hebrew date functions will work with dates outside <b>Remind's</b> normal range for dates.</p>
<p>If <i>yrstart</i> is not supplied, it defaults to <b>today()</b>.</p>
<p>The <i>jahr</i> modifies the behaviour of <b>hebdate()</b> as follows:</p>
<p>If <i>jahr</i> is 0 (the default), then <b>hebdate()</b> keeps scanning until it finds a date that exactly satisfies the other parameters. For example:</p>

<pre>		hebdate(30, &quot;Adar A&quot;, 1993/01/01)</pre>
<p>returns 1995/03/02, corresponding to 30 Adar A, 5755, because that is the next occurrence of 30 Adar A after 1 January, 1993. This behaviour is appropriate for Purim Katan, which only appears in leap years.</p>
<p>If <i>jahr</i> is 1, then the date is modified as follows:</p>
<dl> 
<dt>o</dt> 
<dd>30 Heshvan is converted to 1 Kislev in years when Heshvan is <i>chaser</i></dd> 
<dt>o</dt> 
<dd>30 Kislev is converted to 1 Tevet in years when Kislev is <i>chaser</i></dd> 
<dt>o</dt> 
<dd>30 Adar A is converted to 1 Nisan in non-leapyears</dd> 
<dt>o</dt> 
<dd>Other dates in Adar A are moved to the corresponding day in Adar in non-leapyears</dd>
</dl>
<p>This behaviour is appropriate for smachot (joyous occasions) and for some jahrzeits - see &quot;JAHRZEITS.&quot;</p>
<p>if <i>jahr</i> is 2, then the date is modified as follows:</p>
<dl> 
<dt>o</dt> 
<dd>30 Kislev and 30 Heshvan are converted to 29 Kislev and 29 Heshvan, respectively, if the month is <i>chaser</i></dd> 
<dt>o</dt> 
<dd>30 Adar A is converted to 30 Shvat in non-leapyears</dd> 
<dt>o</dt> 
<dd>Other dates in Adar A are moved to the corresponding day in Adar in non-leapyears</dd>
</dl>
<p>if <i>jahr</i> is not 0, 1, or 2, it is interpreted as a Hebrew year, and the behaviour is calculated as described in the next section, &quot;JAHRZEITS.&quot;</p>
<p>The <i>aflag</i> parameter modifies the behaviour of the function for dates in Adar during leap years. The <i>aflag</i> is <i>only</i> used if <i>yrstart</i> is a <b>DATE</b> type.</p>
<p>The <i>aflag</i> only affects date calculations if <i>hebmon</i> is specified as &quot;Adar&quot;. In leap years, the following algorithm is followed:</p>
<dl> 
<dt>o</dt> 
<dd>If <i>aflag</i> is 0, then the date is triggered in Adar B. This is the default.</dd> 
<dt>o</dt> 
<dd>If <i>aflag</i> is 1, then the date is triggered in Adar A. This may be appropriate for jahrzeits in the Ashkenazi tradition; consult a rabbi.</dd> 
<dt>o</dt> 
<dd>If <i>aflag</i> is 2, then the date is triggered in both Adar A and Adar B of a leap year. Some Ashkenazim perform jahrzeit in both Adar A and Adar B.</dd>
</dl> <p><b>JAHRZEITS</b></p>
<p>A jahrzeit is a yearly commemoration of someone's death. It normally takes place on the anniversary of the death, but may be delayed if burial is delayed - consult a rabbi for more information.</p>
<p>In addition, because some months change length, it is not obvious which day the anniversary of a death is. The following rules are used:</p>
<dl> 
<dt>o</dt> 
<dd>If the death occurred on 30 Heshvan, and Heshvan in the year after the death is <i>chaser</i>, then the jahrzeit is observed on 29 Heshvan in years when Heshvan is <i>chaser</i>. Otherwise, the jahrzeit is observed on 1 Kislev when Heshvan is <i>chaser</i>.</dd> 
<dt>o</dt> 
<dd>If the death occurred on 30 Kislev, and Kislev in the year after the death is <i>chaser</i>, then the jahrzeit is observed on 29 Kislev in years when Kislev is <i>chaser</i>. Otherwise, the jahrzeit is observed on 1 Tevet when Kislev is <i>chaser</i>.</dd> 
<dt>o</dt> 
<dd>If the death occurred on 1-29 Adar A, it is observed on 1-29 Adar in non-leapyears.</dd> 
<dt>o</dt> 
<dd>If the death occurred on 30 Adar A, it is observed on 30 Shvat in a non-leapyear.</dd>
</dl>
<p>Specifying a Hebrew year for the <i>jahr</i> parameter causes the correct behaviour to be selected for a death in that year. You may also have to specify <i>aflag</i>, depending on your tradition.</p>
<p>The jahrzeit information was supplied by Frank Yellin, who quoted &quot;The Comprehensive Hebrew Calendar&quot; by Arthur Spier, and &quot;Calendrical Calculations&quot; by E. M. Reingold and Nachum Dershowitz.</p> <h2>OUT-OF-BAND REMINDERS</h2>
<p>The <b>SPECIAL</b> keyword is used to transmit &quot;out-of-band&quot; information to <b>Remind</b> backends, such as <b>tkremind</b> or <b>Rem2PS</b>. They are used only when piping data from a <b>remind -p</b> line. (Note that the COLOR special is an exception; it works similarly to MSG when the <b>-p</b> option is not supplied.)</p>
<p>The various <b>SPECIAL</b>s recognized are particular for each backend; however, there are four <b>SPECIAL</b>s that all backends should attempt to support. They are currently supported by <b>Rem2PS</b>, <b>tkremind</b> and <b>rem2html</b>.</p>
<p>The <b>SHADE</b> special replaces the <b>psshade()</b> function. Use it like this:</p>

<pre>	REM Sat Sun SPECIAL SHADE 128
	REM Mon SPECIAL SHADE 255 0 0</pre>
<p>The <b>SHADE</b> keyword is followed by either one or three numbers, from 0 to 255. If one number is supplied, it is interpreted as a grey-scale value from black (0) to white (255). If three numbers are supplied, they are interpreted as RGB components from minimum (0) to maximum (255). The example above shades weekends a fairly dark grey and makes Mondays a fully-saturated red. (These shadings appear in calendars produced by <b>Rem2PS</b>, <b>tkremind</b> and <b>rem2html</b>.)</p>
<p>The <b>MOON</b> special replaces the <b>psmoon()</b> function. Use it like this:</p>

<pre>	REM [moondate(0)] SPECIAL MOON 0
	REM [moondate(1)] SPECIAL MOON 1
	REM [moondate(2)] SPECIAL MOON 2
	REM [moondate(3)] SPECIAL MOON 3</pre>
<p>These draw little moons on the various calendars. The complete syntax of the <b>MOON</b> special is as follows:</p>

<pre>	... SPECIAL MOON phase moonsize fontsize msg</pre>
<p><i>Phase</i> is a number from 0 to 3, with 0 representing a new moon, 1 the first quarter, 2 a full moon and 3 the last quarter.</p>
<p><i>moonsize</i> is the diameter in PostScript units of the moon to draw. If omitted or supplied as -1, the backend chooses an appropriate size.</p>
<p><i>fontsize</i> is the font size in PostScript units of the <i>msg</i></p>
<p><i>Msg</i> is additional text that is placed near the moon glyph.</p>
<p>Note that only the <b>Rem2PS</b> backend supports <i>moonsize</i> and <i>fontsize</i>; the other backends use fixed sizes.</p>
<p>The <b>COLOR</b> special lets you place colored reminders in the calendar. Use it like this:</p>

<pre>	REM ... SPECIAL COLOR 255 0 0 This is a bright red reminder
	REM ... SPECIAL COLOR 0 128 0 This is a dark green reminder</pre>
<p>You can spell COLOR either the American way (&quot;COLOR&quot;) or the British way (&quot;COLOUR&quot;). This manual will use the American way.</p>
<p>Immediately following COLOR should be three decimal numbers ranging from 0 to 255 specifying red, green and blue intensities, respectively. The rest of the line is the text to put in the calendar.</p>
<p>The COLOR special is &quot;doubly special&quot;, because in agenda mode, <b>remind</b> treats a COLOR special just like a MSG-type reminder. Also, if you invoke <b>Remind</b> with <b>-@</b>[<i>n</i>], then it approximates SPECIAL COLOR reminders on your terminal.</p>
<p>See also the documentation of the <b>$DefaultColor</b> system variable in the section &quot;SYSTEM VARIABLES&quot;.</p>
<p>The <b>WEEK</b> special lets you place annotations such as the week number in the calendar. For example, this would number each Monday with the ISO 8601 week number. The week number is shown like this: &quot;(W<i>n</i>)&quot; in this example, but you can put whatever text you like after the WEEK keyword.</p>

<pre>	REM Monday SPECIAL WEEK (W[weekno()])</pre> <h2>MISCELLANEOUS</h2>
<p><b>COMMAND AND KEYWORD ABBREVIATIONS</b></p>
<p>The following tokens can be abbreviated:</p>
<dl> 
<dt>o</dt> 
<dd><b>CLEAR-OMIT-CONTEXT</b> --&gt; <b>CLEAR</b></dd> 
<dt>o</dt> 
<dd><b>PUSH-OMIT-CONTEXT</b> --&gt; <b>PUSH</b></dd> 
<dt>o</dt> 
<dd><b>POP-OMIT-CONTEXT</b> --&gt; <b>POP</b></dd> 
<dt>o</dt> 
<dd><b>DUMPVARS</b> --&gt; <b>DUMP</b></dd> 
<dt>o</dt> 
<dd><b>BANNER</b> --&gt; <b>BAN</b></dd> 
<dt>o</dt> 
<dd><b>INCLUDE</b> --&gt; <b>INC</b></dd> 
<dt>o</dt> 
<dd><b>MAYBE-UNCOMPUTABLE</b> --&gt; <b>MAYBE</b></dd> 
<dt>o</dt> 
<dd><b>SCANFROM</b> --&gt; <b>SCAN</b></dd>
</dl>
<p><b>NIFTY EXAMPLES</b></p>
<p>This section is a sampling of what you can do with <b>Remind</b>.</p>

<pre>	REM 5 Feb 1991 AT 14:00 +45 *30 \
	RUN mail -s &quot;Meeting at %2&quot; $LOGNAME &lt;/dev/null &amp;</pre>
<p>On 5 February, 1991, this reminder will mail you reminders of a 2:00pm meeting at 1:15, 1:45 and 2:00. The subject of the mail message will be &quot;Meeting at 2:00pm&quot; and the body of the message will be blank.</p>

<pre>	REM AT 17:00 RUN echo &quot;5:00pm - GO HOME!&quot; | xless -g +0+0 &amp;</pre>
<p>This reminder will pop up an xless window at 5:00pm every day. The xless window will contain the line &quot;5:00pm - GO HOME!&quot;</p>

<pre>	REM AT 23:59 RUN (sleep 120; remind -a [filename()]) &amp;</pre>
<p>This reminder will run at one minute to midnight. It will cause a new <b>Remind</b> process to start at one minute past midnight. This allows you to have a continuous reminder service so you can work through the night and still get timed reminders for early in the morning. Note that this trick is no longer necessary, providing you run <b>Remind</b> in daemon mode.</p>

<pre>	remind -c12 /dev/null Jan 1993</pre>
<p>This invocation of <b>Remind</b> will cause it to print a calendar for 1993, with all entries left blank.</p>

<pre>	REM CAL [trigdate()-date(year(trigdate()), 1, 1)+1]</pre>
<p>This example puts an entry in each box of a calendar showing the number (1-365 or 366) of the day of the year.</p>

<pre>	REM Tue 2 Nov SATISFY (year(trigdate())%4) == 0
	IF trigvalid()
		REM [trigdate()] ++5 MSG \
		U.S. Presidential Election!!
	ENDIF</pre>
<p>This example warns you 5 days ahead of each American presidential election. The first <b>REM</b> command calculates the first Tuesday after the first Monday in November. (This is equivalent to the first Tuesday on or after 2 November.) The <b>SATISFY</b> clause ensures that the trigger date is issued only in election years, which are multiples of 4. The second <b>REM</b> command actually issues the reminder.</p>
<p><b>DETAILS ABOUT TRIGGER COMPUTATION</b></p>
<p>Here is a <i>conceptual</i> description of how triggers are calculated. Note that <b>Remind</b> actually uses a much more efficient procedure, but the results are the same as if the conceptual procedure had been followed.</p>
<p><b>Remind</b> starts from the current date (that is, the value of <b>today()</b>) and scans forward, examining each day one at a time until it finds a date that satisfies the trigger, or can prove that no such dates (on or later than <b>today()</b>) exist.</p>
<p>If <b>Remind</b> is executing a <b>SATISFY</b>-type reminder, it evaluates the expression with <b>trigdate()</b> set to the date found above. If the expression evaluates to zero or the null string, <b>Remind</b> continues the scanning procedure described above, starting with the day after the trigger found above.</p>
<p>The <b>SCANFROM</b> clause (having a syntax similar to <b>UNTIL</b>) can modify the search strategy used. In this case, <b>Remind</b> begins the scanning procedure at <i>scan_date</i>, which is the date specified in the <b>SCANFROM</b> clause. For example:</p>

<pre>	REM Mon 1 SCANFROM 17 Jan 1992 MSG Foo</pre>
<p>The example above will always have a trigger date of Monday, 3 February 1992. That is because <b>Remind</b> starts scanning from 17 January 1992, and stops scanning as soon as it hits a date that satisfies &quot;Mon 1.&quot;</p>
<p>The main use of <b>SCANFROM</b> is in situations where you want to calculate the positions of floating holidays. Consider the Labour Day example shown much earlier. Labour Day is the first Monday in September. It can move over a range of 7 days. Consider the following sequence:</p>

<pre>	REM Mon 1 Sept SCANFROM [today()-7] ADDOMIT MSG Labour Day
	REM Mon AFTER MSG Hello</pre>
<p>The <b>SCANFROM</b> clause makes sure that <b>Remind</b> begins scanning from 7 days before the current date. This ensures that Labour Day for the current year will continue to be triggered until 7 days after it has occurred. This allows you to safely use the AFTER keyword as shown.</p>
<p>As a special case, you can simply use a negative number after SCANFROM; a negative number -N is interpreted as N days before today. Thus, the previous example could also be written like this:</p>

<pre>	REM Mon 1 Sept SCANFROM -7 ADDOMIT MSG Labour Day
	REM Mon AFTER MSG Hello</pre>
<p>A SCANFROM that specifies a full date is called an <i>absolute SCANFROM</i> and a SCANFROM that specifies a negative number is called a <i>relative SCANFROM</i>.</p>
<p>In general, use <b>SCANFROM</b> as shown for safe movable <b>OMITs</b>. The amount you should scan back by (7 days in the example above) depends on the number of possible consecutive <b>OMITted</b> days that may occur, and on the range of the movable holiday. Generally, a value of 7 is safe.</p>
<p>The <b>FROM</b> clause operates almost like the counterpoint to <b>UNTIL</b>. It prevents the reminder from triggering before the <b>FROM</b> date. For example, the following reminder:</p>

<pre>	REM Mon Thu FROM 23 Jul 2007 UNTIL 2 Aug 2007 MSG Test</pre>
<p>will trigger on Mondays and Thursdays between 23 July 2007 and 2 August 2007 inclusive.</p>
<p><b>FROM</b> is really just syntactic sugar; you could implement the reminder above as follows:</p>

<pre>	REM Mon Thu SCANFROM [max(today(), '2007-07-23')] \
            UNTIL 2 Aug 2007 MSG Test</pre>
<p>but that's a lot harder to read. Internally, <b>Remind</b> treats <b>FROM</b> exactly as illustrated using <b>SCANFROM</b>. For that reason, you cannot use both <b>FROM</b> and <b>SCANFROM</b>.</p>
<p>Note that if you use one <b>REM</b> command to calculate a trigger date, perform date calculations (addition or subtraction, for example) and then use the modified date in a subsequent <b>REM</b> command, the results <i>may not be what you intended.</i> This is because you have circumvented the normal scanning mechanism. You should try to write <b>REM</b> commands that compute trigger dates that can be used unmodified in subsequent <b>REM</b> commands. The file &quot;defs.rem&quot; that comes with the <b>Remind</b> distribution contains examples.</p>
<p><b>DETAILS ABOUT TRIGVALID()</b></p>
<p>The <b>trigvalid()</b> function returns 1 if <b>Remind</b> could find a trigger date for the previous <b>REM</b> or <b>IFTRIG</b> command. More specifically, it returns 1 if <b>Remind</b> finds a date <i>not before the starting</i> <i>date of the scanning</i> that satisfies the trigger. In addition, there is one special case in which <b>trigvalid()</b> returns 1 and <b>trigdate()</b> returns a meaningful result:</p>
<p>If the <b>REM</b> or <b>IFTRIG</b> command did not contain an <b>UNTIL</b> or <b>SATISFY</b> clause, and contained all of the <i>day</i>, <i>month</i> and <i>year</i> components, then <b>Remind</b> will correctly compute a trigger date, even if it happens to be before the start of scanning. Note that this behaviour is not true for versions of <b>Remind</b> prior to 03.00.01.</p>
 <h2>FILES</h2>
<p>The traditional location of your reminders file or directory is:</p>

<pre>        $HOME/.reminders</pre>
<p>where <b>$HOME</b> is your home directory.</p>
<p><b>Remind</b> ships with some preinstalled files for holidays and language packs. These are located in the following directory:</p>

<pre>        /usr/share/remind/</pre>
<p>Do not hard-code the above directory in your reminder files. Instead, use the value of the $SysInclude system variable.</p> <h2>AUTHOR</h2>
<p>Dianne Skoll &lt;dianne@skoll.ca&gt; wrote <b>Remind</b>. The moon phase code was copied largely unmodified from &quot;moontool&quot; by John Walker. The moonrise/moonset code comes from https://github.com/signetica/MoonRise by Stephen R. Schmitt and Cyrus Rahman. The sunrise and sunset functions use ideas from programs by Michael Schwartz and Marc T. Kaufman. The Hebrew calendar support was taken from &quot;hdate&quot; by Amos Shapir. The supported languages and their translators are listed below. Languages marked &quot;complete&quot; support error messages in that language; all others only support the substitution filter mechanism and month/day names.</p>
<p><b>German</b> -- Wolfgang Thronicke</p>
<p><b>Dutch</b> -- Willem Kasdorp and Erik-Jan Vens</p>
<p><b>Finnish</b> -- Mikko Silvonen (complete)</p>
<p><b>French</b> -- Laurent Duperval (complete)</p>
<p><b>Norwegian</b> -- Trygve Randen</p>
<p><b>Danish</b> -- Mogens Lynnerup</p>
<p><b>Polish</b> -- Jerzy Sobczyk (complete)</p>
<p><b>Brazilian Portuguese</b> -- Marco Paganini (complete)</p>
<p><b>Italian</b> -- Valerio Aimale</p>
<p><b>Romanian</b> -- Liviu Daia</p>
<p><b>Spanish</b> -- Rafa Couto</p>
<p><b>Icelandic</b> -- Björn Davíðsson</p> <h2>BUGS</h2>
<p>If you find a bug in Remind, please report it to: dianne@skoll.ca</p>
<p>There's no good reason why read-only system variables are not implemented as functions, or why functions like <b>version()</b>, etc. are not implemented as read-only system variables.</p>
<p>Hebrew dates in <b>Remind</b> change at midnight instead of sunset.</p>
<p><b>Remind</b> has some built-in limits (for example, number of global <b>OMIT</b>s.)</p> <h2>BIBLIOGRAPHY</h2>
<p>Nachum Dershowitz and Edward M. Reingold, &quot;Calendrical Calculations&quot;, <i>Software-Practice and Experience</i>, Vol. 20(9), Sept. 1990, pp 899-928.</p>
<p>L. E. Doggett, <i>Almanac for computers for the year 1978</i>, Nautical Almanac Office, USNO.</p>
<p>Richard Siegel and Michael and Sharon Strassfeld, <i>The First Jewish</i> <i>Catalog</i>, Jewish Publication Society of America.</p>
<p>Jean Meeus, <i>Astronomical Algorithms, Second Edition</i>, Willmann-Bell, Inc.</p>
 <h2>HOME PAGE</h2>
<p>https://dianne.skoll.ca/projects/remind/</p> <h2>MAILING LIST</h2>
<p>https://dianne.skoll.ca/mailman/listinfo/remind-fans</p> <h2>SEE ALSO</h2>
<p><b>rem</b>(1), <b>rem2ps</b>(1), <b>rem2pdf</b>(1), <b>tkremind</b>(1), <b>rem2html</b>(1)</p>
