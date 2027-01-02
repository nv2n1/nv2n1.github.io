---
title: "AnyEvent::XMPP::Error::MUC(3)"
name: "anyevent-xmpp-error-muc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-muc/"
description: "AnyEvent::XMPP::Error::MUC – MUC error"
---

<p>AnyEvent::XMPP::Error::MUC – MUC error</p>
<p>Subclass of AnyEvent::XMPP::Error</p> <h3>METHODS</h3>
<dl> 
<dt><b>type</b></dt> 
<dd>This method returns either:</dd>
</dl> <dl> 
<dt>join_timeout</dt> 
<dd>If the joining of the room took too long.</dd> 
<dt>no_config_form</dt> 
<dd>If the room we requested the configuration from didn't provide a data form.</dd> 
<dt>subject_change_forbidden</dt> 
<dd>If changing the subject of a room is not allowed.</dd> 
<dt>message_error</dt> 
<dd>If this is an unidentified message error.</dd>
</dl> <p>If we got a presence error the method &quot;presence_error&quot; returns a AnyEvent::XMPP::Error::Presence object with further details. However, this class tries to provide a mapping for you (the developer) to ease the load of figuring out which error means what. To make identification of the errors with XEP-0045 more clear I included the error codes and condition names.</p>
<p>Here are the more descriptive types:</p>
<dl> 
<dt>password_required</dt> 
<dd>Entering a room Inform user that a password is required. <p>(Condition: not-authorized, Code: 401)</p> </dd> 
<dt>banned</dt> 
<dd>Entering a room Inform user that he or she is banned from the room <p>(Condition: forbidden, Code: 403)</p> </dd> 
<dt>room_locked</dt> 
<dd>Entering a room Inform user that the room does not exist and someone is currently creating it. <p>(Condition: item-not-found, Code: 404)</p> </dd> 
<dt>room_not_creatable</dt> 
<dd>Entering a room Inform user that room creation is restricted <p>(Condition: not-allowed, Code: 405)</p> </dd> 
<dt>use_reserved_nick</dt> 
<dd>Entering a room Inform user that the reserved roomnick must be used <p>(Condition: not-acceptable, Code: 406)</p> </dd> 
<dt>not_on_memberlist</dt> 
<dd>Entering a room Inform user that he or she is not on the member list <p>(Condition: registration-required, Code: 407)</p> </dd> 
<dt>nickname_in_use</dt> 
<dd>Entering a room Inform user that his or her desired room nickname is in use or registered by another user <p>(Condition: conflict, Code: 409)</p> </dd> 
<dt>room_full</dt> 
<dd>Entering a room Inform user that the maximum number of users has been reached <p>(Condition: service-unavailable, Code: 503)</p> </dd>
</dl> <p>The condition and code are also available through the AnyEvent::XMPP::Error::Presence object returned by &quot;presence_error&quot;, see below.</p> <dl> 
<dt><b>text</b></dt> 
<dd>This method returns a human readable text if one is available.</dd> 
<dt><b>presence_error</b></dt> 
<dd>Returns a AnyEvent::XMPP::Error::Presence object if this error origins to such an error and not some internal error.</dd> 
<dt><b>message_error</b></dt> 
<dd>Returns a AnyEvent::XMPP::Error::Message object if this error origins to such an error and not some internal error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
