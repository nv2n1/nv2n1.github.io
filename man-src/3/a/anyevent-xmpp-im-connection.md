---
title: "AnyEvent::XMPP::IM::Connection(3)"
name: "anyevent-xmpp-im-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-connection/"
description: "AnyEvent::XMPP::IM::Connection – \"XML\" stream that implements the XMPP RFC 3921."
---

<p>AnyEvent::XMPP::IM::Connection – &quot;XML&quot; stream that implements the XMPP RFC 3921.</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Connection;
   my $con = AnyEvent::XMPP::Connection-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a XMPP instant messaging connection and implements RFC 3921.</p>
<p>This module is a subclass of &quot;AnyEvent::XMPP::Connection&quot; and inherits all methods. For example &quot;reg_cb&quot; and the stanza sending routines.</p>
<p>For additional events that can be registered to look below in the EVENTS section.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This is the constructor. It takes the same arguments as the constructor of AnyEvent::XMPP::Connection along with a few others:</dd>
</dl> <dl> 
<dt>dont_retrieve_roster =&gt; $bool</dt> 
<dd>Set this to a true value if no roster should be requested on connection establishment. You can retrieve the roster later if you want to with the &quot;retrieve_roster&quot; method. <p>The internal roster will be set even if this option is active, and even presences will be stored in there, except that the &quot;get_contacts&quot; method on the roster object won't return anything as there are no roster items.</p> </dd> 
<dt>initial_presence =&gt; $priority</dt> 
<dd>This sets whether the initial presence should be sent. $priority should be the priority of the initial presence. The default value for the initial presence $priority is 10. <p>If you pass a undefined value as $priority no initial presence will be sent!</p> </dd>
</dl> 
<dl> 
<dt><b>retrieve_roster ($cb)</b></dt> 
<dd>This method initiates a roster request. If you set &quot;dont_retrieve_roster&quot; when creating this connection no roster was retrieved. You can do that with this method. The coderef in $cb will be called after the roster was retrieved. <p>The first argument of the callback in $cb will be the roster and the second will be a AnyEvent::XMPP::Error::IQ object when an error occurred while retrieving the roster.</p> </dd> 
<dt><b>get_roster</b></dt> 
<dd>Returns the roster object of type AnyEvent::XMPP::IM::Roster.</dd>
</dl> <h2>EVENTS</h2>
<p>These additional events can be registered on with &quot;reg_cb&quot;:</p>
<p>In the following events $roster is the AnyEvent::XMPP::IM::Roster object you get by calling &quot;get_roster&quot;.</p>
<p>NODE: The first argument to each callback is always the AnyEvent::XMPP::IM::Connection object itself. Also see Object::Event for more information about registering callbacks.</p>
<dl> 
<dt>session_ready</dt> 
<dd>This event is generated when the session has been fully established and can be used to send around messages and other stuff.</dd> 
<dt>session_error =&gt; $error</dt> 
<dd>If an error happened during establishment of the session this event will be generated. $error will be an AnyEvent::XMPP::Error::IQ error object.</dd> 
<dt>roster_update =&gt; $roster, $contacts</dt> 
<dd>This event is emitted when a roster update has been received. $contacts is an array reference of AnyEvent::XMPP::IM::Contact objects which have changed. If a contact was removed it will return 'remove' when you call the &quot;subscription&quot; method on it. <p>The first time this event is sent is when the roster was received for the first time.</p> </dd> 
<dt>roster_error =&gt; $error</dt> 
<dd>If an error happened during retrieval of the roster this event will be generated. $error will be an AnyEvent::XMPP::Error::IQ error object.</dd> 
<dt>presence_update =&gt; $roster, $contact, $old_presence, $new_presence</dt> 
<dd>This event is emitted when the presence of a contact has changed. $contact is the AnyEvent::XMPP::IM::Contact object which presence status has changed. $old_presence is a AnyEvent::XMPP::IM::Presence object which represents the presence prior to the change. $new_presence is a AnyEvent::XMPP::IM::Presence object which represents the presence after to the change. The new presence might be undef if the new presence is 'unavailable'.</dd> 
<dt>presence_error =&gt; $error</dt> 
<dd>This event is emitted when a presence stanza error was received. $error will be an AnyEvent::XMPP::Error::Presence error object.</dd> 
<dt>message =&gt; $msg</dt> 
<dd>This event is emitted when a message was received. $msg is a AnyEvent::XMPP::IM::Message object.</dd> 
<dt>message_error =&gt; $error</dt> 
<dd>This event is emitted when a message stanza error was received. $error will be an AnyEvent::XMPP::Error::Message error object.</dd> 
<dt>contact_request_subscribe =&gt; $roster, $contact, $message</dt> 
<dd>This event is generated when the $contact wants to subscribe to your presence. <p>If you want to accept or decline the request, call &quot;send_subscribed&quot; method of AnyEvent::XMPP::IM::Contact or &quot;send_unsubscribed&quot; method of AnyEvent::XMPP::IM::Contact on $contact.</p> <p>If you want to start a mutual subscription you have to call &quot;send_subscribe&quot; <b>AFTER</b> you accepted or declined with &quot;send_subscribed&quot;/&quot;send_unsubscribed&quot;. Calling it in the opposite order gets some servers confused!</p> <p>If a &quot;status&quot; element was transmitted with the subscription it's contents will be in $message. Which is usually a text written from the one who requests subscription.</p> </dd> 
<dt>contact_subscribed =&gt; $roster, $contact, $message</dt> 
<dd>This event is generated when $contact subscribed you to his presence successfully. <p>If a &quot;status&quot; element was transmitted with the subscribed presence it's contents will be in $message.</p> </dd> 
<dt>contact_did_unsubscribe =&gt; $roster, $contact, $message</dt> 
<dd>This event is generated when $contact unsubscribes from your presence. <p>If you want to unsubscribe from him call the &quot;send_unsubscribe&quot; method of AnyEvent::XMPP::IM::Contact on $contact.</p> <p>If a &quot;status&quot; element was transmitted with the unsubscription it's contents will be in $message. Which is usually a text written from the one who unsubscribes.</p> </dd> 
<dt>contact_unsubscribed =&gt; $roster, $contact, $message</dt> 
<dd>This event is generated when $contact unsubscribed you from his presence. <p>If you want to unsubscribe him from your presence call the &quot;send_unsubscribed&quot; method of AnyEvent::XMPP::IM::Contact on $contact.</p> <p>If a &quot;status&quot; element was transmitted with the unsubscription it's contents will be in $message.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
