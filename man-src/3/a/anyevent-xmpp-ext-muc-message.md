---
title: "AnyEvent::XMPP::Ext::MUC::Message(3)"
name: "anyevent-xmpp-ext-muc-message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-muc-message/"
description: "AnyEvent::XMPP::Ext::MUC::Message – A room message"
---

<p>AnyEvent::XMPP::Ext::MUC::Message – A room message</p>  <h2>DESCRIPTION</h2>
<p>This message represents a message from a MUC room. It is derived from AnyEvent::XMPP::IM::Message. (You can use the methods from that class to access it for example).</p>
<p>Also the methods like eg. &quot;make_reply&quot; return a AnyEvent::XMPP::Ext::MUC::Message.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This constructor takes the same arguments that the constructor for AnyEvent::XMPP::IM::Message takes.</dd> 
<dt><b>room</b></dt> 
<dd>Returns the chatroom in which' context this message was sent.</dd> 
<dt><b>send ([$room])</b></dt> 
<dd>This method send this message. If $room is defined it will set the connection of this message object before it is send.</dd> 
<dt><b>make_reply ([$msg])</b></dt> 
<dd>This method returns a new instance of AnyEvent::XMPP::Ext::MUC::Message. The destination address, connection and type of the returned message object will be set. <p>If $msg is defined and an instance of AnyEvent::XMPP::Ext::MUC::Message the destination address, connection and type of $msg will be changed and this method will not return a new instance of AnyEvent::XMPP::Ext::MUC::Message.</p> <p>If $self is a message of type 'groupchat' the &quot;to&quot; attribute will be set to the bare JID of the room for the reply.</p> </dd> 
<dt><b>from_nick</b></dt> 
<dd>This method returns the nickname of the source of this message.</dd> 
<dt><b>is_private</b></dt> 
<dd>This method returns true when the message was not directed to the room, but privately to you.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
