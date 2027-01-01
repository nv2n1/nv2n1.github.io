---
title: "cyrus-ctl_zoneinfo(8)"
name: "cyrus-ctl_zoneinfo"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-ctl_zoneinfo/"
description: "ctl_zoneinfo – Cyrus IMAP documentation"
---

<p>ctl_zoneinfo – Cyrus IMAP documentation</p>
<p>perform operations on the zoneinfo database</p> <h2>SYNOPSIS</h2>
<pre><code>ctl_zoneinfo [ -C config-file ] [ -v ] -r version-string
ctl_zoneinfo [ -C config-file ] [ -v ] -w file</code></pre><h2>DESCRIPTION</h2>
<p><b>ctl_zoneinfo</b> is used to perform various administrative operations on the zoneinfo database.</p>
<p><b>ctl_zoneinfo</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose output.</dd>
</dl><dl> 
<dt><b>-r version-string, --rebuild=version-string</b></dt> 
<dd>Rebuild the zoneinfo database based on the directory structure of <i>configdirectory</i>/<b>zoneinfo</b>. The database to be rebuilt will be in the default location of <i>configdirectory</i>/<b>zoneinfo.db</b> unless otherwise specified by the <i>zoneinfo_db_path</i> option in <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>. The <i>version-string</i> should describe the source of the timezone data (e.g. &quot;Olson:2020a&quot;) and will be used by the <i>tzdist</i> module of <b><a href="/docs/linux/man/8-httpd/">httpd</a>(8)</b>. The <i>version-string</i> must contain a colon between the description and the version.</dd>
</dl><dl> 
<dt><b>-w file, --windows-zone-xml=file</b></dt> 
<dd>Reads Windows Zone XML file.</dd>
</dl><h2>EXAMPLES</h2>
<p>[NB: Examples needed]</p> <h2>HISTORY</h2>
<p>This command was introduced in version 2.5</p> <h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/zoneinfo.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>, <b><a href="/docs/linux/man/8-httpd/">httpd</a>(8)</b>, <i><a href="/docs/linux/man/8-master/">master</a>(8)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
