---
title: "sudoreplay(8)"
name: "sudoreplay"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sudoreplay/"
description: "sudoreplay – replay sudo session logs"
---

<p><code>sudoreplay</code> – replay sudo session logs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sudoreplay</code></td> <td>[<code>-FhnRS</code>] [<code>-d</code> <var>dir</var>] [<code>-f</code> <var>filter</var>] [<code>-m</code> <var>num</var>] [<code>-s</code> <var>num</var>] ID[<var>@offset</var>]</td> </tr>
</table><table> <tr> <td><code>sudoreplay</code></td> <td>[<code>-h</code>] [<code>-d</code> <var>dir</var>] <code>-l</code> [search expression]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sudoreplay</code> plays back or lists the output logs created by <code>sudo</code>. When replaying, <code>sudoreplay</code> can play the session back in real-time, or the playback speed may be adjusted (faster or slower) based on the command line options.</p>
<p>The <i>ID</i> should either be a six character sequence of digits and upper case letters, e.g., “0100A5” or a path name. The <i>ID</i> may include an optional <var>@offset</var> suffix which may be used to start replaying at a specific time offset. The <var>@offset</var> is specified as a number in seconds since the start of the session with an optional decimal fraction.</p>
<p>Path names may be relative to the I/O log directory /var/log/sudo-io (unless overridden by the <code>-d</code> option) or fully qualified, beginning with a ‘<code>/</code>’ character. When a command is run via <code>sudo</code> with <i>log_output</i> enabled in the <i>sudoers</i> file, a “TSID=ID” string is logged via <a href="/docs/linux/man/3-syslog/">syslog</a>(3) or to the <code>sudo</code> log file. The <i>ID</i> may also be determined using <code>sudoreplay</code>'s list mode.</p>
<p>In list mode, <code>sudoreplay</code> can be used to find the ID of a session based on a number of criteria such as the user, tty, or command run.</p>
<p>In replay mode, if the standard input and output are connected to a terminal and the <code>-n</code> option is not specified, <code>sudoreplay</code> will operate interactively. In interactive mode, <code>sudoreplay</code> will attempt to adjust the terminal size to match that of the session and write directly to the terminal (not all terminals support this). Additionally, it will poll the keyboard and act on the following keys:</p>
<dl> 
<dt>‘<code>\n</code>’ or ‘<code>\r</code>’</dt> 
<dd>Skip to the next replay event; useful for long pauses.</dd> 
<dt>‘<code> </code>’ (space)</dt> 
<dd>Pause output; press any key to resume.</dd> 
<dt>‘<code>&lt;</code>’</dt> 
<dd>Reduce the playback speed by one half.</dd> 
<dt>‘<code>&gt;</code>’</dt> 
<dd>Double the playback speed.</dd>
</dl>
<p>The session can be interrupted via control-C. When the session has finished, the terminal is restored to its original size if it was changed during playback.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code> <var>dir</var>, <code>--directory</code>=<var>dir</var></dt> 
<dd>Store session logs in <var>dir</var> instead of the default, /var/log/sudo-io.</dd> 
<dt><code>-f</code> <var>filter</var>, <code>--filter</code>=<var>filter</var></dt> 
<dd>Select which I/O type(s) to display. By default, <code>sudoreplay</code> will display the command's standard output, standard error, and tty output. The <var>filter</var> argument is a comma-separated list, consisting of one or more of following: <i>stdin</i>, <i>stdout</i>, <i>stderr</i>, <i>ttyin</i>, and <i>ttyout</i>.</dd> 
<dt><code>-F</code>, <code>--follow</code></dt> 
<dd>Enable “follow mode”. When replaying a session, <code>sudoreplay</code> will ignore end-of-file and keep replaying until the log is complete. This can be used to replay a session that is still in progress, similar to “tail -f”. An I/O log file is considered to be complete when the write bits have been cleared on the session's timing file. Versions of <code>sudo</code> prior to 1.9.1 do not clear the write bits upon completion.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display a short help message to the standard output and exit.</dd> 
<dt><code>-l</code>, <code>--list</code> [<var>search expression</var>]</dt> 
<dd>Enable “list mode”. In this mode, <code>sudoreplay</code> will list available sessions in a format similar to the <code>sudo</code> log file format, sorted by file name (or sequence number). Any control characters present in the log data are formatted in octal with a leading ‘<code>#</code>’ character. For example, a horizontal tab is displayed as ‘<code>#011</code>’ and an embedded carriage return is displayed as ‘<code>#015</code>’. Space characters in the command name and arguments are also formatted in octal. <p>If a <var>search expression</var> is specified, it will be used to restrict the IDs that are displayed. An expression is composed of the following predicates:</p> <dl> 
<dt>command <var>pattern</var></dt> 
<dd>Evaluates to true if the command run matches the POSIX extended regular expression <var>pattern</var>.</dd> 
<dt>cwd <var>directory</var></dt> 
<dd>Evaluates to true if the command was run with the specified current working directory.</dd> 
<dt>fromdate <var>date</var></dt> 
<dd>Evaluates to true if the command was run on or after <var>date</var>. See Date and time format for a description of supported date and time formats.</dd> 
<dt>group <var>runas_group</var></dt> 
<dd>Evaluates to true if the command was run with the specified <var>runas_group</var>. Unless a <var>runas_group</var> was explicitly specified when <code>sudo</code> was run this field will be empty in the log.</dd> 
<dt>host <var>hostname</var></dt> 
<dd>Evaluates to true if the command was run on the specified <var>hostname</var>.</dd> 
<dt>runas <var>runas_user</var></dt> 
<dd>Evaluates to true if the command was run as the specified <var>runas_user</var>. By default, <code>sudo</code> runs commands as the <b>root</b> user.</dd> 
<dt>todate <var>date</var></dt> 
<dd>Evaluates to true if the command was run on or prior to <var>date</var>. See Date and time format for a description of supported date and time formats.</dd> 
<dt>tty <var>tty name</var></dt> 
<dd>Evaluates to true if the command was run on the specified terminal device. The <var>tty name</var> should be specified without the /dev/ prefix, e.g., tty01 instead of /dev/tty01.</dd> 
<dt>user <var>user name</var></dt> 
<dd>Evaluates to true if the ID matches a command run by <var>user name</var>.</dd> </dl> <p>Predicates may be abbreviated to the shortest unique string.</p> <p>Predicates may be combined using <i>and</i>, <i>or</i>, and <i>!</i> operators as well as ‘<code>(</code>’ and ‘<code>)</code>’ grouping (parentheses must generally be escaped from the shell). The <i>and</i> operator is optional, adjacent predicates have an implied <i>and</i> unless separated by an <i>or</i>.</p> </dd> 
<dt><code>-m</code>, <code>--max-wait</code> <var>max_wait</var></dt> 
<dd>Specify an upper bound on how long to wait between key presses or output data. By default, <code>sudoreplay</code> will accurately reproduce the delays between key presses or program output. However, this can be tedious when the session includes long pauses. When the <code>-m</code> option is specified, <code>sudoreplay</code> will limit these pauses to at most <i>max_wait</i> seconds. The value may be specified as a floating point number, e.g., <i>2.5</i>. A <i>max_wait</i> of zero or less will eliminate the pauses entirely.</dd> 
<dt><code>-n</code>, <code>--non-interactive</code></dt> 
<dd>Do not prompt for user input or attempt to re-size the terminal. The session is written to the standard output, not directly to the user's terminal.</dd> 
<dt><code>-R</code>, <code>--no-resize</code></dt> 
<dd>Do not attempt to re-size the terminal to match the terminal size of the session.</dd> 
<dt><code>-S</code>, <code>--suspend-wait</code></dt> 
<dd>Wait while the command was suspended. By default, <code>sudoreplay</code> will ignore the time interval between when the command was suspended and when it was resumed. If the <code>-S</code> option is specified, <code>sudoreplay</code> will wait instead.</dd> 
<dt><code>-s</code>, <code>--speed</code> <var>speed_factor</var></dt> 
<dd>This option causes <code>sudoreplay</code> to adjust the number of seconds it will wait between key presses or program output. This can be used to slow down or speed up the display. For example, a <var>speed_factor</var> of <i>2</i> would make the output twice as fast whereas a <var>speed_factor</var> of <i>.5</i> would make the output twice as slow.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the <code>sudoreplay</code> versions version number and exit.</dd>
</dl> <h3>Date and time format</h3>
<p>The time and date may be specified multiple ways, common formats include:</p>
<dl> 
<dt>HH:MM:SS am MM/DD/CCYY timezone</dt> 
<dd>24 hour time may be used in place of am/pm.</dd> 
<dt>HH:MM:SS am Month, Day Year timezone</dt> 
<dd>24 hour time may be used in place of am/pm, and month and day names may be abbreviated. Month and day of the week names must be specified in English.</dd> 
<dt>CCYY-MM-DD HH:MM:SS</dt> 
<dd>ISO time format</dd> 
<dt>DD Month CCYY HH:MM:SS</dt> 
<dd>The month name may be abbreviated.</dd>
</dl>
<p>Either time or date may be omitted, the am/pm and timezone are optional. If no date is specified, the current day is assumed; if no time is specified, the first second of the specified date is used. The less significant parts of both time and date may also be omitted, in which case zero is assumed.</p>
<p>The following are all valid time and date specifications:</p>
<dl> 
<dt>now</dt> 
<dd>The current time and date.</dd> 
<dt>tomorrow</dt> 
<dd>Exactly one day from now.</dd> 
<dt>yesterday</dt> 
<dd>24 hours ago.</dd> 
<dt>2 hours ago</dt> 
<dd>2 hours ago.</dd> 
<dt>next Friday</dt> 
<dd>The first second of the Friday in the next (upcoming) week. Not to be confused with “this Friday” which would match the Friday of the current week.</dd> 
<dt>last week</dt> 
<dd>The current time but 7 days ago. This is equivalent to “a week ago”.</dd> 
<dt>a fortnight ago</dt> 
<dd>The current time but 14 days ago.</dd> 
<dt>10:01 am 9/17/2009</dt> 
<dd>10:01 am, September 17, 2009.</dd> 
<dt>10:01 am</dt> 
<dd>10:01 am on the current day.</dd> 
<dt>10</dt> 
<dd>10:00 am on the current day.</dd> 
<dt>9/17/2009</dt> 
<dd>00:00 am, September 17, 2009.</dd> 
<dt>10:01 am Sep 17, 2009</dt> 
<dd>10:01 am, September 17, 2009.</dd>
</dl>
<p>Relative time specifications do not always work as expected. For example, the “next” qualifier is intended to be used in conjunction with a day such as “next Monday”. When used with units of weeks, months, years, etc the result will be one more than expected. For example, “next week” will result in a time exactly two weeks from now, which is probably not what was intended. This will be addressed in a future version of <code>sudoreplay</code>.</p> <h3>Debugging sudoreplay</h3>
<p><code>sudoreplay</code> versions 1.8.4 and higher support a flexible debugging framework that is configured via <i>Debug</i> lines in the sudo.conf(5) file.</p>
<p>For more information on configuring sudo.conf(5), refer to its manual.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/sudo.conf</dt> 
<dd>Debugging framework configuration</dd> 
<dt>/var/log/sudo-io</dt> 
<dd>The default I/O log directory.</dd> 
<dt>/var/log/sudo-io/00/00/01/log</dt> 
<dd>Example session log info.</dd> 
<dt>/var/log/sudo-io/00/00/01/log.json</dt> 
<dd>Example session log info (JSON format).</dd> 
<dt>/var/log/sudo-io/00/00/01/stdin</dt> 
<dd>Example session standard input log.</dd> 
<dt>/var/log/sudo-io/00/00/01/stdout</dt> 
<dd>Example session standard output log.</dd> 
<dt>/var/log/sudo-io/00/00/01/stderr</dt> 
<dd>Example session standard error log.</dd> 
<dt>/var/log/sudo-io/00/00/01/ttyin</dt> 
<dd>Example session tty input file.</dd> 
<dt>/var/log/sudo-io/00/00/01/ttyout</dt> 
<dd>Example session tty output file.</dd> 
<dt>/var/log/sudo-io/00/00/01/timing</dt> 
<dd>Example session timing file.</dd>
</dl>
<p>The <i>stdin</i>, <i>stdout</i> and <i>stderr</i> files will be empty unless <code>sudo</code> was used as part of a pipeline for a particular command.</p> <h2>EXAMPLES</h2>
<p>List sessions run by user <i>millert</i>:</p> <pre># sudoreplay -l user millert</pre> <p>List sessions run by user <i>bob</i> with a command containing the string vi:</p> <pre># sudoreplay -l user bob command vi</pre> <p>List sessions run by user <i>jeff</i> that match a regular expression:</p> <pre># sudoreplay -l user jeff command '/bin/[a-z]*sh'</pre> <p>List sessions run by jeff or bob on the console:</p> <pre># sudoreplay -l ( user jeff or user bob ) tty console</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-script/">script</a>(1), sudo.conf(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>sudoreplay</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>sudoreplay</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
