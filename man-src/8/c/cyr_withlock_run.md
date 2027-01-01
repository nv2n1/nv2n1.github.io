---
title: "cyr_withlock_run(8)"
name: "cyr_withlock_run"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyr_withlock_run/"
description: "cyr_withlock_run – Cyrus IMAP documentation"
---

<p>cyr_withlock_run – Cyrus IMAP documentation</p>
<p>is used to run system command with a lock held</p>
<p><b>WARNING:</b></p> <p>This command runs as the Cyrus user, so if you need to call something as root, the cyrus user may need sudo privileges.</p><h2>SYNOPSIS</h2>
<pre><code>cyr_withlock_run [ -C config-file ] [ -u userid ] cmd args...</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_withlock_run</b> will run the command and arguments provided on the command line, either locking the entire server, or a particular user, so no changes can be made to it while this command is running.</p>
<p>WARNING: since this takes an exclusive lock, it will deadlock if the command tries to connect to Cyrus via IMAP/JMAP/etc and run commands that take exclusive locks. You can run cyrus commandline tools so long as the environment is passed through.</p>
<p>It is most useful for running an external filesystem snapshot command, which can be run safely, knowing that files aren't in a partial state.</p>
<p><b>cyr_withlock_run</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-u, --user &lt;userid&gt;</b></dt> 
<dd>Lock just the specified userid rather than the global lock. <p>NOTE: if you run for the global lock, then your server must have the <i>global_lock</i> config option set, or this command will fail with an error as it can't get a guaranteed lock.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_withlock_run</b> sleep 300
</pre>
<p>Pause all writes on the server for 300 seconds (stops any writes from getting locks)</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>ENVIRONMENT</h2>
<p>Sets the <i>CYRUS_HAVELOCK_GLOBAL</i> or <i>CYRUS_HAVELOCK_USER</i> environment variables, to tell any called cyrus command that this lock is already held.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Bron Gondwana</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
