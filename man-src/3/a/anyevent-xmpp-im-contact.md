---
title: "AnyEvent::XMPP::IM::Contact(3)"
name: "anyevent-xmpp-im-contact"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-contact/"
description: "AnyEvent::XMPP::IM::Contact – Instant messaging roster contact"
---

<p>AnyEvent::XMPP::IM::Contact – Instant messaging roster contact</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::IM::Connection-&gt;new (...);
   ...
   my $ro  = $con-&gt;roster;
   if (my $c = $ro-&gt;get_contact ('test@example.com')) {
      $c-&gt;make_message ()-&gt;add_body ("Hello there!")-&gt;send;
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a class for contact objects which populate a roster (AnyEvent::XMPP::IM::Roster.</p>
<p>There are two types of 'contacts' that are managed by this class. The first are contacts that are on the users roster, and the second are contacts that are <b>not</b> on the users roster.</p>
<p>To find our whether this is a contact which is actually available as roster item in the users roster, you should consult the &quot;is_on_roster&quot; method (see below).</p>
<p>Another special kind of contact is the contact which stands for ourself and is mostly only used for keeping track of our own presences and resources. But note that even if the &quot;is_me&quot; method returns true, the &quot;is_on_roster&quot; method might also return a true value, in case we have a roster item of ourself on the roster (which might happen in rare cases :).</p>
<p>You can get an instance of this class only by calling the &quot;get_contact&quot; function on a roster object.</p> <h2>METHODS</h2>
<dl> 
<dt><b>send_update ($cb, </b><b>%upd</b><b>)</b></dt> 
<dd>This method updates a contact. If the request is finished it will call $cb. If it resulted in an error the first argument of that callback will be a AnyEvent::XMPP::Error::IQ object. <p>The %upd hash should have one of the following keys and defines what parts of the contact to update:</p> </dd>
</dl> <dl> 
<dt>name =&gt; $name</dt> 
<dd>Updates the name of the contact. $name = '' erases the contact.</dd> 
<dt>add_group =&gt; $groups</dt> 
<dd>Adds the contact to the groups in the array reference $groups.</dd> 
<dt>remove_group =&gt; $groups</dt> 
<dd>Removes the contact from the groups in the array reference $groups.</dd> 
<dt>groups =&gt; $groups</dt> 
<dd>This sets the groups of the contact. $groups should be an array reference of the groups.</dd>
</dl> 
<dl> 
<dt><b>send_subscribe ()</b></dt> 
<dd>This method sends this contact a subscription request.</dd> 
<dt><b>send_subscribed ()</b></dt> 
<dd>This method accepts a contact's subscription request.</dd> 
<dt><b>send_unsubscribe ()</b></dt> 
<dd>This method sends this contact a unsubscription request.</dd> 
<dt><b>send_unsubscribed ()</b></dt> 
<dd>This method sends this contact a unsubscription request which unsubscribes ones own presence from him (he wont get any further presence from us).</dd> 
<dt><b>update ($item)</b></dt> 
<dd>This method wants a AnyEvent::XMPP::Node in $item which should be a roster item received from the server. The method will update the contact accordingly and return it self.</dd> 
<dt><b>update_presence ($presence)</b></dt> 
<dd>This method updates the presence of contacts on the roster. $presence must be a AnyEvent::XMPP::Node object and should be a presence packet.</dd> 
<dt><b>get_presence ($jid)</b></dt> 
<dd>This method returns a presence of this contact if it is available. The return value is an instance of AnyEvent::XMPP::IM::Presence or undef if no such presence exists.</dd> 
<dt><b>get_presences</b></dt> 
<dd>Returns all presences of this contact in form of AnyEvent::XMPP::IM::Presence objects.</dd> 
<dt><b>get_priority_presence</b></dt> 
<dd>Returns the presence with the highest priority.</dd> 
<dt><b>groups</b></dt> 
<dd>Returns the list of groups (strings) this contact is in.</dd> 
<dt><b>jid</b></dt> 
<dd>Returns the bare JID of this contact.</dd> 
<dt><b>name</b></dt> 
<dd>Returns the (nick)name of this contact.</dd> 
<dt><b>is_on_roster ()</b></dt> 
<dd>Returns 1 if this is a contact that is officially on the roster and not just a contact we've received presence information for.</dd> 
<dt><b>is_me</b></dt> 
<dd>Returns a true value when this contacts stands for ourself and is only used for receiving presences of our own resources.</dd> 
<dt><b>subscription</b></dt> 
<dd>Returns the subscription state of this contact, which can be one of:  <pre>   'none', 'to', 'from', 'both'
    </pre> <p>If the contact isn't on the roster anymore this method returns:</p>  <pre>   'remove'
    </pre> </dd> 
<dt><b>ask</b></dt> 
<dd>Returns 'subscribe' if we asked this contact for subscription.</dd> 
<dt><b>subscription_pending</b></dt> 
<dd>Returns true if this contact has a pending subscription. That means: the contact has to aknowledge the subscription.</dd> 
<dt><b>nickname</b></dt> 
<dd>Returns the nickname of this contact (or, if none is set in the roster, it returns the node part of the JID)</dd> 
<dt><b>make_message (%args)</b></dt> 
<dd>This method returns a AnyEvent::XMPP::IM::Message object with the to field set to this contacts JID. <p>%args are further arguments for the message constructor.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
