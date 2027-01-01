---
title: "cyrus-ptexpire(8)"
name: "cyrus-ptexpire"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ptexpire/"
description: "ptexpire – Cyrus IMAP documentation"
---

<p>ptexpire – Cyrus IMAP documentation</p>
<p>Program to expire pts cache DB entries on command.</p> <h2>SYNOPSIS</h2>
<pre><code>ptexpire [-C filename] [-E seconds] [ username ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ptexpire</b> program sweeps the <b>ptscache_db</b> database, deleting entries older than the expiry duration, which defaults to 5400 seconds (3 hours). The expiry duration can be changed with the <b>-E</b> option.</p>
<p>Alternatively, if it's passed a list of usernames it deletes just those usernames, immediately.</p>
<p><b>ptexpire</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-E seconds, --expire-duration=seconds</b></dt> 
<dd>Set the expiry duration to <i>seconds</i>.</dd>
</dl><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
