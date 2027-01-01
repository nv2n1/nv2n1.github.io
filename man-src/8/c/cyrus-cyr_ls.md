---
title: "cyrus-cyr_ls(8)"
name: "cyrus-cyr_ls"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_ls/"
description: "cyr_ls – Cyrus IMAP documentation"
---

<p>cyr_ls – Cyrus IMAP documentation</p>
<p>List Cyrus mailbox directory contents</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_ls [ -C config-file ] [ -l ] [ -m ] [ -R ] [ -1 ] [ mailbox-name ]</code></pre><h2>DESCRIPTION</h2>
<p>List information about the directory corresponding to the given mailbox name (the current directory by default)</p>
<p><b>cyr_ls</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. It uses &lt;configdirectory&gt;/mailboxes.db to locate the mailboxes on disk.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-l, --long</b></dt> 
<dd>Use a long listing format.</dd>
</dl><dl> 
<dt><b>-m, --metadata</b></dt> 
<dd>Output the path to the metadata files (if different from the message files).</dd>
</dl><dl> 
<dt><b>-R, --recursive</b></dt> 
<dd>List submailboxes recursively.</dd>
</dl><dl> 
<dt><b>-1, --one-per-line</b></dt> 
<dd>List one file per line.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>cyr_ls</b> <i>user/jsmith</i>
</pre>
<p>Display the directory contents for mailbox <i>user/jsmith</i>.</p><h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/mailboxes.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Ken Murchison (Fastmail)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
