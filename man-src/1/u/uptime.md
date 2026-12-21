---

title: "uptime(1)"
name: "uptime"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uptime/"
description: "uptime – Tell how long the system has been running."
---

<p>uptime – Tell how long the system has been running.</p> <h2>SYNOPSIS</h2>
<pre><code>uptime [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>uptime</b> gives a one line display of the following information. The current time, how long the system has been running, how many users are currently logged on, and the system load averages for the past 1, 5, and 15 minutes.</p>
<p>This is the same information contained in the header line displayed by <b><a href="/docs/linux/man/1-w/">w</a></b>(1).</p>
<p>System load averages is the average number of processes that are either in a runnable or uninterruptable state. A process in a runnable state is either using the CPU or waiting to use the CPU. A process in uninterruptable state is waiting for some I/O access, eg waiting for disk. The averages are taken over the three time intervals. Load averages are not normalized for the number of CPUs in a system, so a load average of 1 means a single CPU system is loaded all the time while on a 4 CPU system it means it was idle 75% of the time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--container</b></dt> 
<dd>show the container uptime instead of system uptime.</dd> 
<dt><b>-p</b>, <b>--pretty</b></dt> 
<dd>show uptime in pretty format</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help text</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Display values in a raw format. Current time and uptime are displayed in seconds.</dd> 
<dt><b>-s</b>, <b>--since</b></dt> 
<dd>system up since, in yyyy-mm-dd HH:MM:SS format</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PROCPS_CONTAINER</b></dt> 
<dd>If $<b>PROCPS_CONTAINER</b> is set, then <b>uptime</b> behaves as if the <b>--container</b> option has been given.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/utmp</i></dt> 
<dd>information about who is currently logged on</dd> 
<dt><i>/proc</i></dt> 
<dd>process information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5), <b><a href="/docs/linux/man/1-w/">w</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
