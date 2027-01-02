---
title: "AnyEvent::XMPP::IM::Roster(3)"
name: "anyevent-xmpp-im-roster"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-roster/"
description: "AnyEvent::XMPP::IM::Roster – Instant messaging roster for XMPP"
---

<p>AnyEvent::XMPP::IM::Roster – Instant messaging roster for XMPP</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::IM::Connection-&gt;new (...);
   ...
   my $ro  = $con-&gt;roster;
   if (my $c = $ro-&gt;get_contact ('test@example.com')) {
      $c-&gt;make_message ()-&gt;add_body ("Hello there!")-&gt;send;
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a class for roster objects which contain contact information.</p>
<p>It manages the roster of a JID connected by an AnyEvent::XMPP::IM::Connection. It manages also the presence information that is received.</p>
<p>You get the roster by calling the &quot;roster&quot; method on an AnyEvent::XMPP::IM::Connection object. There is no other way.</p> <h2>METHODS</h2>
<dl> 
<dt><b>is_retrieved</b></dt> 
<dd>Returns true if this roster was fetched from the server or false if this roster hasn't been retrieved yet.</dd> 
<dt><b>new_contact ($jid, </b><b>$name</b><b>, </b><b>$groups</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method sends a roster item creation request to the server. $jid is the JID of the contact. $name is the nickname of the contact, which can be undef. $groups should be a array reference containing the groups this contact should be in. <p>The callback in $cb will be called when the creation is finished. The first argument will be the &quot;AnyEvent::XMPP::IM::Contact&quot; object if no error occured. The second argument will be an AnyEvent::XMPP::Error::IQ object if the request resulted in an error.</p> <p>Please note that the contact you are given in that callback might not yet be on the roster (&quot;is_on_roster&quot; still returns a false value), if the server did send the roster push after the iq result of the roster set, so don't rely on the fact that the contact is on the roster.</p> </dd> 
<dt><b>delete_contact ($jid, </b><b>$cb</b><b>)</b></dt> 
<dd>This method will send a request to the server to delete this contact from the roster. It will result in cancelling all subscriptions. <p>$cb will be called when the request was finished. The first argument to the callback might be a AnyEvent::XMPP::Error::IQ object if the request resulted in an error.</p> </dd> 
<dt><b>get_contact ($jid)</b></dt> 
<dd>Returns the contact on the roster with the JID $jid. (If $jid is not bare the resource part will be stripped before searching) <p><b>NOTE:</b> This method will also return contacts that we have only presence for. To be sure the contact is on the users roster you need to call the &quot;is_on_roster&quot; method on the contact.</p> <p>The return value is an instance of AnyEvent::XMPP::IM::Contact.</p> </dd> 
<dt><b>get_contacts</b></dt> 
<dd>Returns the contacts that are on this roster as AnyEvent::XMPP::IM::Contact objects. <p>NOTE: This method only returns the contacts that have a roster item. If you haven't retrieved the roster yet the presence information is still stored but you have to get the contacts without a roster item with the &quot;get_contacts_off_roster&quot; method. See below.</p> </dd> 
<dt><b>get_contacts_off_roster</b></dt> 
<dd>Returns the contacts that are not on the roster but for which we have received presence. Return value is a list of AnyEvent::XMPP::IM::Contact objects. <p>See also documentation of &quot;get_contacts&quot; method of AnyEvent::XMPP::IM::Roster above.</p> </dd> 
<dt><b>get_own_contact</b></dt> 
<dd>This method returns a AnyEvent::XMPP::IM::Contact object which stands for ourself. It will be used to keep track of our own presences.</dd> 
<dt><b>debug_dump</b></dt> 
<dd>This prints the roster and all it's contacts and their presences.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>AnyEvent::XMPP::IM::Connection, AnyEvent::XMPP::IM::Contact, AnyEvent::XMPP::IM::Presence</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
