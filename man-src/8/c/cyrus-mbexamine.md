---
title: "cyrus-mbexamine(8)"
name: "cyrus-mbexamine"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-mbexamine/"
description: "mbexamine – Cyrus IMAP documentation"
---

<p>mbexamine – Cyrus IMAP documentation</p>
<p>Examine a cyrus-format mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>mbexamine [ -C config-file ] [ -u uid ] mailbox...
mbexamine [ -C config-file ] [ -s seqnum] mailbox...
mbexamine [ -C config-file ] -q mailbox...
mbexamine [ -C config-file ] -c mailbox...</code></pre><h2>DESCRIPTION</h2>
<p><b>mbexamine</b> will examine the header, index, and cache files of a cyrus format mailbox and dump the information contained therein. It can also limit its output to a specific uid or sequence number, through use of the <b>-s</b> and <b>-u</b> switches.</p>
<p><b>mbexamine</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. It uses &lt;configdirectory&gt;/mailboxes.db to locate the mailbox on disk.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-u uid, --uid=uid</b></dt> 
<dd>Dump information for the given uid only.</dd>
</dl><dl> 
<dt><b>-s seqnum, --seq=seqnum</b></dt> 
<dd>Dump information for the given sequence number only.</dd>
</dl><dl> 
<dt><b>-q, --check-quota</b></dt> 
<dd>Compare the quota usage in cyrus.index to the actual message file sizes and report any differences. If there are differences, the mailbox SHOULD be reconstructed.</dd>
</dl><dl> 
<dt><b>-c, --check-message-files</b></dt> 
<dd>Compare the records in cyrus.index to the actual message files report any differences. This can help detect issues if messages files were manipulated manually and/or restored incorrectly.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>mbexamine</b> <i>user.jsmith</i>
</pre>
<p>Examine the mailbox hierarchy rooted at <i>user.jsmith</i>.</p>
<pre><b>mbexamine -u</b> <i>00000004 user.jsmith</i>
</pre>
<p>Examine the mailbox hierarchy rooted at <i>user.jsmith</i> looking for messages with UID = <i>00000004</i>.</p>
<pre><b>mbexamine -q</b> <i>user.jsmith</i>
</pre>
<p>Examine the mailbox hierarchy rooted at <i>user.jsmith</i> checking quotas.</p>
<pre><b>mbexamine -c</b> <i>user.jsmith</i>
</pre>
<p>Examine the mailbox hierarchy rooted at <i>user.jsmith</i> comparing index records to the actual message files in the mailbox directory.</p><h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/mailboxes.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
