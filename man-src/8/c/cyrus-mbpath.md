---
title: "cyrus-mbpath(8)"
name: "cyrus-mbpath"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-mbpath/"
description: "mbpath – Cyrus IMAP documentation"
---

<p>mbpath – Cyrus IMAP documentation</p>
<p>Translate mailbox names to filesystem paths</p> <h2>SYNOPSIS</h2>
<pre><code>mbpath [ -C config-file ] [ -l ] [ -m ] [ -q ] [ -s ] [ -u | -p ] [ -a | -A | -M | -S | -U ] [ mailbox-names... ]</code></pre><h2>DESCRIPTION</h2>
<p>Given a mailbox name or a space separated list of mailbox names, <b>mbpath</b> outputs the filesystem path(s) of the mailbox. By default, the mailboxes' data partition paths are shown (same as <b>-D</b>). See <i>Selectors</i> for selecting which filesystem path(s) to output.</p>
<p><b>mbpath</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. It uses &lt;configdirectory&gt;/mailboxes.db to locate the mailboxes on disk.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-l, --local-only</b></dt> 
<dd>Local mailboxes only (exits with error for remote or nonexistent mailboxes)</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>Output the path to the metadata files (if different from the message files). Legacy, use <b>-M</b>.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress any error output.</dd>
</dl><dl> 
<dt><b>-s, --stop</b></dt> 
<dd>If any error occurs, stop processing the list of mailboxes and exit.</dd>
</dl><dl> 
<dt><b>-u, --userids</b></dt> 
<dd>The specified <i>mailbox-names</i> are userids, not mailboxes.</dd>
</dl><dl> 
<dt><b>-p, --paths</b></dt> 
<dd>The specified <i>mailbox-names</i> are UNIX mailbox paths, not mailboxes.</dd>
</dl><h2>SELECTORS</h2> <dl> 
<dt><b>-A, --archive</b></dt> 
<dd>Show the mailbox archive path</dd>
</dl><dl> 
<dt><b>-D, --data</b></dt> 
<dd>Show the mailbox data path (<i>default</i>)</dd>
</dl><dl> 
<dt><b>-M, --metadata</b></dt> 
<dd>Show the mailbox metadata path (same as <b>-m</b>)</dd>
</dl><dl> 
<dt><b>-S, --sieve</b></dt> 
<dd>Show the user sieve scripts path</dd>
</dl><dl> 
<dt><b>-U, --user-files</b></dt> 
<dd>Show the user files path (seen, sub, etc)</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Show all paths, as if all selectors were specified</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>mbpath</b> <i>user.jsmith</i>
</pre>
<p>Display the data path for mailbox <i>user.jsmith</i>.</p>
<pre><b>mbpath -M</b> <i>user.jsmith</i>
</pre>
<p>Display the metadata path for mailbox <i>user.jsmith</i>.</p>
<pre><b>mbpath -u -S</b> <i>jsmith</i>
</pre>
<p>Display the sieve scripts path for user <i>jsmith</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/mailboxes.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
