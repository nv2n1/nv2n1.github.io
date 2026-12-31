---

title: "inetutils-logger(1)"
name: "inetutils-logger"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-logger/"
description: "logger – make entries in the system log"
---

<p><code>logger</code> – make entries in the system log</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>logger</code></td> <td>[<var>options ...</var>] [<var>message ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>logger</code> provides a shell command interface to the <a href="/docs/linux/man/3-syslog/">syslog</a>(3) system log module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-4,</code> <code>--ipv4</code></dt> 
<dd>Use IPv4 to connect to hosts.</dd> 
<dt><code>-6,</code> <code>--ipv6</code></dt> 
<dd>Use IPv6 to connect to hosts.</dd> 
<dt><code>-S</code>, <code>--source</code> <var>ip</var></dt> 
<dd>Set source IP address.</dd> 
<dt><code>-h</code>, <code>--host</code> <var>host</var></dt> 
<dd>Log to <var>host</var> instead of to the default /dev/log.</dd> 
<dt><code>-u</code>, <code>--unix</code> <var>sock</var></dt> 
<dd>Log to UNIX socket <var>sock</var> instead of /dev/log.</dd> 
<dt><code>-i</code>, <code>--id</code> [<var>pid</var>]</dt> 
<dd>Log the process id of the logger process with each line.</dd> 
<dt><code>-s</code>, <code>--stderr</code></dt> 
<dd>Log the message to standard error, as well as the system log.</dd> 
<dt><code>-f</code>, <code>--file</code> <var>file</var></dt> 
<dd>Log the specified file.</dd> 
<dt><code>-p</code>, <code>--priority</code> <var>pri</var></dt> 
<dd>Enter the message with the specified priority. The priority may be specified numerically or as a &quot;facility.level&quot; pair. For example, &quot;-p local3.info&quot; logs the message(s) as <var>info</var>rmational level in the <var>local3</var> facility. The default is &quot;user.notice.&quot;</dd> 
<dt><code>-t</code>, <code>--tag</code> <var>tag</var></dt> 
<dd>Mark every line in the log with the specified <var>tag</var>.</dd> 
<dt><code>--usage</code></dt> 
<dd>Display a short usage message.</dd> 
<dt><code>-?,</code> <code>--help</code></dt> 
<dd>Display a help list.</dd> 
<dt><code>-V,</code> <code>--version</code></dt> 
<dd>Display program version.</dd> 
<dt><var>message</var></dt> 
<dd>Write the message to log; if not specified, and the <code>-f</code> flag is not provided, standard input is logged.</dd>
</dl>
<p>The <code>logger</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>logger System rebooted

logger -p local0.notice -t HOSTIDM -f /dev/idmc</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-syslog/">syslog</a>(3), syslogd(8).</p> <h2>STANDARDS</h2>
<p>The <code>logger</code> command is expected to be IEEE Std 1003.2 (“POSIX.2”) compatible.</p>
