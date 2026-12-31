---

title: "cyrus-master(8)"
name: "cyrus-master"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-master/"
description: "master – Cyrus IMAP documentation"
---

<p>master – Cyrus IMAP documentation</p>
<p>The Cyrus IMAP master process.</p> <h2>SYNOPSIS</h2>
<pre><code>master [ -C config-file ] [ -M alternate cyrus.conf ]
    [ -l listen queue ] [ -p pidfile ] [ -r ready_file ]
    [ -j janitor period ] [ -d | -D ] [ -L logfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>master</b> is the process that controls all of the Cyrus processes. This process is responsible for creating all imapd, pop3d, lmtpd and timsieved child processes. This process also performs scheduled cleanup/maintenance.</p>
<p>If this process dies, then no new sessions will be started.</p>
<p>It kills itself and all child processes when it receives a SIGTERM.</p>
<p><b>master</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C alternate imapd.conf</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-M alternate cyrus.conf</b></dt> 
<dd>Specifies an alternate cyrus.conf for use by master.</dd>
</dl><dl> 
<dt><b>-l listen queue backlog</b></dt> 
<dd>Increase the listen queue backlog. By default, the listen queue is set to 32. On systems with a high connection rate, it may be desirable to increase this value. refer to <b><a href="/docs/linux/man/2-listen/">listen</a>(2)</b> for details.</dd>
</dl><dl> 
<dt><b>-j janitor full-sweeps per second</b></dt> 
<dd>Sets the number of times per second the janitor should sweep the entire child table. Leave it at the default of 1 unless you have a really high fork rate (and you have not increased the child hash table size when you compiled Cyrus from its default of 10000 entries).</dd>
</dl><dl> 
<dt><b>-p pidfile</b></dt> 
<dd>Use <i>pidfile</i> as the pidfile. If not specified, defaults to <b>master_pid_file</b> from <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, which defaults to <b>{configdirectory}/master.pid</b></dd>
</dl><dl> 
<dt><b>-r ready_file</b></dt> 
<dd>Use <i>ready_file</i> as the ready file. If not specified, uses <b>master_ready_file</b> from <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, which defaults to <b>{configdirectory}/master.ready</b></dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Start in daemon mode (run in background and disconnect from controlling terminal).</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Don't close stdin/stdout/stderr. Primarily useful for debugging. Note that <b>-d</b> and <b>-D</b> cannot be used together; consider using <b>-L</b> instead.</dd>
</dl><dl> 
<dt><b>-L logfile</b></dt> 
<dd>Redirect stdout and stderr to the given <i>logfile</i>.</dd>
</dl><h2>CONFIGURATION</h2>
<p>Upon execution, <b>master</b> reads its configuration information out of the <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> file, or an alternative if <b>-M</b> is used.</p>
<p><b>master</b> rereads its configuration file when it receives a hangup signal, SIGHUP. Services and events may be added, deleted or modified when the configuration file is reread. Any active services removed from the configuration file will be allowed to run until completion. Services added or modified to listen on a privileged port may not be able to bind the port, depending on your system configuration. In this case a full restart is needed.</p>
<p><b>master</b> propagates the hangup signal, SIGHUP, to its child service processes, so that they stop waiting for incoming connections and exit, allowing them to be recycled. This is useful to make services take into account a new version of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file. Children that are servicing a client connection when SIGHUP is received are allowed to run until the client logouts before being recycled. It may take a long time until the client logouts, so a log message is generated for processes that have not been recycled within 30s.</p> <h2>NOTES</h2>
<p>The environment variable <b>CYRUS_VERBOSE</b> can be set to log additional debugging information. Setting the value to 1 results in base level logging. Setting it higher results in more log messages being generated.</p>
<p>The <i>cyr_info(8)</i> utility's <b>proc</b> subcommand can be used to list the active processes that <b>master</b> is managing.</p> <h2>FILES</h2>
<p>/etc/cyrus.conf, /etc/imapd.conf, /var/run/master.pid</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i>imapd(8)</i>, <i>pop3d(8)</i>, <i><a href="/docs/linux/man/8-lmtpd/">lmtpd</a>(8)</i>, <i><a href="/docs/linux/man/8-timsieved/">timsieved</a>(8)</i>, <i><a href="/docs/linux/man/8-idled/">idled</a>(8)</i>, <i>cyr_info(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
