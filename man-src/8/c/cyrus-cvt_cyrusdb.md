---
title: "cyrus-cvt_cyrusdb(8)"
name: "cyrus-cvt_cyrusdb"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cvt_cyrusdb/"
description: "cvt_cyrusdb – Cyrus IMAP documentation"
---

<p>cvt_cyrusdb – Cyrus IMAP documentation</p>
<p>Convert a database file between cyrus database formats</p> <h2>SYNOPSIS</h2>
<pre><code>cvt_cyrusdb [ -C config-file ] old-file old-fileformat new-file new-file-format</code></pre><h2>DESCRIPTION</h2>
<p><b>cvt_cyrusdb</b> is used to convert a cyrusdb file between different database backends. Note that you should not attempt to use the same file for input and output.</p>
<p>Running without any options will list the available database backends.</p>
<p><b>cvt_cyrusdb</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>NOTE:</b></p> <p>Note that the file locations are NOT read out of the configuration file, and must be supplied on the command line.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cvt_cyrusdb</b>
</pre>
<p>Display list of available backends.</p>
<pre><b>cvt_cyrusdb</b> /var/lib/imap/mailboxes.db skiplist /tmp/mailboxes.db berkeley-nosync
</pre>
<p>Convert <i>/var/lib/imap/mailboxes.db</i> from <b>skiplist</b> format to <i>/tmp/mailboxes.db</i> in <b>berkeley-nosync</b> format.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
