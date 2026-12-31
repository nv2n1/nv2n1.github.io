---

title: "gammu-smsd-monitor(1)"
name: "gammu-smsd-monitor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammu-smsd-monitor/"
description: "gammu-smsd-monitor – Monitor state of SMS daemon for Gammu"
---

<p>gammu-smsd-monitor – Monitor state of SMS daemon for Gammu</p> <h2>SYNOPSIS</h2>
<pre><code>gammu-smsd-monitor [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gammu-smsd-monitor</b> command.</p>
<p><b>gammu-smsd-monitor</b> is a program that monitors state of Gammu SMS Daemon. It periodically displays information about phone and number of processed messages.</p>
<p>Program accepts following options (please note that long options might be not accepted on some platforms):</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Shows help.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Shows version information and compiled in features.</dd>
</dl><dl> 
<dt><b>-c, --config=file</b></dt> 
<dd>Configuration file to use, default is /etc/gammu-smsdrc, on Windows there is no default and configuration file path has to be always specified.</dd>
</dl><dl> 
<dt><b>-n, --loops=count</b></dt> 
<dd>Number of loops, by default monitor loops infinitely.</dd>
</dl><dl> 
<dt><b>-d, --delay=seconds</b></dt> 
<dd>Delay between polling SMSD state, default is 20 seconds.</dd>
</dl><dl> 
<dt><b>-C, --csv</b></dt> 
<dd>Print output in comma separated values format:</dd>
</dl> 
<pre>client;phone ID;IMEI;IMSI;sent;received;failed;battery;signal
</pre>
<p>CSV status records are always written to standard output and are not given logging prefixes, including when <b>--use-log</b> is specified.</p><dl> 
<dt><b>-l, --use-log</b></dt> 
<dd>Write human-readable status updates using the logging configuration from the config file.</dd>
</dl><dl> 
<dt><b>-L, --no-use-log</b></dt> 
<dd>Write human-readable status updates to standard output (default). Output is flushed after every polling cycle so it can be consumed by a pipeline.</dd>
</dl><h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
