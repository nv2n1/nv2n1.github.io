---
title: "cyrus-ipurge(8)"
name: "cyrus-ipurge"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ipurge/"
description: "ipurge – Cyrus IMAP documentation"
---

<p>ipurge – Cyrus IMAP documentation</p>
<p>Delete mail from IMAP mailbox or partition based on age or size</p> <h2>SYNOPSIS</h2>
<pre><code>ipurge [ -f ] [ -C config-file ] [ -x ] [ -M ] [ -X ] [ -i ] [ -s ] [ -o ] [ -n ] [ -v ]
        [ -d days | -b bytes | -k Kbytes | -m Mbytes ]
        [ mailbox-pattern... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ipurge</i> deletes messages from the mailbox(es) specified by <i>Imailbox-pattern</i> that are older or larger than specified by the <b>-d</b>, <b>-b</b>, <b>-k</b> or <b>-m</b> options. If no <i>mailbox-pattern</i> is given, <i>ipurge</i> works on all mailboxes. If the <b>-x</b> option is given, the message age and size MUST match exactly those specified by <b>-d</b>, <b>-b</b>, <b>-k</b> or <b>-m</b>. The are no default values, and at least one of <b>-d</b>, <b>-b</b>, <b>-k</b> or <b>-m</b> MUST be specified.</p>
<p><i>Ipurge</i> by default only deletes mail below shared folders, which means that mails in mailbox(es) below INBOX.* and user.* stay untouched. Use the option <b>-f</b> to also delete mail in mailbox(es) below these folders. Use the <b>-M</b> option to not recurse into the mailboxes.</p>
<p><i>ipurge</i> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-f, --include-user-mailboxes</b></dt> 
<dd>Force ipurge to examine mailboxes below INBOX.* and user.*.</dd>
</dl><dl> 
<dt><b>-d days, --days=days</b></dt> 
<dd>Age of message in <i>days</i>.</dd>
</dl><dl> 
<dt><b>-b bytes, --bytes=bytes</b></dt> 
<dd>Size of message in <i>bytes</i>.</dd>
</dl><dl> 
<dt><b>-k Kbytes, --kbytes=Kbytes</b></dt> 
<dd>Size of message in <i>Kbytes</i> (2^10 bytes).</dd>
</dl><dl> 
<dt><b>-m Mbytes, --mbytes=Mbytes</b></dt> 
<dd>Size of message in <i>Mbytes</i> (2^20 bytes).</dd>
</dl><dl> 
<dt><b>-x, --exact-match</b></dt> 
<dd>Perform an exact match on age or size (instead of older or larger).</dd>
</dl><dl> 
<dt><b>-X, --delivery-time</b></dt> 
<dd>Use delivery time instead of Date: header for date matches.</dd>
</dl><dl> 
<dt><b>-i, --invert-match</b></dt> 
<dd>Invert match logic: -x means not equal, date is for newer, size is for smaller.</dd>
</dl><dl> 
<dt><b>-s, --skip-flagged</b></dt> 
<dd>Skip over messages that have the \Flagged flag set.</dd>
</dl><dl> 
<dt><b>-o, --only-deleted</b></dt> 
<dd>Only purge messages that have the \Deleted flag set.</dd>
</dl><dl> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Only print messages that would be deleted (dry run).</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output/logging.</dd>
</dl><h2>EXAMPLES</h2>
<p>[NB: Examples needed]</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
