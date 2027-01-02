---
title: "AnyEvent::XMPP::IM::Account(3)"
name: "anyevent-xmpp-im-account"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-account/"
description: "AnyEvent::XMPP::IM::Account – Instant messaging account"
---

<p>AnyEvent::XMPP::IM::Account – Instant messaging account</p> <h2>SYNOPSIS</h2>
<pre><code>   my $cl = AnyEvent::XMPP::IM::Client-&gt;new;
   ...
   my $acc = $cl-&gt;get_account ($jid);</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a class for IM accounts. It is used by AnyEvent::XMPP::Client.</p>
<p>You can get an instance of this class only by calling the &quot;get_account&quot; method on a AnyEvent::XMPP::Client object.</p> <h2>METHODS</h2>
<dl> 
<dt><b>connection ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::IM::Connection object if this account already has one (undef otherwise).</dd> 
<dt><b>is_connected ()</b></dt> 
<dd>Returns true if this accunt is connected.</dd> 
<dt><b>jid ()</b></dt> 
<dd>Returns either the full JID if the account is connected or returns the bare jid if not.</dd> 
<dt><b>bare_jid ()</b></dt> 
<dd>Returns always the bare JID of this account after stringprep has been applied, so you can compare the JIDs returned from this function.</dd> 
<dt><b>nickname ()</b></dt> 
<dd>Your nickname for this account.</dd> 
<dt><b>nickname_for_jid ($jid)</b></dt> 
<dd>This method transforms the $jid to a nickname. It looks the $jid up in the roster and looks for a nickname. If no nickname could be found in the roster it returns the node part for the $jid.</dd> 
<dt><b>send_tracked_message ($msg)</b></dt> 
<dd>This method sends the AnyEvent::XMPP::IM::Message object in $msg. The &quot;to&quot; attribute of the message is adjusted by the conversation tracking mechanism.</dd>
</dl> <h2>EVENTS</h2>
<p>For these events callbacks can be registered (with the Object::Event interface):</p>
<dl> 
<dt>tracked_message_destination =&gt; $bare_jid, $full_jid</dt> 
<dd>This event is emitted whenever the message tracking mechanism changes (or sets) it's destination resource for the $bare_jid to $full_jid.</dd> 
<dt>removed</dt> 
<dd>Whenever the account is removed from the AnyEvent::XMPP::Client (eg. when disconnected) this event is emitted before it is destroyed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
