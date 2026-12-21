---

title: "systemd-cat(1)"
name: "systemd-cat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-cat/"
description: "systemd-cat – Connect a pipeline or program's output with the journal"
---

<p>systemd-cat – Connect a pipeline or program's output with the journal</p> <h2>SYNOPSIS</h2>
<p>systemd-cat [OPTIONS...] [COMMAND] [ARGUMENTS...]</p><p>systemd-cat [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p><b>systemd-cat</b> may be used to connect the standard output and error output of a command to the journal, or as a filter tool in a shell pipeline to pass the output the previous pipeline element generates to the journal.</p>
<p>If no parameter is passed, <b>systemd-cat</b> will write everything it reads from standard input (stdin) to the journal.</p>
<p>If parameters are passed, they are executed as command line with standard output (stdout) and standard error output (stderr) connected to the journal, so that all it writes is stored in the journal.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>-t</b>, <b>--identifier=</b></p>
<p>Specify a short string that is used to identify the logging tool. If not specified, no identification string is set for the journal entry, and the executable name (or &quot;cat&quot; if the input is read from a pipe) will be used to describe the log source instead.</p>
<p><b>-p</b>, <b>--priority=</b></p>
<p>Specify the default priority level for the logged messages. Pass one of &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;debug&quot;, or a value between 0 and 7 (corresponding to the same named levels). These priority values are the same as defined by <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3). Defaults to &quot;info&quot;. Note that this simply controls the default, individual lines may be logged with different levels if they are prefixed accordingly. For details, see <b>--level-prefix=</b> below.</p>
<p><b>--stderr-priority=</b></p>
<p>Specifies the default priority level for messages from the process's standard error output (stderr). Usage of this option is the same as the <b>--priority=</b> option, above, and both can be used at once. When both are used, <b>--priority=</b> will specify the default priority for standard output (stdout).</p><p>If <b>--stderr-priority=</b> is not specified, messages from stderr will still be logged, with the same default priority level as stdout.</p>
<p>Also, note that when stdout and stderr use the same default priority, the messages will be strictly ordered, because one channel is used for both. When the default priority differs, two channels are used, and so stdout messages will not be strictly ordered with respect to stderr messages - though they will tend to be approximately ordered.</p>
<p>Added in version 241.</p> <p><b>--level-prefix=</b></p>
<p>Controls whether lines read are parsed for syslog priority level prefixes. If enabled (the default), a line prefixed with a priority prefix such as &quot;&lt;5&gt;&quot; is logged at priority 5 (&quot;notice&quot;), and similarly for the other priority levels. Takes a boolean argument.</p>
<p><b>--namespace=</b></p>
<p>Specifies the journal namespace to which the standard IO should be connected. For details about journal namespaces, see <b>systemd-journald.service</b>(8).</p><p>Added in version 256.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Invoke a program</b></p>
<p>This calls /bin/ls with standard output and error connected to the journal:</p>
 <pre># systemd-cat ls</pre> <p><b>Example 2. Usage in a shell pipeline</b></p>
<p>This builds a shell pipeline also invoking /bin/ls and writes the output it generates to the journal:</p>
 <pre># ls | systemd-cat</pre> <p>Even though the two examples have very similar effects, the first is preferable, since only one process is running at a time and both stdout and stderr are captured, while in the second example, only stdout is captured.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1)</p>
