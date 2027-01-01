---
title: "cyrus-cyr_userseen(8)"
name: "cyrus-cyr_userseen"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_userseen/"
description: "cyr_userseen – Cyrus IMAP documentation"
---

<p>cyr_userseen – Cyrus IMAP documentation</p>
<p>is used to clear seen state information for the mail store.</p>
<p><b>WARNING:</b></p> <p>This command <i>does not</i> take a constraining argument but acts on the <i>entire</i> mail store, removing <i>all</i> user seen state for all mailboxes and all users.</p><h2>SYNOPSIS</h2>
<pre><code>cyr_userseen [ -C config-file ] [ -d ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_userseen</b> will clear all user seen state for the mail store.</p>
<p>Running without any options will show what <i>would</i> be done, but will not actually alter existing state.</p>
<p><b>cyr_userseen</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d, --delete</b></dt> 
<dd>Actually delete all user seen state information.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_userseen</b>
</pre>
<p>Display what would be changed were the <b>-d</b> flag used.</p>
<pre><b>cyr_userseen -d</b>
</pre>
<p>Delete all user seen state for all mailboxes in mail store.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
