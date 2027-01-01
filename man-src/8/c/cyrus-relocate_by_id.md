---
title: "cyrus-relocate_by_id(8)"
name: "cyrus-relocate_by_id"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-relocate_by_id/"
description: "relocate_by_id – Cyrus IMAP documentation"
---

<p>relocate_by_id – Cyrus IMAP documentation</p>
<p>Relocate mailbox trees by their mailbox ids</p> <h2>SYNOPSIS</h2>
<pre><code>relocate_by_id [ -C config-file ] [ -n ] [ -q ] [ -u ] [ mailbox-names... ]</code></pre><h2>DESCRIPTION</h2>
<p>Given a mailbox name or a space separated list of mailbox names, <b>relocate_by_id</b> relocates the mailbox and its submailboxes to directory trees hashed by mailbox id rather than hashed by mailbox name.</p>
<p><b>relocate_by_id</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. It uses &lt;configdirectory&gt;/mailboxes.db to locate the mailboxes on disk.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Do NOT make any changes. Just list which directories will be relocated.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Run quietly. Suppress any error output.</dd>
</dl><dl> 
<dt><b>-u, --userids</b></dt> 
<dd>The specified <i>mailbox-names</i> are users, not mailboxes. User metadata directories will also be relocated.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>relocate_by_id -u</b> <i>jsmith</i>
</pre>
<p>Relocate all mailbox and metadata directories for user <i>jsmith</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/mailboxes.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Ken Murchison (Fastmail)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
