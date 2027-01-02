---
title: "AnyEvent::XMPP::IM::Presence(3)"
name: "anyevent-xmpp-im-presence"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-presence/"
description: "AnyEvent::XMPP::IM::Presence – XMPP presence"
---

<p>AnyEvent::XMPP::IM::Presence – XMPP presence</p>  <h2>DESCRIPTION</h2>
<p>This module represents an XMPP presence. It stores the full JID of the contact, the show value, status value and priority.</p>
<p>AnyEvent::XMPP::IM::Presence is derived from AnyEvent::XMPP::IM::Delayed, use the interface described there to find out whether this presence was delayed.</p> <h2>METHODS</h2>
<dl> 
<dt><b>jid</b></dt> 
<dd>Returns the full JID of this presence.</dd> 
<dt><b>priority</b></dt> 
<dd>Returns the priority of this presence.</dd> 
<dt><b>status_all_lang</b></dt> 
<dd>Returns all language tags of available status descriptions. See also status.</dd> 
<dt><b>show</b></dt> 
<dd>Returns the show value of this presence, which is one of:  <pre>   'away', 'chat', 'dnd', 'xa'
    </pre> <p>or the empty string if the presence is 'available'.</p> </dd> 
<dt><b>status ([$lang])</b></dt> 
<dd>Returns the presence description. $lang is optional can should be one of the tags returned by &quot;status_all_lang&quot;.</dd> 
<dt><b>make_message (%args)</b></dt> 
<dd>Returns a AnyEvent::XMPP::IM::Message object with the to field set to this presence full JID. <p>%args are further arguments to the constructor of the message.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
