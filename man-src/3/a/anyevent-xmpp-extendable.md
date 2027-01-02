---
title: "AnyEvent::XMPP::Extendable(3)"
name: "anyevent-xmpp-extendable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-extendable/"
description: "AnyEvent::XMPP::Extendable – Extendable baseclass"
---

<p>AnyEvent::XMPP::Extendable – Extendable baseclass</p> <h2>DESCRIPTION</h2>
<p>This class provides a mechanism to add extensions. Please note that the class that derives from this must also derive from AnyEvent::XMPP::Event!</p>
<p>Please see AnyEvent::XMPP::Ext for more information about this mechanism.</p>
<dl> 
<dt><b>add_extension ($ext)</b></dt> 
<dd>This method extends the current object with a AnyEvent::XMPP::Ext object. $ext must be an instance of AnyEvent::XMPP::Ext. <p>Basically &quot;add_extension&quot; makes the extension an event receiver for all events that the extended object receives.</p> </dd> 
<dt><b>remove_extension ($ext)</b></dt> 
<dd>This method removes the extension $ext.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
