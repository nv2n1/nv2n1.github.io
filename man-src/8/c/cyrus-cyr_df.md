---
title: "cyrus-cyr_df(8)"
name: "cyrus-cyr_df"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_df/"
description: "cyr_df – Cyrus IMAP documentation"
---

<p>cyr_df – Cyrus IMAP documentation</p>
<p>Report Cyrus spool partition disk space usage</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_df [ -C config-file ] [ -m ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_df</b> examines the Cyrus spool partitions and reports on their disk space usage.</p>
<p><b>cyr_df</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-m, --metadata</b></dt> 
<dd>Report on metadata partitions rather than message file partitions.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_df</b>
</pre>
<p>Display partition usage.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
