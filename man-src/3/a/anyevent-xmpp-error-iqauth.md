---
title: "AnyEvent::XMPP::Error::IQAuth(3)"
name: "anyevent-xmpp-error-iqauth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-iqauth/"
description: "AnyEvent::XMPP::Error::IQAuth – IQ authentication error"
---

<p>AnyEvent::XMPP::Error::IQAuth – IQ authentication error</p>
<p>Subclass of AnyEvent::XMPP::Error</p> <h3>METHODS</h3>
<dl> 
<dt><b>context</b></dt> 
<dd>This method returns either: <p>&quot;iq_error&quot; which means that a IQ error was caught, which can be accessed with the &quot;iq_error&quot; method.</p> <p>Or: &quot;no_fields&quot; which means that no form fields were found in the IQ auth result.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
