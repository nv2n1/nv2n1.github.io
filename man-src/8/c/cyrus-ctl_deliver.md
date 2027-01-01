---
title: "cyrus-ctl_deliver(8)"
name: "cyrus-ctl_deliver"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ctl_deliver/"
description: "ctl_deliver – Cyrus IMAP documentation"
---

<p>ctl_deliver – Cyrus IMAP documentation</p>
<p>Perform operations on the duplicate delivery database</p> <h2>SYNOPSIS</h2>
<pre><code>ctl_deliver [ -C config-file ] -d [ -f filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ctl_deliver</b> is used to perform various administrative operations on the duplicate delivery database.</p>
<p><b>ctl_deliver</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>. The <i>configdirectory</i> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> is used to determine the default location of the delivery database.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump the contents of the database to standard output in a portable flat-text format.</dd>
</dl><dl> 
<dt><b>-f filename, --filename=filename</b></dt> 
<dd>Use the database specified by <i>filename</i> instead of the default (<i>configdirectory</i>/<b>deliver.db</b>).</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>ctl_deliver -d</b>
</pre>
<p>Dump <i>configdirectory</i>/<b>deliver.db</b> to STDOUT</p>
<pre><b>ctl_deliver -d -f</b> <i>/tmp/deliverdb.txt</i>
</pre>
<p>Dump <i>configdirectory</i>/<b>deliver.db</b> to <i>/tmp/deliverdb.txt</i>.</p><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/deliver.db</p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight), Jeroen van Meeuwen (Kolab Systems)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
