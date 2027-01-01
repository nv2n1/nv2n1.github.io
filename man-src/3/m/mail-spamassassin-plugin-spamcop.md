---
title: "Mail::SpamAssassin::Plugin::SpamCop(3)"
name: "mail-spamassassin-plugin-spamcop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-spamcop/"
description: "Mail::SpamAssassin::Plugin::SpamCop – perform SpamCop reporting of messages"
---

<p>Mail::SpamAssassin::Plugin::SpamCop – perform SpamCop reporting of messages</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::SpamCop</code></pre><h2>DESCRIPTION</h2>
<p>SpamCop is a service for reporting spam. SpamCop determines the origin of unwanted email and reports it to the relevant Internet service providers. By reporting spam, you have a positive impact on the problem. Reporting unsolicited email also helps feed spam filtering systems, including, but not limited to, the SpamCop blocklist used in SpamAssassin as a DNSBL.</p>
<p>Note that spam reports sent by this plugin to SpamCop each include the entire spam message.</p>
<p>See https://www.spamcop.net/ for more information about SpamCop.</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>spamcop_from_address user@example.com (default: none)</dt> 
<dd>This address is used during manual reports to SpamCop as the From: address. You can use your normal email address. If this is not set, a guess will be used as the From: address in SpamCop reports.</dd> 
<dt>spamcop_to_address user@example.com (default: generic reporting address)</dt> 
<dd>Your customized SpamCop report submission address. You need to obtain this address by registering at &quot;https://www.spamcop.net/&quot;. If this is not set, SpamCop reports will go to a generic reporting address for SpamAssassin users and your reports will probably have less weight in the SpamCop system.</dd> 
<dt>spamcop_max_report_size (default: 50)</dt> 
<dd>Messages larger than this size (in kilobytes) will be truncated in report messages sent to SpamCop. The default setting is the maximum size that SpamCop will accept at the time of release.</dd> 
<dt>spamcop_relayhost server:port (default: direct connection to SpamCop)</dt> 
<dd>Direct connection to SpamCop servers (port 587) is used for report submission by default. If this is undesirable or blocked by local firewall policies, you can specify a local SMTP relayhost to forward reports. Relayhost should be configured to not scan the report, for example by using a separate submission port. SSL or authentication is not supported.</dd>
</dl>
