---
title: "Mail::SpamAssassin::Conf::LDAP(3)"
name: "mail-spamassassin-conf-ldap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-conf-ldap/"
description: "Mail::SpamAssassin::Conf::LDAP – load SpamAssassin scores from LDAP database"
---

<p>Mail::SpamAssassin::Conf::LDAP – load SpamAssassin scores from LDAP database</p> <h2>SYNOPSIS</h2>
<pre><code>  (see Mail::SpamAssassin)</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin is a module to identify spam using text analysis and several internet-based realtime blocklists.</p>
<p>This class is used internally by SpamAssassin to load scores from an LDAP database. Please refer to the &quot;Mail::SpamAssassin&quot; documentation for public interfaces.</p> <h2>METHODS</h2>
<dl> 
<dt>$f-&gt;load ($username)</dt> 
<dd>Read configuration parameters from LDAP server and parse scores from it.</dd>
</dl>
