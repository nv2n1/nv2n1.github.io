---
title: "cyr_virusscan(8)"
name: "cyr_virusscan"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyr_virusscan/"
description: "cyr_virusscan – Cyrus IMAP documentation"
---

<p>cyr_virusscan – Cyrus IMAP documentation</p>
<p>Scan for viruses using configured virus scanner or manage infected messages using search criteria.</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_virusscan [ -C config-file ] [ -s imap-search-string ] [ -r [ -n] ] [-v] [ mboxpattern1 ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_virusscan</b> can be used to invoke an external virus scanner (currently only <i>ClamAV</i> is supported) to scan specified IMAP mailboxes. If no mboxpattern is given, <b>cyr_virusscan</b> works on all mailboxes.</p>
<p>Alternately, with the <b>-s</b> option, the IMAP SEARCH string will be used as a specification of messages which are <i>assumed</i> to be infected, and will be treated as such. The virus scanner is not invoked. Useful for removing messages without a distinct signature, such as Phish.</p>
<p>A table of infected messages will be output.</p>
<p>To remove infected messages, use the <b>-r</b> flag. Infected messages will be expunged from the user's mailbox.</p>
<p>With the notify flag, <b>-n</b>, notifications will be appended to the inbox of the mailbox owner, containing message digest information for the affected mail. This flag only works in combination with <b>-r</b>. The notification message can by customised by template, for details see <i>Notifications</i> below.</p>
<p><b>cyr_virusscan</b> can be configured to run periodically by <a href="/docs/linux/man/8-cron/">cron</a>(8) via <a href="/docs/linux/man/5-crontab/">crontab</a>(5) or your preferred method (i.e. /etc/cron.hourly), or by <i><a href="/docs/linux/man/8-master/">master</a>(8)</i> via the EVENTS{} section in <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>.</p>
<p><b>cyr_virusscan</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p>
<p>Note that Cyrus does not ship with any virus scanners: you need to install one separately to make use of it with Cyrus.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-n, --notify</b></dt> 
<dd>Notify mailbox owner of deleted messages via email. This flag is only operable in combination with <b>-r</b>.</dd>
</dl><dl> 
<dt><b>-r, --remove-infected</b></dt> 
<dd>Remove infected messages.</dd>
</dl><dl> 
<dt><b>-s imap-search-string, --search=imap-search-string</b></dt> 
<dd>Rather than scanning for viruses, messages matching the search criteria will be treated as infected.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Produce more verbose output</dd>
</dl><h2>NOTIFICATIONS</h2>
<p>When the <b>-n</b> flag is provided, notifications are sent to mailbox owners when infected messages are removed. One notification is sent per owner, containing a digest of each message that was deleted from any of their mailboxes.</p>
<p>The default notification subject is &quot;Automatically deleted mail&quot;, which can be overridden by setting <b>virusscan_notification_subject</b> in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> to a UTF-8 value.</p>
<p>Each infected message will be described according to the following template:</p> 
<pre>The following message was deleted from mailbox '%MAILBOX%'
because it was infected with virus '%VIRUS%'
    Message-ID: %MSG_ID%
    Date: %MSG_DATE%
    From: %MSG_FROM%
    Subject: %MSG_SUBJECT%
    IMAP UID: %MSG_UID%
</pre>
<p>To use a custom template, create a UTF-8 file containing your desired text and using the same %-delimited substitutions as above, and set the <b>virusscan_notification_template</b> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> to its path.</p>
<p>The notification message will be properly MIME-encoded at delivery. Do not pre-encode the template file or the subject!</p>
<p>When <b>cyr_virusscan</b> starts up, if notifications have been requested (with the <b>-n</b> flag), a basic sanity check of the template will be performed prior to initialising the antivirus engine. If it appears that the resultant notifications would be undeliverable for some reason, <b>cyr_virusscan</b> will exit immediately with an error, rather than risk deleting messages without notifying.</p> <h2>EXAMPLES</h2> 
<pre><b>cyr_virusscan</b>
</pre>
<p>Scan all mailboxes, printing report on the screen. Do not remove infected messages.</p>
<pre><b>cyr_virusscan</b> -r -n user/bovik
</pre>
<p>Scan mailbox <i>user/bovik</i>, removing infected messages and append notifications to Bovik's inbox.</p>
<pre><b>cyr_virusscan</b> -r -n -s 'SUBJECT &quot;Fedex&quot;' user/bovik
</pre>
<p>Search mailbox user/bovik for messages which have Fedex in the subject line, removing them all, and appending notifications to Bovik's inbox.</p><h2>HISTORY</h2>
<p>Virus scan support was first introduced in Cyrus version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i>, <i>ClamAV</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
