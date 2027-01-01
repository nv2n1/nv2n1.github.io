---
title: "cyrus-arbitron(8)"
name: "cyrus-arbitron"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-arbitron/"
description: "arbitron – Cyrus IMAP documentation"
---

<p>arbitron – Cyrus IMAP documentation</p>
<p>Report readership statistics for mailboxes on the server.</p> <h2>SYNOPSIS</h2>
<pre><code>arbitron [ -C config-file ] [ -o ] [ -u ] [ -l ] [ -p months ]
         [ -d days | -D mmddyyyy[:mmddyyyy] ] mailbox...</code></pre><h2>DESCRIPTION</h2>
<p><b>arbitron</b> collects and reports readership statistics for mailboxes on the server. It also optionally prunes the mailboxes of <b>\Seen</b> state for dormant users.</p>
<p><b>arbitron</b> produces one line of output per mailbox, reporting the mailbox name followed by a space, followed by the number of readers (and if <b>-u</b> is specified, followed by a colon and a comma-separated list of the reader's user IDs), and if <b>-o</b> is not specified, another space and the number of subscribers (and if <b>-u</b> is specified, followed by a colon and a comma-separated list of the subscribers userids).</p>
<p><b>IMPORTANT:</b></p> <p>This format is subject to change in future versions.</p><p>Each &quot;reader&quot; is a distinct authorization identity which has the <i>s</i> right to the mailbox and which has <b>SELECT</b>ed the mailbox within either the past <b>-d</b> <i>days</i> or the specified <b>-D</b> <i>date</i>[<b>:</b><i>range</i>].</p>
<p>Users are not counted as reading their own personal mail‐boxes. Personal mailboxes are not reported unless there is at least one reader other than the mailboxes owner.</p>
<p><b>arbitron</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-D mmddyyyy[:mmddyyyy], --date=mmddyyyy[:mmddyyyy]</b></dt> 
<dd>Count as a reader an authorization identity which has used the mailbox within the given date range. <p>The start date and optionally the end date are specified as 2-digit month of the year, 2-digit day of the month, and 4-digit year.</p> <p>If the end date is not specified, the current system time will be used as the end time.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>Please note that the date notation is American [<i>mmddyyyy</i>] not [<i>ddmmyyyy</i>].</p><dl> 
<dt><b>-d days, --days=days</b></dt> 
<dd>Count as a reader an authorization identity which has used the mailbox within the past <i>days</i> days.</dd>
</dl><dl> 
<dt><b>-l, --detailed</b></dt> 
<dd>Enable long reporting (comma delimited table consisting of mbox, userid, r/s, start time, end time).</dd>
</dl><dl> 
<dt><b>-o, --no-subscribers</b></dt> 
<dd>Report &quot;the old way&quot; -- not including subscribers.</dd>
</dl><dl> 
<dt><b>-p months, --prune-seen=months</b></dt> 
<dd>Prune <b>\Seen</b> state for users who have not used the mailbox within the past <i>months</i> months. The default is infinity.</dd>
</dl><dl> 
<dt><b>-u, --include-userids</b></dt> 
<dd>Include userids of mailbox readers in the report. If the report will contain mailbox subscribers (see <b>--no-subscribers</b>), also include userids of the subscribers.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>arbitron -l</b>
</pre>
<p>Long-format list.</p>
<pre><b>arbitron -o</b>
</pre>
<p>Old format (no subscribers) short list.</p>
<pre><b>arbitron</b>
</pre>
<p>Normal short list.</p>
<pre><b>arbitron -d</b> <i>14</i>
</pre>
<p>Normal short list format for the past <i>14</i> days.</p>
<pre><b>arbitron -D</b> <i>04012015</i>:<i>04152015</i>
</pre>
<p>Normal short list Within date range of 12 - 15 April, 2015.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
