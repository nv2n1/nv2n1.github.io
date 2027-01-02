---
title: "Mail::SRS::Guarded(3)"
name: "mail-srs-guarded"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-srs-guarded/"
description: "Mail::SRS::Guarded – A guarded Sender Rewriting Scheme (recommended)"
---

<p>Mail::SRS::Guarded – A guarded Sender Rewriting Scheme (recommended)</p> <h2>SYNOPSIS</h2>
<pre><code>        use Mail::SRS::Guarded;
        my $srs = new Mail::SRS::Guarded(...);</code></pre><h2>DESCRIPTION</h2>
<p>This is the default subclass of Mail::SRS. An instance of this subclass is actually constructed when &quot;new Mail::SRS&quot; is called.</p>
<p>Note that allowing variable separators after the SRS\d token means that we must preserve this separator in the address for a possible reversal. SRS1 does not need to understand the SRS0 address, just preserve it, on the assumption that it is valid and that the host doing the final reversal will perform cryptographic tests. It may therefore strip just the string SRS0 and not the separator. This explains the appearance of a double separator in SRS1&lt;sep&gt;&lt;hostname&gt;=&lt;sep&gt;.</p>
<p>See Mail::SRS for details of the standard SRS subclass interface. This module provides the methods <b>compile()</b> and <b>parse()</b>. It operates without store, and guards against gaming the shortcut system.</p> <h2>SEE ALSO</h2>
<p>Mail::SRS</p>
