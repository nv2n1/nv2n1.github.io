---
title: "cyrus-mbtool(8)"
name: "cyrus-mbtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-mbtool/"
description: "mbtool – Cyrus IMAP documentation"
---

<p>mbtool – Cyrus IMAP documentation</p>
<p>intro</p> <h2>SYNOPSIS</h2>
<pre><code>mbtool [ -C config-file ] -r mailbox...
mbtool [ -C config-file ] -t mailbox...</code></pre><h2>DESCRIPTION</h2>
<p><b>mbtool</b> is a tool for performing various actions on the indexes of a list of mailboxes. The only actions currently supported are <b>-t</b>, which will normalize the <b>internaldate</b> time stamp of each record in the index to GMT, and <b>-r</b> which will create a new unique ID for each mailbox.</p>
<p>Only one action may be given and at least mailbox must be listed.</p>
<p>It is intended that <b>mbtool</b> will be extended over time to perform more such actions.</p>
<p><b>mbtool</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-t, --normalize-internaldate</b></dt> 
<dd>Normalize <b>internaldate</b> on all index records of all listed <i>mailbox</i>es to match the <i>Date:</i> header if they're off by more than a day, which can be used to fix up a mailbox which has been restored from backup and lost its internaldate information.</dd>
</dl><dl> 
<dt><b>-r, --new-uniqueid</b></dt> 
<dd>Create a new unique ID for all listed <i>mailbox</i>es. Only works for legacy mailboxes.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>mbtool -r</b> user.jsmith
</pre>
<p>Create new UUID for mailbox <i>user.jsmith</i>.</p>
<pre><b>mbtool -t</b> user.jsmith
</pre>
<p>Normalize <b>internaldate</b> on all index records in <i>user.jsmith</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
