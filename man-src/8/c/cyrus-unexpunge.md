---
title: "cyrus-unexpunge(8)"
name: "cyrus-unexpunge"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-unexpunge/"
description: "unexpunge – Cyrus IMAP documentation"
---

<p>unexpunge – Cyrus IMAP documentation</p>
<p>Recover messages the user has (accidentally) deleted.</p> <h2>SYNOPSIS</h2>
<pre><code>unexpunge [ -C config-file ] -l mailbox [ uid... ]
unexpunge [ -C config-file ] -t time-interval [ -d ] [ -v ] [ -f flagname ] mailbox
unexpunge [ -C config-file ] -a [ -d ] [ -v ] [ -f flagname ] mailbox
unexpunge [ -C config-file ] -u [ -d ] [ -v ] [ -f flagname ] mailbox uid...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unexpunge</b> program is used to list or restore messages which have been deleted from a mailbox, but still reside in the Cyrus IMAP mail spool.</p>
<p>This utility is only useful when the server is configured with <b>expunge_mode</b> set to <b>delayed</b> in its configuration file.</p>
<p><b>unexpunge</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-l, --list</b></dt> 
<dd>List the expunged messages in the specified mailbox which are available for restoration. Optionally, only list the messages in the mailbox matching the UIDs in the space-separated list at the end of the command invocation.</dd>
</dl><dl> 
<dt><b>-t time-interval, --within-time-interval=time-interval</b></dt> 
<dd>Unexpunge messages which were expunged within the last <b>time-interval</b> seconds. Use one of the trailing modifiers -- <b>m</b> (minutes), <b>h</b> (hours), <b>d</b> (days) or <b>w</b> (weeks) -- to specify a different time unit.</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Restore <b>all</b> of the expunged messages in the specified mailbox.</dd>
</dl><dl> 
<dt><b>-u, --uids</b></dt> 
<dd>Restore only messages matching the UIDs, in a space-separated list at the end of the command invocation, in the specified mailbox.</dd>
</dl><dl> 
<dt><b>-d, --unset-deleted</b></dt> 
<dd>Unset the <i>\Deleted</i> flag on any restored messages.</dd>
</dl><dl> 
<dt><b>-f flagname, --set-flag=flagname</b></dt> 
<dd>Set the user flag <i>\flagname</i> on the messages restored, making it easier for the user(s) to find the restored messages and operate on them (in a batch).</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output/logging.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>unexpunge -l</b> <i>user/john@example.org</i>
</pre>
<p>List the messages that are expunged and could be restored for mailbox <i>user/john@example.org</i>.</p>
<pre><b>unexpunge -u</b> <i>user/john@example.org 278787 278788</i>
</pre>
<p>Unexpunge two of these messages.</p>
<pre><b>mbexamine</b> <i>user/john@example.org</i>
</pre>
<p>Examine the mailbox for the two restored messages.</p>
<pre><b>unexpunge -u -d</b> <i>user.johnsmith 46908</i>
</pre>
<p>Unexpunge a select message based on its UID, clearing the <i>\Deleted</i> flag.</p>
<pre><b>unexpunge -a</b> <i>user.johnsmit.Trash</i>
</pre>
<p>Unexpunge all messages in a user's Trash, but leave them flagged <i>\Deleted</i>.</p>
<pre><b>unexpunge -a -f</b> <i>Flagged user.johnsmith.Trash</i>
</pre>
<p>The same, but setting user flag <i>\Flagged</i> to facilitate later bulk operations.</p>
<pre><b>unexpunge -t</b> <i>24h</i> <b>-d -f</b> <i>Flagged user.johnsmith</i>
</pre>
<p>Unexpunge messages matching only a given time period.</p>
<pre><b>unexpunge -t</b> <i>24h</i> <b>-d -f</b> <i>Flagged user/johnsmith</i>
</pre>
<p>The same command, supporting the <b>unixhierarchysep: yes</b> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
