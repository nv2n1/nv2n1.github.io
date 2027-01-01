---
title: "Mail::SpamAssassin::Plugin::VBounce(3)"
name: "mail-spamassassin-plugin-vbounce"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-vbounce/"
description: "Mail::SpamAssassin::Plugin::VBounce – aid in rescuing genuine bounces"
---

<p>Mail::SpamAssassin::Plugin::VBounce – aid in rescuing genuine bounces</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin Mail::SpamAssassin::Plugin::VBounce [/path/to/VBounce.pm]</code></pre><h2>USER PREFERENCES</h2>
<p>The following options can be used in both site-wide (&quot;local.cf&quot;) and user-specific (&quot;user_prefs&quot;) configuration files to customize how SpamAssassin handles incoming email messages.</p>
<dl> 
<dt>welcomelist_bounce_relays hostname [hostname2 ...]</dt> 
<dd>Previously whitelist_bounce_relays which will work interchangeably until 4.1. <p>This is used to 'rescue' legitimate bounce messages that were generated in response to mail you really *did* send. List the MTA relay hostnames that your outbound mail is delivered through. If a bounce message is found, and it contains one of these hostnames in a 'Received' header found the in the message body, it will not be marked as a blowback virus-bounce.</p> <p>The hostnames can be file-glob-style patterns, so &quot;relay*.isp.com&quot; will work. Specifically, &quot;*&quot; and &quot;?&quot; are allowed, but all other metacharacters are not. Regular expressions are not used for security reasons.</p> <p>Multiple addresses per line, separated by spaces, is OK. Multiple &quot;welcomelist_bounce_relays&quot; lines are also OK.</p> </dd>
</dl>
