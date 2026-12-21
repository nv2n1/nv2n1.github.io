---

title: "dmesg(1)"
name: "dmesg"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmesg/"
description: "dmesg – print or control the kernel ring buffer"
---

<p>dmesg – print or control the kernel ring buffer</p> <h2>SYNOPSIS</h2>
<p>dmesg [options]</p><p>dmesg --clear</p><p>dmesg --read-clear [options]</p><p>dmesg --console-level level</p><p>dmesg --console-on</p><p>dmesg --console-off</p><h2>DESCRIPTION</h2>
<p><b>dmesg</b> is used to examine or control the kernel ring buffer.</p>
<p>The default action is to display all messages from the kernel ring buffer.</p> <h2>OPTIONS</h2>
<p>The <b>--clear</b>, <b>--read-clear</b>, <b>--console-on</b>, <b>--console-off</b>, and <b>--console-level</b> options are mutually exclusive.</p>
<p><b>-C</b>, <b>--clear</b></p>
<p>Clear the ring buffer.</p>
<p><b>-c</b>, <b>--read-clear</b></p>
<p>Clear the ring buffer after first printing its contents.</p>
<p><b>-D</b>, <b>--console-off</b></p>
<p>Disable the printing of messages to the console.</p>
<p><b>-d</b>, <b>--show-delta</b></p>
<p>Display the timestamp and the time delta spent between messages. If used together with <b>--notime</b> then only the time delta without the timestamp is printed.</p>
<p><b>-E</b>, <b>--console-on</b></p>
<p>Enable printing messages to the console.</p>
<p><b>-e</b>, <b>--reltime</b></p>
<p>Display the local time and the delta in human-readable format. Be aware that conversion to the local time could be inaccurate (see <b>-T</b> for more details).</p>
<p><b>-F</b>, <b>--file</b> <i>file</i></p>
<p>Read the syslog messages from the given <i>file</i>. Note that <b>-F</b> does not support messages in kmsg format. See <b>-K</b> instead.</p>
<p><b>-f</b>, <b>--facility</b> <i>list</i></p>
<p>Restrict output to the given (comma-separated) <i>list</i> of facilities. For example:</p><p><b>dmesg --facility=daemon</b></p>
<p>will print messages from system daemons only. For all supported facilities see the <b>--help</b> output.</p> <p><b>-H</b>, <b>--human</b></p>
<p>Enable human-readable output. See also <b>--color</b>, <b>--reltime</b> and <b>--nopager</b>.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format. The time output format is in &quot;sec.usec&quot; format only, log priority level is not decoded by default (use <b>--decode</b> to split into facility and priority), the other options to control the output format or time format are silently ignored.</p>
<p><b>-K</b>, <b>--kmsg-file</b> <i>file</i></p>
<p>Read the /dev/kmsg messages from the given <i>file</i>. Different record as expected to be separated by a NULL byte.</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Print kernel messages.</p>
<p><b>-L</b>, <b>--color</b>[<b>=</b><i>when</i>]</p>
<p>Colorize the output. The optional argument <i>when</i> can be <b>auto</b>, <b>never</b> or <b>always</b>. If the <i>when</i> argument is omitted, it defaults to <b>auto</b>. The colors can be disabled; for the current built-in default see the <b>--help</b> output. See also the <b>COLORS</b> section below.</p>
<p><b>-l</b>, <b>--level</b> <i>list</i></p>
<p>Restrict output to the given (comma-separated) <i>list</i> of levels. For example:</p><p><b>dmesg --level=err,warn</b></p>
<p>will print error and warning messages only. For all supported levels see the <b>--help</b> output.</p>
<p>Appending a plus <b>+</b> to a level name also includes all higher levels. For example:</p>
<p><b>dmesg --level=err+</b></p>
<p>will print levels <b>err</b>, <b>crit</b>, <b>alert</b> and <b>emerg</b>.</p>
<p>Prepending it will include all lower levels.</p> <p><b>-n</b>, <b>--console-level</b> <i>level</i></p>
<p>Set the <i>level</i> at which printing of messages is done to the console. The <i>level</i> is a level number or abbreviation of the level name. For all supported levels see the <b>--help</b> output.</p><p>For example, <b>-n 1</b> or <b>-n emerg</b> prevents all messages, except emergency (panic) messages, from appearing on the console. All levels of messages are still written to <i>/proc/kmsg</i>, so <b>syslogd</b>(8) can still be used to control exactly where kernel messages appear. When the <b>-n</b> option is used, <b>dmesg</b> will <i>not</i> print or clear the kernel ring buffer.</p> <p><b>--noescape</b></p>
<p>The unprintable and potentially unsafe characters (e.g., broken multi-byte sequences, terminal controlling chars, etc.) are escaped in format \x&lt;hex&gt; for security reason by default. This option disables this feature at all. It’s usable for example for debugging purpose together with <b>--raw</b>. Be careful and don’t use it by default.</p>
<p><b>-P</b>, <b>--nopager</b></p>
<p>Do not pipe output into a pager. A pager is enabled by default for <b>--human</b> output.</p>
<p><b>-p</b>, <b>--force-prefix</b></p>
<p>Add facility, level or timestamp information to each line of a multi-line message.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>Print the raw message buffer, i.e., do not strip the log-level prefixes, but all unprintable characters are still escaped (see also <b>--noescape</b>).</p><p>Note that the real raw format depends on the method how <b>dmesg</b> reads kernel messages. The <i>/dev/kmsg</i> device uses a different format than <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2). For backward compatibility, <b>dmesg</b> returns data always in the <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) format. It is possible to read the real raw data from <i>/dev/kmsg</i> by, for example, the command 'dd if=/dev/kmsg iflag=nonblock'.</p> <p><b>-S</b>, <b>--syslog</b></p>
<p>Force <b>dmesg</b> to use the <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) kernel interface to read kernel messages. The default is to use <i>/dev/kmsg</i> rather than <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) since kernel 3.5.0.</p>
<p><b>-s</b>, <b>--buffer-size</b> <i>size</i></p>
<p>Use a buffer of <i>size</i> to query the kernel ring buffer. This is 16392 by default. (The default kernel syslog buffer size was 4096 at first, 8192 since 1.3.54, 16384 since 2.1.113.) If you have set the kernel buffer to be larger than the default, then this option can be used to view the entire buffer.</p>
<p><b>-T</b>, <b>--ctime</b></p>
<p>Print human-readable timestamps.</p><p><b>Be aware that the timestamp could be inaccurate!</b> The <b>time</b> source used for the logs is <b>not updated after</b> system <b>SUSPEND</b>/<b>RESUME</b>. Timestamps are adjusted according to current delta between boottime and monotonic clocks, this works only for messages printed after last resume.</p> <p><b>--since</b> <i>time</i></p>
<p>Display record since the specified time. Supported is the subsecond granularity. The time is possible to specify in absolute way as well as by relative notation (e.g. '1 hour ago'). Be aware that the timestamp could be inaccurate and see <b>--ctime</b> for more details.</p>
<p><b>--until</b> <i>time</i></p>
<p>Display record until the specified time. Supported is the subsecond granularity. The time is possible to specify in absolute way as well as by relative notation (e.g. '1 hour ago'). Be aware that the timestamp could be inaccurate and see <b>--ctime</b> for more details.</p>
<p><b>-t</b>, <b>--notime</b></p>
<p>Do not print kernel’s timestamps.</p>
<p><b>--time-format</b> <i>format</i></p>
<p>Print timestamps using the given <i>format</i>, which can be <b>ctime</b>, <b>reltime</b>, <b>delta</b>, <b>iso</b> or <b>raw</b>. The first three formats are aliases of the time-format-specific options. The <b>raw</b> format uses the default timestamp format showing seconds since boot. The <b>iso</b> format is a <b>dmesg</b> implementation of the ISO-8601 timestamp format. The purpose of this format is to make the comparing of timestamps between two systems, and any other parsing, easy. The definition of the <b>iso</b> timestamp is: YYYY-MM-DD&lt;T&gt;HH:MM:SS,&lt;microseconds&gt;←+&gt;&lt;timezone offset from UTC&gt;.</p><p>The <b>iso</b> format has the same issue as <b>ctime</b>: the time may be inaccurate when a system is suspended and resumed.</p>
<p><b>--time-format</b> may be used multiple times with different values for <i>format</i> to output each specified format.</p>
<p>The <b>delta</b> always follows <b>ctime</b> or <b>raw</b> if specified together.</p> <p><b>-u</b>, <b>--userspace</b></p>
<p>Print userspace messages.</p>
<p><b>-w</b>, <b>--follow</b></p>
<p>Wait for new messages. This feature is supported only on systems with a readable <i>/dev/kmsg</i> (since kernel 3.5.0).</p>
<p><b>-W</b>, <b>--follow-new</b></p>
<p>Wait and print only new messages.</p>
<p><b>-x</b>, <b>--decode</b></p>
<p>Decode facility and level (priority) numbers to human-readable prefixes.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>COLORS</h2>
<p>The output colorization is implemented by <b>terminal-colors.d</b>(5) functionality. Implicit coloring can be disabled by an empty file</p> <p><i>/etc/terminal-colors.d/dmesg.disable</i> <br/>
</p> <p>for the <b>dmesg</b> command or for all tools by</p> <p><i>/etc/terminal-colors.d/disable</i> <br/>
</p> <p>Since version 2.41, the $NO_COLOR environment variable is also supported to disable output colorization unless explicitly enabled by a command-line option.</p>
<p>The user-specific <i>$XDG_CONFIG_HOME/terminal-colors.d</i> or <i>$HOME/.config/terminal-colors.d</i> overrides the global setting.</p>
<p>Note that the output colorization may be enabled by default, and in this case <i>terminal-colors.d</i> directories do not have to exist yet.</p>
<p>The logical color names supported by <b>dmesg</b> are:</p>
<p><b>subsys</b></p>
<p>The message sub-system prefix (e.g., &quot;ACPI:&quot;).</p>
<p><b>time</b></p>
<p>The message timestamp.</p>
<p><b>timebreak</b></p>
<p>The message timestamp in short ctime format in <b>--reltime</b> or <b>--human</b> output.</p>
<p><b>alert</b></p>
<p>The text of the message with the alert log priority.</p>
<p><b>crit</b></p>
<p>The text of the message with the critical log priority.</p>
<p><b>err</b></p>
<p>The text of the message with the error log priority.</p>
<p><b>warn</b></p>
<p>The text of the message with the warning log priority.</p>
<p><b>segfault</b></p>
<p>The text of the message that inform about segmentation fault.</p> <h2>EXIT STATUS</h2>
<p><b>dmesg</b> can fail reporting permission denied error. This is usually caused by <b>dmesg_restrict</b> kernel setting, please see <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) for more details.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p><b>dmesg</b> was originally written by <i>Theodore Ts’o</i> &lt;tytso@athena.mit.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b>terminal-colors.d</b>(5), <b>syslogd</b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>dmesg</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
