---
title: "cyrus-ptdump(8)"
name: "cyrus-ptdump"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ptdump/"
description: "ptdump – Cyrus IMAP documentation"
---

<p>ptdump – Cyrus IMAP documentation</p>
<p>Program to dump the current PTS (protection database authorization) cache.</p> <h2>SYNOPSIS</h2>
<pre><code>ptdump [-C filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ptdump</b> program outputs a list of entries from the PTS DB.</p>
<p><b>ptdump</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
