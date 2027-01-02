---
title: "AnyEvent::XMPP::Error::IQ(3)"
name: "anyevent-xmpp-error-iq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-iq/"
description: "AnyEvent::XMPP::Error::IQ – IQ errors"
---

<p>AnyEvent::XMPP::Error::IQ – IQ errors</p>
<p>Subclass of AnyEvent::XMPP::Error::Stanza</p> <h3>METHODS</h3>
<dl> 
<dt><b>condition ()</b></dt> 
<dd>Same as AnyEvent::XMPP::Error::Stanza except that in case of a IQ timeout it returns:  <pre>   'client-timeout'
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
