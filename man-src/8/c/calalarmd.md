---
title: "calalarmd(8)"
name: "calalarmd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-calalarmd/"
description: "calalarmd – Cyrus IMAP documentation"
---

<p>calalarmd – Cyrus IMAP documentation</p>
<p>Daemon for sending calendar alarms</p> <h2>SYNOPSIS</h2>
<pre><code>calalarmd [ -C config-file ]</code></pre><h2>DESCRIPTION</h2>
<p>This man page is a stub.</p>
<p><b>calalarmd</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Debug mode (doesn't fork)</dd>
</dl><dl> 
<dt><b>-t **time**</b></dt> 
<dd>Run a single scan as of <b>time</b></dd>
</dl><dl> 
<dt><b>-U</b></dt> 
<dd>Upgrade</dd>
</dl><h2>EXAMPLES</h2>
<p><b>calalarmd</b> is commonly included in the DAEMON section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i> like so:</p> 
<pre>DAEMON {
    calalarmd                       cmd=&quot;/usr/lib/cyrus/bin/calalarmd&quot;
}
</pre>
<h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
