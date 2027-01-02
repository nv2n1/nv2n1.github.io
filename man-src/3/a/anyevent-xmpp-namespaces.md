---
title: "AnyEvent::XMPP::Namespaces(3)"
name: "anyevent-xmpp-namespaces"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-namespaces/"
description: "AnyEvent::XMPP::Namespaces – XMPP namespace collection and aliasing class"
---

<p>AnyEvent::XMPP::Namespaces – XMPP namespace collection and aliasing class</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Namespaces qw/xmpp_ns set_xmpp_ns_alias/;
   set_xmpp_ns_alias (stanzas =&gt; 'urn:ietf:params:xml:ns:xmpp-stanzas');</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a simple namespaces aliasing mechanism to ease handling of namespaces when traversing AnyEvent::XMPP::Node objects and writing XML with AnyEvent::XMPP::Writer.</p> <h2>XMPP NAMESPACES</h2>
<p>There are already some aliases defined for the XMPP XML namespaces which make handling of namepsaces a bit easier:</p>

<pre>   stream  =&gt; http://etherx.jabber.org/streams
   xml     =&gt; http://www.w3.org/XML/1998/namespace
   streams =&gt; urn:ietf:params:xml:ns:xmpp-streams
   session =&gt; urn:ietf:params:xml:ns:xmpp-session
   stanzas =&gt; urn:ietf:params:xml:ns:xmpp-stanzas
   sasl    =&gt; urn:ietf:params:xml:ns:xmpp-sasl
   bind    =&gt; urn:ietf:params:xml:ns:xmpp-bind
   tls     =&gt; urn:ietf:params:xml:ns:xmpp-tls
   client  =&gt; jabber:client
   roster  =&gt; jabber:iq:roster
   version =&gt; jabber:iq:version
   auth    =&gt; jabber:iq:auth
   iq_oob  =&gt; jabber:iq:oob
   x_oob   =&gt; jabber:x:oob
   disco_info  =&gt; http://jabber.org/protocol/disco#info
   disco_items =&gt; http://jabber.org/protocol/disco#items
   register    =&gt; http://jabber.org/features/iq-register
   iqauth      =&gt; http://jabber.org/features/iq-auth
   data_form   =&gt; jabber:x:data
   ping        =&gt; urn:xmpp:ping
   vcard       =&gt; vcard-temp
   pubsub      =&gt; http://jabber.org/protocol/pubsub
   pubsub_own  =&gt; http://jabber.org/protocol/pubsub#owner
   pubsub_ev   =&gt; http://jabber.org/protocol/pubsub#event
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>xmpp_ns ($alias)</b></dt> 
<dd>Returns am uri for the registered $alias or undef if none exists.</dd> 
<dt><b>xmpp_ns_maybe ($alias_or_namespace_uri)</b></dt> 
<dd>This method tries to find whether there is a alias $alias_or_namespace_uri registered and if not it returns $alias_or_namespace_uri.</dd> 
<dt><b>set_xmpp_ns_alias ($alias, </b><b>$namespace_uri</b><b>)</b></dt> 
<dd>Sets an $alias for the $namespace_uri.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
