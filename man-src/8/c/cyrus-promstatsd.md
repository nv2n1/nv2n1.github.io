---
title: "cyrus-promstatsd(8)"
name: "cyrus-promstatsd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-promstatsd/"
description: "promstatsd – Cyrus IMAP documentation"
---

<p>promstatsd – Cyrus IMAP documentation</p>
<p>Cyrus Prometheus statistics collating daemon</p> <h2>SYNOPSIS</h2>
<pre><code>promstatsd [ -C config-file ] [ -v ] [ -f service-frequency ] [ -d ]
promstatsd [ -C config-file ] [ -v ] -c
promstatsd [ -C config-file ] [ -v ] -1</code></pre><h2>DESCRIPTION</h2>
<p><b>promstatsd</b> is the Cyrus Prometheus statistics collating daemon.</p>
<p>When the <b>prometheus_enabled</b> <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> setting is true, various Cyrus service processes will count statistics as they run. <b>promstatsd</b> collates these statistics into a text-based report that Prometheus can ingest.</p>
<p>The report produced by <b>promstatsd</b> is served by <i><a href="/docs/linux/man/8-httpd/">httpd</a>(8)</i> at the &quot;/metrics&quot; URL, if &quot;prometheus&quot; has been set in <b>httpmodules</b> in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</p>
<p><b>promstatsd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p>In the first synopsis, <b>promstatsd</b> will run as a daemon, updating the service and (optionally) usage reports at the frequencies set by the <b>prometheus_service_update_freq</b> and <b>prometheus_usage_update_freq</b> <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> options, which default to 10s and disabled, respectively. The optional <b>-f</b> <i>service-frequency</i> argument can be used to override <b>prometheus_service_update_freq</b>. This invocation should be run from the DAEMON section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> (see <i>Examples</i> below).</p>
<p>In the second synopsis, <b>promstatsd</b> will clean up all statistics files and exit. The statistics Cyrus maintains are only valid while Cyrus is running, so this invocation must be run from the START section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> (see <i>Examples</i> below) to clean up after the previous run, before new service processes are started.</p>
<p>In the third synopsis, <b>promstatsd</b> will immediately update the report(s) once, and then exit. This can be safely used while another <b>promstatsd</b> process runs in daemon form. It is useful if you need to update the report <i>now</i> for some reason, rather than waiting for the daemon's next update.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Run the external debugger specified in the <b>debug_command</b> <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> option.</dd>
</dl><dl> 
<dt><b>-1</b></dt> 
<dd>Update the report(s) once and exit.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Clean up the stats directory and exit.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Debug mode -- <b>promstatsd</b> will not background itself, for aid in debugging.</dd>
</dl><dl> 
<dt><b>-f service-frequency</b></dt> 
<dd>Update the service report every <i>service-frequency</i> seconds. If not specified, the <b>prometheus_service_update_freq</b> from <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> will be used, which defaults to 10 seconds.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity. Can be specified multiple times.</dd>
</dl><h2>EXAMPLES</h2>
<p>To regularly produce a report that Prometheus can consume, <b>promstatsd</b> must be run from the DAEMON section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> as per the first synopsis, like so:</p> 
<pre>DAEMON {
    <b>promstatsd    cmd=&quot;promstatsd&quot;</b>
}
</pre>
<p>To ensure a clean statistical state at startup, <b>promstatsd</b> must be run from the START section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> as per the second synopsis, like so:</p> 
<pre>START {
    <b>statscleanup  cmd=&quot;promstatsd -c&quot;</b>
}
</pre>
  <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-httpd/">httpd</a>(8)</i>,</p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
