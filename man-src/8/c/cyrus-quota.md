---
title: "cyrus-quota(8)"
name: "cyrus-quota"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-quota/"
description: "quota – Cyrus IMAP documentation"
---

<p>quota – Cyrus IMAP documentation</p>
<p>Report and optionally fix storage and message quota usage.</p> <h2>SYNOPSIS</h2>
<pre><code>quota [ -C config-file ] [ -d domain ] [ -f ] [ -u ] [ mailbox-spec... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>quota</b> generates a report listing quota roots, giving their limits and usage.</p>
<p>If the <b>-f</b> option is specified, <b>quota</b> first fixes any inconsistencies in the quota subsystem, such as mailboxes with the wrong quota root or quota roots with the wrong quota usage reported.</p>
<p>If an optional <i>domain</i> is specified with the <b>-d</b> option, the quota listing (and any inconsistency fixing) is performed only in that domain rather than all mailboxes.</p>
<p>If one or more <i>mailbox-spec</i> arguments are specified, these are interpreted as mailbox prefixes, and the quota listing (and inconsistency fixing) is limited to quota roots with names that start with one of the given prefixes. If the <b>-u</b> is provided, <i>mailbox-spec</i> arguments are instead interpreted as userids, and the quota listing (and inconsistency fixing) is limited to quota roots for only the specified users.</p>
<p><b>WARNING:</b></p> <p>Running <b>quota</b> with both the <b>-f</b> option and <i>mailbox-spec</i> arguments is not recommended.</p><p><b>quota</b> reads its configuration options out of the <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i> file unless specified otherwise by <b>-C</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-C config-file</b></dt> 
<dd>Use the specified configuration file <i>config-file</i> rather than the default <i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-d domain, --domain domain</b></dt> 
<dd>List and/or fix quota only in <i>domain</i>.</dd>
</dl><dl> 
<dt><b>-f, --fix</b></dt> 
<dd>Detect and fix any inconsistencies in the quota subsystem before generating a report.</dd>
</dl><dl> 
<dt><b>-n, --report-only</b></dt> 
<dd>Check for any inconsistencies in the quota subsystem but don't actually fix them. Use with <b>-f</b> and <b>-q</b> to only see what's incorrect.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Operate quietly. If <b>-f</b> is specified, then don't print the quota values, only print messages when things are changed.</dd>
</dl><dl> 
<dt><b>-J, --json</b></dt> 
<dd>Output the quota values as JSON for automated tooling support</dd>
</dl><dl> 
<dt><b>-u, --userids</b></dt> 
<dd>Interpret <i>mailbox-spec</i> arguments as userids. The default is to interpret them as mailbox prefixes</dd>
</dl><dl> 
<dt><b>mailbox-spec</b></dt> 
<dd>Only report and/or fix quota in mailboxes matching the specified <i>mailbox-spec</i> arguments. See also <b>-u</b>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre><b>quota</b>
</pre>
<p>List quotas for all users and mailboxes.</p><h2>FILES</h2>
<p>/etc/imapd.conf</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5)</i></p> <h2>AUTHOR</h2>
<p>The Cyrus Team, Jeroen van Meeuwen (Kolab Systems), Nic Bernstein (Onlight)</p> <h2>COPYRIGHT</h2>
<p>1993–2026, The Cyrus Team</p>
