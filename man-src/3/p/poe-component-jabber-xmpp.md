---
title: "POE::Component::Jabber::XMPP(3)"
name: "poe-component-jabber-xmpp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-xmpp/"
description: "POE::Component::Jabber::XMPP – connect using the XMPP Jabber protocol"
---

<p>POE::Component::Jabber::XMPP – connect using the XMPP Jabber protocol</p> <h2>SYNOPSIS</h2>
<pre><code>This is a Protocol implementation for the specifics in the XMPP protocol during connection initialization.</code></pre><h2>DESCRIPTION</h2>
<p>PCJ::XMPP provides all the mechanisms to negotiate TLS, SASL, resource binding, and session negotiation that PCJ needs to successfully establish an XMPP connection. In essence, it implements XMPP Core and a smidgeon of XMPP IM.</p> <h2>METHODS</h2>
<p>Please see PCJ::Protocol for what methods this class supports.</p> <h2>EVENTS</h2>
<p>Listed are the exported events that make their way into the PCJ session:</p>
<dl> 
<dt>set_auth</dt> 
<dd>This handles the initial SASL authentication portion of the XMPP connection.</dd> 
<dt>init_input_handler</dt> 
<dd>This is our entry point. This is what PCJ uses to deliver events to us.</dd> 
<dt>build_tls_wheel</dt> 
<dd>If TLS is required by the server, this is where that negotiation process happens.</dd> 
<dt>challenge_response</dt> 
<dd>This handles the subsequent SASL authentication steps.</dd> 
<dt>binding</dt> 
<dd>This handles the resource binding</dd> 
<dt>session_establish</dt> 
<dd>This handles session binding.</dd>
</dl> <h2>NOTES AND BUGS</h2>
<p>Currently, only DIGEST-MD5 and PLAIN SASL mechanisms are supported. Server implementations are free to include more strigent mechanisms, but these are the bare minimum required. (And PLAIN isn't /really/ allowed by the spec, but it is included because it was a requested feature)</p>
<p>The underlying backend has changed this release to now use a new Node implementation based on XML::LibXML::Element. Please see POE::Filter::XML::Node documentation for the relevant API changes.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Nicholas Perez. Distributed under the GPL.</p>
