---
title: "AnyEvent::XMPP::Ext::MUC::User(3)"
name: "anyevent-xmpp-ext-muc-user"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-muc-user/"
description: "AnyEvent::XMPP::Ext::MUC::User – User class"
---

<p>AnyEvent::XMPP::Ext::MUC::User – User class</p>  <h2>DESCRIPTION</h2>
<p>This module represents a user (occupant) handle for a MUC. This class is derived from AnyEvent::XMPP::Presence as a user has also a presence within a room.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
 
<dt><b>nick</b></dt> 
<dd>The nickname of the MUC user.</dd> 
<dt><b>affiliation</b></dt> 
<dd>The affiliation of the user.</dd> 
<dt><b>role</b></dt> 
<dd>The role of the user.</dd> 
<dt><b>room</b></dt> 
<dd>The AnyEvent::XMPP::Ext::MUD::Room this user is in.</dd> 
<dt><b>in_room_jid</b></dt> 
<dd>The room local JID of the user.</dd> 
<dt><b>real_jid</b></dt> 
<dd>The real JID of the user, this might be undef if it is an anonymous room.</dd> 
<dt><b>make_message (%args)</b></dt> 
<dd>Returns a AnyEvent::XMPP::Ext::MUC::Message object with the to field set to this presence full JID. <p>%args are further arguments to the constructor of the message.</p> </dd> 
<dt><b>did_create_room</b></dt> 
<dd>This method returns true if the user created a room.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
