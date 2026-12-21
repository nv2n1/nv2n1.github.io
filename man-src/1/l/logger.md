---

title: "logger(1)"
name: "logger"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logger/"
description: "logger – enter messages into the system log"
---

<p>logger – enter messages into the system log</p> <h2>SYNOPSIS</h2>
<pre><code>logger [options] message</code></pre><h2>DESCRIPTION</h2>
<p><b>logger</b> makes entries in the system log.</p>
<p>When the optional <i>message</i> argument is present, it is written to the log. If it is not present, and the <b>-f</b> option is not given either, then standard input is logged.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--udp</b></p>
<p>Use datagrams (UDP) only. By default the connection is tried to the syslog port defined in <i>/etc/services</i>, which is often 514.</p><p>See also <b>--server</b> and <b>--socket</b> to specify where to connect.</p> <p><b>-e</b>, <b>--skip-empty</b></p>
<p>Ignore empty lines when processing files. An empty line is defined to be a line without any characters. Thus a line consisting only of whitespace is NOT considered empty. Note that when the <b>--prio-prefix</b> option is specified, the priority is not part of the line. Thus an empty line in this mode is a line that does not have any characters after the priority prefix (e.g., <b>&lt;13&gt;</b>).</p>
<p><b>-f</b>, <b>--file</b> <i>file</i></p>
<p>Log the contents of the specified <i>file</i>. This option cannot be combined with a command-line message.</p>
<p><b>-i</b></p>
<p>Log the PID of the <b>logger</b> process with each line.</p>
<p><b>--id</b>[<b>=</b><i>id</i>]</p>
<p>Log the PID of the <b>logger</b> process with each line. When the optional argument <i>id</i> is specified, then it is used instead of the <b>logger</b> command’s PID. The use of <b>--id=$$</b> (PPID) is recommended in scripts that send several messages.</p><p>Note that the system logging infrastructure (for example <b>systemd</b> when listening on <i>/dev/log</i>) may follow local socket credentials to override the PID specified in the message. <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1) is able to set those socket credentials to the given <i>id</i>, but only if you have root permissions and a process with the specified PID exists, otherwise the socket credentials are not modified and the problem is silently ignored.</p> <p><b>--journald</b>[<b>=</b><i>file</i>]</p>
<p>Write a <b>systemd</b> journal entry. The entry is read from the given <i>file</i>, when specified, otherwise from standard input. Each line must begin with a field that is accepted by <b>journald</b>; see <b>systemd.journal-fields</b>(7) for details. The use of a MESSAGE_ID field is generally a good idea, as it makes finding entries easy. Examples:</p>
 <pre>logger --journald &lt;&lt;end
MESSAGE_ID=67feb6ffbaf24c5cbec13c008dd72309
MESSAGE=The dogs bark, but the caravan goes on.
DOGS=bark
CARAVAN=goes on
end</pre>  <pre>logger --journald=entry.txt</pre>

