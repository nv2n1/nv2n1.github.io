---
title: "cyrus-cyr_deny(8)"
name: "cyrus-cyr_deny"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-cyr_deny/"
description: "cyr_deny – Cyrus IMAP documentation"
---

<p>cyr_deny – Cyrus IMAP documentation</p>
<p>deny users access to Cyrus services</p> <h2>SYNOPSIS</h2>
<pre><code>cyr_deny [ -C config-file ] [ -s services ] [ -m message ] user
cyr_deny [ -C config-file ] -a user
cyr_deny [ -C config-file ] -l</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr_deny</b> is used to deny individual users access to Cyrus services. The first synopsis denies user <i>user</i> access to Cyrus services, the second synopsis allows access again. <b>cyr_deny</b> works by adding an entry to the Cyrus <b>user_deny.db</b> database; the third synopsis lists the entries in the database. The service names to be matched are those as used in <i><a href="/docs/linux/man/5-cyrus-conf/">cyrus.conf</a>(5)</i>.</p>
<p><b>cyr_deny</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-a, --allow</b></dt> 
<dd>Allow access to all services for user <i>user</i> (remove any entry from the deny database).</dd>
</dl><dl> 
<dt><b>-s services, --services=services</b></dt> 
<dd>Deny access only to the given <i>services</i>, which is a comma-separated list of wildcard patterns. The default is &quot;*&quot; which denies access to all services.</dd>
</dl><dl> 
<dt><b>-m message, --message=message</b></dt> 
<dd>Provide a message which is sent to the user to explain why access is being denied. A default message is used if none is specified.</dd>
</dl><dl> 
<dt><b>-l, --list</b></dt> 
<dd>List the entries in the deny database.</dd>
</dl><h2>EXAMPLES</h2>
<p>[NB: Examples needed]</p> <h2>HISTORY</h2>
<p>This command was introduced in version 3.0.</p> <h2>FILES</h2>
<p>/etc/imapd.conf, &lt;configdirectory&gt;/user_deny.db</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
