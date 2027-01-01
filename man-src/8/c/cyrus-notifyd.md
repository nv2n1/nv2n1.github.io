---
title: "cyrus-notifyd(8)"
name: "cyrus-notifyd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-notifyd/"
description: "notifyd – Cyrus IMAP documentation"
---

<p>notifyd – Cyrus IMAP documentation</p>
<p>Cyrus notification server</p> <h2>SYNOPSIS</h2>
<pre><code>notifyd [ -C config-file ]  [ -U uses ] [ -T timeout ] [ -D ]</code></pre><h2>DESCRIPTION</h2>
<p><b>notifyd</b> is a daemon started from <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> that handles notification requests on behalf of <i><a href="/docs/linux/man/8-lmtpd/">lmtpd</a>(8)</i>. <b>Notifyd</b> accepts the request and performs the notification using the method specified in the request.</p>
<p>Note that for <b>notifyd</b> to run properly you must set <b>proto=udp</b> in its <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> services entry. <b>prefork=1</b> is also recommended.</p>
<p><b>notifyd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>notifysocket</b> option is used to specify the Unix domain socket to listen on for notifications.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-U uses</b></dt> 
<dd>The maximum number of times that the process should be used for new connections before shutting down. The default is 250.</dd>
</dl><dl> 
<dt><b>-T timeout</b></dt> 
<dd>The number of seconds that the process will wait for a new connection before shutting down. Note that a value of 0 (zero) will disable the timeout. The default is 60.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Run external debugger specified in debug_command.</dd>
</dl><h2>NOTIFICATION METHODS</h2>
<p><b>null</b></p> <p>Ignore the notification request.</p><p><b>log</b></p> <p>Log the notification to syslog (for testing).</p><p><b>mailto</b></p> <p>Email the notification. This method can ONLY be used in a Sieve 'notify' action as it requires a <i>mailto:</i> URL to be specified as an <i>:option</i>.</p><p><b>zephyr</b></p> <p>Send the notification as a zephyrgram. If used in a Sieve 'notify' action, additional recipients can be specified as <i>:options</i>.</p><p><b>external</b></p> <p>Send the notification via an external program. The path to the program is specified using the <i>notify_external</i> option in the configuration file.</p><h2>FILES</h2>
<p>/etc/imapd.conf, /etc/cyrus.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
