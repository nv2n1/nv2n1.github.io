---
title: "Mail::SpamAssassin::Conf::SQL(3)"
name: "mail-spamassassin-conf-sql"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-conf-sql/"
description: "Mail::SpamAssassin::Conf::SQL – load SpamAssassin scores from SQL database"
---

<p>Mail::SpamAssassin::Conf::SQL – load SpamAssassin scores from SQL database</p> <h2>SYNOPSIS</h2>
<pre><code>  (see Mail::SpamAssassin)</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin is a module to identify spam using text analysis and several internet-based realtime blocklists.</p>
<p>This class is used internally by SpamAssassin to load scores from an SQL database. Please refer to the &quot;Mail::SpamAssassin&quot; documentation for public interfaces.</p> <h2>METHODS</h2>
<dl> 
<dt>$f-&gt;load ($username)</dt> 
<dd>Read configuration parameters from SQL database and parse scores from it.</dd>
</dl>
