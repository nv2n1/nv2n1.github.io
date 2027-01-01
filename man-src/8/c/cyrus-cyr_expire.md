---
title: "cyrus-cyr_expire(8)"
name: "cyrus-cyr_expire"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_expire/"
description: "cyr_expire – Cyrus IMAP documentation"
---

<p>cyr_expire – Cyrus IMAP documentation</p>
<p>Expire messages and duplicate delivery database entries</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_expire [ -C config-file ] [ -A archive-duration ]
[ -D delete-duration ] [ -E expire-duration ] [ -X expunge-duration ]
[ -p mailbox-pre‐fix ] [ -u username ] [ -t ] [ -v ]
[ -a ] [ -c ] [ -x ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_expire</b> is used to run a number of regular maintenance tasks on Cyrus databases, specifically:</p> <ul> <li>expire messages from mailboxes, and</li> <li>expire entries from the duplicate delivery database, and</li> <li>cleanse mailboxes of partially expunged messages (when using the &quot;delayed&quot; expunge mode), and</li> <li>remove deleted mailboxes (when using the &quot;delayed&quot; delete mode), and</li> <li>expire entries from conversations databases, and</li> <li>archive messages from mailbox.</li>
</ul><p>There are various annotations that <b>cyr_expire</b> respects:</p> <ul> <li><b>/vendor/cmu/cyrus-imapd/expire</b> which controls the expirations of messages</li> <li><b>/vendor/cmu/cyrus-imapd/archive</b> which controls the archival of messages</li> <li><b>/vendor/cmu/cyrus-imapd/delete</b> which controls the deletion of messages</li> <li><b>/vendor/cmu/cyrus-imapd/noexpire_until</b> which disables the expire and delete operations per user</li>
</ul><p>The first three mailbox annotations specify the age of messages in the given mailbox that should be expired/archived/deleted. The age is specified as a duration, the default unit are days. The duration format is defined in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</p>
<p>The last mailbox annotation specifies the UNIX epoch time in seconds until which expiring messages or removing deleted mailboxes is blocked. The zero epoch time represents infinity. This annotation has precedence over any of the other annotations or command line flags. It must only be set on the user inbox and applies to all mailboxes of that user.</p>
<p>The value of the <b>/vendor/cmu/cyrus-imapd/expire</b> annotation is inherited by all children of the mailbox on which it is set, so an entire mailbox tree can be configured by setting a single annotation on the root of that tree. If a mailbox does not have a <b>/vendor/cmu/cyrus-imapd/expire</b> annotation set on it (or does not inherit one), then no messages are expired from the mailbox.</p>
<p>The annotation can be examined using the <b>info</b> command of <i>cyradm(8)</i>, and modified using the <b>mboxconfig</b> and <b>setinfo</b> commands of <i>cyradm(8)</i>.</p>
<p>Expiration of duplicate delivery database entries for a given mailbox is also controlled by the <b>/vendor/cmu/cyrus-imapd/expire</b> annotation which applies to that mailbox. A value of 0 on the annotation means that no expiration is to be performed on that mailbox. Unlike message expiration, if no annotation applies to the mailbox then duplicate database entries are expired using the value given to the <b>-E</b> option.</p>
<p>Expiration of conversations database entries occurs if the <b>conversations</b> option is present in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. Expiration can be disabled using the <b>-c</b> option. The period used to expire entries is controlled by the <b>conversations_expire_days</b> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</p>
<p><b>cyr_expire</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p><b>cyr_expire</b> requires at least one of <b>-A -D -E -X</b> or <b>-t</b> to be supplied.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-A archive-duration, --archive-duration=archive-duration</b></dt> 
<dd>Archive non-flagged messages older than <i>archive-duration</i> to the archive partition, allowing mailbox messages to be split between fast storage and slow large storage. Only does anything if <b>archivepartition-*</b> has been set in your config. This value is only used for entries which do not have a corresponding <b>/vendonr/cmu/cyrus-imapd/archive</b> mailbox annotation. The duration format is defined in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. The default unit are days. <p>This feature was introduced in version 3.0.</p> </dd>
</dl><dl> 
<dt><b>-D delete-duration, --delete-duration=delete-duration</b></dt> 
<dd>Remove previously deleted mailboxes older than <i>delete-duration</i> (when using the &quot;delayed&quot; delete mode). This value is only used for entries which do not have a corresponding <b>/verdor/cmu/cyrus-imapd/delete</b> mailbox annotation. The duration format is defined in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. The default unit are days.</dd>
</dl><dl> 
<dt><b>-E expire-duration, --expire-duration=expire-duration</b></dt> 
<dd>Prune the duplicate database of entries older than <i>expire-duration</i>. This value is only used for entries which do not have a corresponding <b>/vendor/cmu/cyrus-imapd/expire</b> mailbox annotation. The duration format is defined in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. The default unit are days.</dd>
</dl><dl> 
<dt><b>-X expunge-duration, --expunge-duration=expunge-duration</b></dt> 
<dd>Expunge previously deleted messages older than <i>expunge-duration</i> (when using the &quot;delayed&quot; expunge mode). The duration format is defined in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. The default unit are days.</dd>
</dl><dl> 
<dt><b>-c, --no-conversations</b></dt> 
<dd>Do not expire conversation database entries, even if the conversations feature is enabled. <p>This feature was introduced in version 3.0.</p> </dd>
</dl><dl> 
<dt><b>-x, --no-expunge</b></dt> 
<dd>Do not expunge messages even if using delayed expunge mode. This reduces IO traffic considerably, allowing <b>cyr_expire</b> to be run frequently to clean up the duplicate database without overloading the machine.</dd>
</dl><dl> 
<dt><b>-p mailbox-prefix, --prefix=mailbox-prefix</b></dt> 
<dd>Only find mailboxes starting with this prefix, e.g. &quot;user.justgotspammedlots&quot;.</dd>
</dl><dl> 
<dt><b>-u userid, --userid=userid</b></dt> 
<dd>Only find mailboxes belonging to this user, e.g. &quot;<i>justgotspammedlots@example.com</i>&quot;.</dd>
</dl><dl> 
<dt><b>-t, --prune-userflags</b></dt> 
<dd>Remove any user flags which are not used by remaining (not expunged) messages.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output.</dd>
</dl><dl> 
<dt><b>-a, --ignore-annotations</b></dt> 
<dd>Skip the annotation lookup, so all <b>/vendor/cmu/cyrus-imapd/expire</b> annotations are ignored entirely. It behaves as if they were not set, so only <i>expire-days</i> is considered for all mailboxes.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_expire -E</b> <i>3</i> <b>-D</b> <i>60</i> <b>-X</b> <i>60</i>
</pre>
<p>Purge duplicates database of all entries older than <i>3</i> days, remove deleted mailboxes older than <i>60</i> days and deleted messages older than <i>60</i> days.</p>
<pre><b>cyr_expire -x -c -A</b> <i>7d</i>
</pre>
<p>Perform migration of message older than <i>7</i> days to Archive partition whilst not altering conversation database nor expunging messages.</p><h2>HISTORY</h2>
<p>Archive partition and conversation support was first introduced in Cyrus version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i>, <i>cyradm(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
