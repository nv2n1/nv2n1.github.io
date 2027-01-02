---
title: "AnyEvent::XMPP::Error::Register(3)"
name: "anyevent-xmpp-error-register"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-register/"
description: "AnyEvent::XMPP::Error::Register – In-band registration error"
---

<p>AnyEvent::XMPP::Error::Register – In-band registration error</p>
<p>Subclass of AnyEvent::XMPP::Error::IQ</p> <h2>DESCRIPTION</h2>
<p>This is a In-band registration error. For a mapping of IQ error values to their meaning please consult XEP-0077 for now.</p> <h2>METHODS</h2>
<dl> 
<dt><b>register_state ()</b></dt> 
<dd>Returns the state of registration, one of:  <pre>   register
   unregister
   submit
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