<p>Notice that <b>--journald</b> will ignore values of other options, such as priority. If priority is needed it must be within input, and use PRIORITY field. The simple execution of <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) will display MESSAGE field. Use <b>journalctl --output json-pretty</b> to see rest of the fields.</p>
<p>To include newlines in MESSAGE, specify MESSAGE several times. This is handled as a special case, other fields will be stored as an array in the journal if they appear multiple times.</p> <p><b>--msgid</b> <i>msgid</i></p>
<p>Sets the <i>RFC 5424</i> &lt;https://tools.ietf.org/html/rfc5424&gt; MSGID field. Note that the space character is not permitted inside of <i>msgid</i>. This option is only used if <b>--rfc5424</b> is specified as well; otherwise, it is silently ignored.</p>
<p><b>-n</b>, <b>--server</b> <i>server</i></p>
<p>Write to the specified remote syslog <i>server</i> instead of to the system log socket. Unless <b>--udp</b> or <b>--tcp</b> is specified, <b>logger</b> will first try to use UDP, but if this fails a TCP connection is attempted.</p>
<p><b>--no-act</b></p>
<p>Causes everything to be done except for writing the log message to the system log, and removing the connection to the journal. This option can be used together with <b>--stderr</b> for testing purposes.</p>
<p><b>--octet-count</b></p>
<p>Use the <i>RFC 6587</i> &lt;https://tools.ietf.org/html/rfc6587&gt; octet counting framing method for sending messages. When this option is not used, the default is no framing on UDP, and RFC6587 non-transparent framing (also known as octet stuffing) on TCP.</p>
<p><b>-P</b>, <b>--port</b> <i>port</i></p>
<p>Use the specified <i>port</i>. When this option is not specified, the port defaults to <b>syslog</b> for udp and to <b>syslog-conn</b> for tcp connections.</p>
<p><b>-p</b>, <b>--priority</b> <i>priority</i></p>
<p>Enter the message into the log with the specified <i>priority</i>. The priority may be specified numerically or as a <i>facility</i>.<i>level</i> pair. For example, <b>-p local3.info</b> logs the message as informational in the local3 facility. The default is <b>user.notice</b>.</p>
<p><b>--prio-prefix</b></p>
<p>Look for a syslog prefix on every line read from standard input. This prefix is a decimal number within angle brackets that encodes both the facility and the level. The number is constructed by multiplying the facility by 8 and then adding the level. For example, <b>local0.info</b>, meaning facility=16 and level=6, becomes <b>&lt;134&gt;</b>.</p><p>If the prefix contains no facility, the facility defaults to what is specified by the <b>-p</b> option. Similarly, if no prefix is provided, the line is logged using the <i>priority</i> given with <b>-p</b>.</p>
<p>This option doesn’t affect a command-line message. This option is primarily designed for use cases where <b>logger</b> is used in a pipeline (e.g., daemon | logger --prio-prefix) to read multiple messages with different priorities.</p> <p><b>--rfc3164</b></p>
<p>Use the <i>RFC 3164</i> &lt;https://tools.ietf.org/html/rfc3164&gt; BSD syslog protocol to submit messages to a remote server.</p>
<p><b>--rfc5424</b>[<b>=</b><i>without</i>]</p>
<p>Use the <i>RFC 5424</i> &lt;https://tools.ietf.org/html/rfc5424&gt; syslog protocol to submit messages to a remote server. The optional <i>without</i> argument can be a comma-separated list of the following values: <b>notq</b>, <b>notime</b>, <b>nohost</b>.</p><p>The <b>notq</b> value suppresses the time-quality structured data from the submitted message. The time-quality information shows whether the local clock was synchronized plus the maximum number of microseconds the timestamp might be off. The time quality is also automatically suppressed when <b>--sd-id timeQuality</b> is specified.</p>
<p>The <b>notime</b> value (which implies <b>notq</b>) suppresses the complete sender timestamp that is in ISO-8601 format, including microseconds and timezone.</p>
<p>The <b>nohost</b> value suppresses <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2) information from the message header.</p>
<p>The RFC 5424 protocol has been the default for <b>logger</b> since version 2.26.</p> <p><b>-s</b>, <b>--stderr</b></p>
<p>Output the message to standard error as well as to the system log. The complete message is output in the same form as sent to syslog or journald, including priority and possibly other fields. This option is primarily designed for debugging purposes and is often used with <b>--no-act</b>.</p>
<p><b>--sd-id</b> <i>name</i>[<b>@</b><i>digits</i>]</p>
<p>Specifies a structured data element ID for an RFC 5424 message header. The option has to be used before <b>--sd-param</b> to introduce a new element. The number of structured data elements is unlimited. The ID (<i>name</i> plus possibly <b>@</b><i>digits</i>) is case-sensitive and uniquely identifies the type and purpose of the element. The same ID must not exist more than once in a message. The <b>@</b><i>digits</i> part is required for user-defined non-standardized IDs.</p><p><b>logger</b> currently generates the <b>timeQuality</b> standardized element only. RFC 5424 also describes the elements <b>origin</b> (with parameters <b>ip</b>, <b>enterpriseId</b>, <b>software</b> and <b>swVersion</b>) and <b>meta</b> (with parameters <b>sequenceId</b>, <b>sysUpTime</b> and <b>language</b>). These element IDs may be specified without the <b>@</b><i>digits</i> suffix.</p> <p><b>--sd-param</b> <i>name</i>=<i>value</i></p>
<p>Specifies a structured data element parameter, a name and value pair. The option has to be used after <b>--sd-id</b> and may be specified more than once for the same element. Note that the quotation marks around <i>value</i> are required and must be escaped on the command line.</p> <pre>    logger --rfc5424 --sd-id zoo@123             \
                     --sd-param tiger=&quot;hungry&quot;   \
                     --sd-param zebra=&quot;running&quot;  \
                     --sd-id manager@123         \
                     --sd-param onMeeting=&quot;yes&quot;  \
                     &quot;this is message&quot;</pre> <p>produces:</p>
