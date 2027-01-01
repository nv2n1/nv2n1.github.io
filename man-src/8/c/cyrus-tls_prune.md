---
title: "cyrus-tls_prune(8)"
name: "cyrus-tls_prune"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-tls_prune/"
description: "tls_prune – Cyrus IMAP documentation"
---

<p>tls_prune – Cyrus IMAP documentation</p>
<p>Prune expired sessions from the TLS sessions database</p> <h2>SYNOPSIS</h2>
<pre><code>tls_prune [OPTIONS]</code></pre><h2>DESCRIPTION</h2> <p><b>CMD</b> [ <b>-C</b> <i>config-file</i> ]</p><h2>DESCRIPTION</h2>
<p><b>CMD</b> is used to prune expired sessions from the TLS sessions database. The lifetime of a TLS session is determined by the <b>tls_session_timeout</b> configuration option.</p>
<p><b>CMD</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
