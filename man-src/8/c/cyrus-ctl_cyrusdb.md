---
title: "cyrus-ctl_cyrusdb(8)"
name: "cyrus-ctl_cyrusdb"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ctl_cyrusdb/"
description: "ctl_cyrusdb – Cyrus IMAP documentation"
---

<p>ctl_cyrusdb – Cyrus IMAP documentation</p>
<p>Perform administrative operations directly on Cyrus IMAP databases.</p> <h2>SYNOPSIS</h2>
<pre><code>ctl_cyrusdb [ -C config-file ] -c
ctl_cyrusdb [ -C config-file ] -r [ -x ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ctl_cyrusdb</b> is used to perform various administrative operations on the Cyrus IMAP databases.</p>
<p><b>ctl_cyrusdb</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. The <i>configdirectory</i> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> is used to determine the default location of the Cyrus databases.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-r, --recover</b></dt> 
<dd>Recover the database after an application or system failure. Also performs database cleanups like removing mailbox reservations (and the associated mailbox files). <p>All mailbox files are also checked to make sure the file format matches the configured database type in imapd.conf. If not, the file is automatically converted using the same logic as cvt_cyrusdb.</p> <p>If the <b>reverseacls</b> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> is enabled, and the RACL entries in the database are an old version or do not exist, they will be generated. Conversely, if RACL entries do exist in the database, but the <b>reverseacls</b> option is disabled, then the entries will be cleaned up.</p> </dd>
</dl><dl> 
<dt><b>-x, --no-cleanup</b></dt> 
<dd>Used with <b>-r</b> to only recover the database, and prevent any cleanup.</dd>
</dl><dl> 
<dt><b>-c, --checkpoint</b></dt> 
<dd>Checkpoint and archive (a copy of) the database. <p>Changes to the database which are part of the committed transactions are written to disk.</p> <p>The archive is created via a <i>hot</i> backup, and inactive log files are removed.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>ctl_cyrusdb -r</b>
</pre>
<p>Recover databases, performing cleanup. This is commonly used in the <b>START</b> section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>.</p>
<pre><b>ctl_cyrusdb -x -r</b>
</pre>
<p>Recover database only.</p>
<pre><b>ctl_cyrusdb -c</b>
</pre>
<p>Checkpoint databases. Commonly used in the <b>EVENTS</b> section of <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf /etc/cyrus.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>, <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