<p><b>&lt;13&gt;1 2015-10-01T14:07:59.168662+02:00 ws kzak - - [timeQuality tzKnown=&quot;1&quot; isSynced=&quot;1&quot; syncAccuracy=&quot;218616&quot;][zoo@123 tiger=&quot;hungry&quot; zebra=&quot;running&quot;][manager@123 onMeeting=&quot;yes&quot;] this is message</b></p> <p><b>-S</b>, <b>--size</b> <i>size</i></p>
<p>Sets the maximum permitted message size to <i>size</i>. The default is 1KiB characters, which is the limit traditionally used and specified in RFC 3164. With RFC 5424, this limit has become flexible. A good assumption is that RFC 5424 receivers can at least process 4KiB messages.</p><p>Most receivers accept messages larger than 1KiB over any type of syslog protocol. As such, the <b>--size</b> option affects <b>logger</b> in all cases (not only when <b>--rfc5424</b> was used).</p>
<p>Note: the message-size limit limits the overall message size, including the syslog header. Header sizes vary depending on the selected options and the hostname length. As a rule of thumb, headers are usually not longer than 50 to 80 characters. When selecting a maximum message size, it is important to ensure that the receiver supports the max size as well, otherwise messages may become truncated. Again, as a rule of thumb two to four KiB message size should generally be OK, whereas anything larger should be verified to work.</p> <p><b>--socket-errors</b> <i>mode</i></p>
<p>Print errors about Unix socket connections. The <i>mode</i> can be <b>on</b>, <b>off</b>, or <b>auto</b>. When the mode is <b>auto</b> (the default), then <b>logger</b> will detect if the init process is <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), and if so, the assumption is made that <i>/dev/log</i> can be used early at boot. The lack of <i>/dev/log</i> on other init systems will not cause errors, just as when using the <b>openlog</b>(3) system call. The <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1) before version 2.26 used <b>openlog</b>(3), and thus was unable to detect the loss of messages sent to Unix sockets.</p><p>When errors are not enabled, lost messages are not communicated and will result in a successful exit status of <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1).</p> <p><b>-T</b>, <b>--tcp</b></p>
<p>Use stream (TCP) only. By default the connection is tried to the <i>syslog-conn</i> port defined in <i>/etc/services</i>, which is often <i>601</i>.</p><p>See also <b>--server</b> and <b>--socket</b> to specify where to connect.</p> <p><b>-t</b>, <b>--tag</b> <i>tag</i></p>
<p>Mark every line to be logged with the specified <i>tag</i>. The default tag is the name of the user logged in on the terminal (or a user name based on effective user ID).</p>
<p><b>-u</b>, <b>--socket</b> <i>socket</i></p>
<p>Write to the specified <i>socket</i> instead of to the system log socket.</p>
<p><b>--</b></p>
<p>End the argument list. This allows the <i>message</i> to start with a hyphen (-).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p>The <b>logger</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>FACILITIES AND LEVELS</h2>
<p>Valid facility names are:</p>
<p><b>auth</b> <br/> <b>authpriv</b> for security information of a sensitive nature <br/> <b>cron</b></p>
<p><b>daemon</b> <br/> <b>ftp</b> <br/> <b>kern</b> cannot be generated from userspace process, automatically converted to <b>user</b></p>
<p><b>lpr</b> <br/> <b>mail</b> <br/> <b>news</b> <br/> <b>syslog</b> <br/> <b>user</b> <br/> <b>uucp</b> <br/> <b>local0</b> <br/> to <br/> <b>local7</b> <br/> <b>security</b> deprecated synonym for <b>auth</b></p>
<p>Valid level names are:</p>
<p><b>emerg</b> <br/> <b>alert</b> <br/> <b>crit</b> <br/> <b>err</b> <br/> <b>warning</b> <br/> <b>notice</b> <br/> <b>info</b> <br/> <b>debug</b> <br/> <b>panic</b> deprecated synonym for <b>emerg</b> <br/> <b>error</b> deprecated synonym for <b>err</b> <br/> <b>warn</b> deprecated synonym for <b>warning</b></p>
<p>For the priority order and intended purposes of these facilities and levels, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p> <h2>CONFORMING TO</h2>
<p>The <b>logger</b> command is expected to be IEEE Std 1003.2 (&quot;POSIX.2&quot;) compatible.</p> <h2>EXAMPLES</h2> <p>logger System rebooted</p>
<p>logger -p local0.notice -t HOSTIDM -f /dev/idmc</p>
<p>logger -n loghost.example.com System rebooted <br/>
</p> <h2>AUTHORS</h2>
<p>The <b>logger</b> command was originally written by University of California in 1983-1993 and later rewritten by <i>Karel Zak</i> &lt;kzak@redhat.com&gt;, <i>Rainer Gerhards</i> &lt;rgerhards@adiscon.com&gt;, and <i>Sami Kerola</i> &lt;kerolasa@iki.fi&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>systemd.journal-fields</b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>logger</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
