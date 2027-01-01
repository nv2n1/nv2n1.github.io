---
title: "cyrus-ptloader(8)"
name: "cyrus-ptloader"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ptloader/"
description: "ptloader – Cyrus IMAP documentation"
---

<p>ptloader – Cyrus IMAP documentation</p>
<p>The AFS &amp; LDAP pts server loader service</p> <h2>SYNOPSIS</h2>
<pre><code>ptloader [-d]</code></pre><h2>DESCRIPTION</h2>
<p><b>ptloader</b> interacts with the authorization service, either AFS or LDAP, providing group membership information to Cyrus. When <b>auth_mech: pts</b> is set in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <b>ptloader</b> will then consult the backend specified in the <b>pts_module</b> setting (currently either <b>afs</b> or <b>ldap</b>).</p>
<p><b>ptloader</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file and <i>does not</i> accept the <b>-C</b> option.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d</b></dt> 
<dd>Run <b>ptloader</b> in debugging mode.</dd>
</dl><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
