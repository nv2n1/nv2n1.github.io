---
title: "AnyEvent::XMPP::Error::SASL(3)"
name: "anyevent-xmpp-error-sasl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-sasl/"
description: "AnyEvent::XMPP::Error::SASL – SASL authentication error"
---

<p>AnyEvent::XMPP::Error::SASL – SASL authentication error</p>
<p>Subclass of AnyEvent::XMPP::Error</p> <h3>METHODS</h3>
<dl> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object for this stream error.</dd> 
<dt><b>condition ()</b></dt> 
<dd>Returns the error condition, which might be one of:  <pre>   aborted
   incorrect-encoding
   invalid-authzid
   invalid-mechanism
   mechanism-too-weak
   not-authorized
   temporary-auth-failure
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
