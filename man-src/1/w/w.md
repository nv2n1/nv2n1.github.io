---

title: "w(1)"
name: "w"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w/"
description: "w – Show who is logged on and what they are doing."
---

<p>w – Show who is logged on and what they are doing.</p> <h2>SYNOPSIS</h2>
<pre><code>w [option ...] [user]</code></pre><h2>DESCRIPTION</h2>
<p><b>w</b> displays information about the users currently on the machine, and their processes. The header shows, in this order, the current time, how long the system has been running, how many users are currently logged on, and the system load averages for the past 1, 5, and 15 minutes.</p>
<p>The following entries are displayed for each user: login name, the tty name, the remote host, login time, idle time, JCPU, PCPU, and the command line of their current process.</p>
<p>The JCPU time is the time used by all processes attached to the tty. It does not include past background jobs, but does include currently running background jobs.</p>
<p>The PCPU time is the time used by the current process, named in the &quot;what&quot; field.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--container</b></dt> 
<dd>show the container uptime instead of system uptime in the header.</dd> 
<dt><b>-h</b>, <b>--no-header</b></dt> 
<dd>Don't print the header.</dd> 
<dt><b>-u</b>, <b>--no-current</b></dt> 
<dd>Ignores the username while figuring out the current process and cpu times. To demonstrate this, do a <b>su</b> and do a <b>w</b> and a <b>w -u</b>.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Use the short format. Don't print the login time, JCPU or PCPU times.</dd> 
<dt><b>-t</b>, <b>--terminal</b></dt> 
<dd>Usually <b>w</b> will use either the systemd sessions table or the utmp file to locate users. In <i>terminal mode</i> <b>w</b> will scan the terminal devices and locate user sessions this way. This is not a true count of users, for example a user with two xterms will show up twice, so the user count in the header will be different. Currently terminal devices scanned are <i>/dev/tty*</i> and <i>/dev/pts/*</i>.</dd> 
<dt><b>-f</b>, <b>--from</b></dt> 
<dd>Toggle printing the <b>from</b> (remote hostname) field. The default as released is for the <b>from</b> field to not be printed, although your system administrator or distribution maintainer may have compiled a version in which the <b>from</b> field is shown by default.</dd> 
<dt><b>--help</b></dt> 
<dd>Display help text and exit.</dd> 
<dt><b>-i</b>, <b>--ip-addr</b></dt> 
<dd>Display IP address instead of hostname for <b>from</b> field. This option only works on non-systemd platforms as libsystemd only provides the remote host.</dd> 
<dt><b>-p</b>, <b>--pids</b></dt> 
<dd>Display pid of the login process/the &quot;what&quot; process in the &quot;what&quot; field. The login process is also called the session leader.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-o</b>, <b>--old-style</b></dt> 
<dd>Old style output. Prints blank space for idle times less than one minute.</dd> 
<dt><b>user </b></dt> 
<dd>Show information about the specified user only.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PROCPS_CONTAINER</b></dt> 
<dd>If $<b>PROCPS_CONTAINER</b> is set, then <b>w</b> behaves as if the <b>--container</b> option has been given.</dd> 
<dt><b>PROCPS_USERLEN</b></dt> 
<dd>Override the default width of the username column. Defaults to 8.</dd> 
<dt><b>PROCPS_FROMLEN</b></dt> 
<dd>Override the default width of the from column. Defaults to 16.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/utmp</i></dt> 
<dd>information about who is currently logged on, only for non-systemd hosts.</dd> 
<dt><i>/proc</i></dt> 
<dd>process information</dd> 
<dt><i>/dev/tty*</i> , <i>/dev/pts/*</i></dt> 
<dd>Terminal device files scanned with <b>--terminal</b> mode.</dd>
</dl> <h2>BUGS</h2>
<p>When using <b>--terminal</b> option, <b>w</b> assumes processes with a parent PID of 0 or 1 are <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8) processes and will not display them. This is prone to both false postive and negative errors.</p>
<p>Idle time for users on certain sessions, such as X/Wayland sessions, will be incorrect. The <b>--terminal</b> option will show the correct idle times for terminal sessions on X/Wayland.</p>
<p>On platforms using <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) the <b>--ip-addr</b> option will be ignored and the from column will report the remote host as either a hostname or IP address.</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-loginctl/">loginctl</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), <b><a href="/docs/linux/man/1-who/">who</a></b>(1), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)</p>
