---

title: "rasdaemon(1)"
name: "rasdaemon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasdaemon/"
description: "rasdaemon – RAS daemon to log the RAS events."
---

<p>rasdaemon – RAS daemon to log the RAS events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>rasdaemon [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rasdaemon</b> program is a daemon which monitors the platform Reliablity, Availability and Serviceability (RAS) reports from the Linux kernel trace events. These trace events are logged in /sys/kernel/debug/tracing, reporting them via syslog/journald. If syslog-ng is installed, the events will logged at /var/log/rasdaemon.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Display a brief usage message and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>--disable</b></dt> 
<dd>Disable RAS tracing events and exit.</dd> 
<dt><b>--enable</b></dt> 
<dd>Enable RAS tracing events and exit.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Executes in foreground, printing the events at console. Useful for testing it, and to be used by systemd or Unix System V respan. If not specified, the program runs in daemon mode.</dd> 
<dt><b>--record</b></dt> 
<dd>Record RAS events via Sqlite3. The Sqlite3 database has the benefit of keeping a persistent record of the RAS events. This feature is used with the ras-mc-ctl utility. Note that rasdaemon may be compiled without this feature.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the program version and exit.  </dd>
</dl> <h2>CONFIG FILE</h2>
<p>The <b>rasdaemon</b> program supports a config file to set rasdaemon systemd service environment variables. By default the config file is read from /etc/sysconfig/rasdaemon.</p>
<p>The general format is environmentname=value.</p>
 <h2>LOG LEVEL</h2>
<p>Each log entry has a level prefix that describes the severity of the log to help users determine which logs are more valuable. Currently, three levels are used:.TP</p>
<p><b>ALERT</b> The uncorrected hardware error has been fixed, but cause side effects.</p>
<dl> 
<dt><b>CRIT</b></dt> 
<dd>The uncorrected hardware error has been detected.</dd> 
<dt><b>ERROR</b></dt> 
<dd>The corrected hardware error has been detected.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ras-mc-ctl/">ras-mc-ctl</a></b>(8)</p>
