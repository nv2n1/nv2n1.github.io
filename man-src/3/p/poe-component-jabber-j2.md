---
title: "POE::Component::Jabber::J2(3)"
name: "poe-component-jabber-j2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-j2/"
description: "POE::Component::Jabber::J2 – connect to the jabberd20 router as a service"
---

<p>POE::Component::Jabber::J2 – connect to the jabberd20 router as a service</p> <h2>SYNOPSIS</h2>
<pre><code>PCJ::J2 is a Protocol implementation that is used to connect to the jabberd20 router as a service.</code></pre><h2>DESCRIPTION</h2>
<p>PCJ::J2 implements the jabberd2 component spec located here: (http://jabberd.jabberstudio.org/dev/docs/component.shtml) Specifically, PCJ::J2 will negotiate TLS, SASL, and domain binding required to establish a working connection with jabberd2 as a service.</p> <h2>METHODS</h2>
<p>Please see PCJ::Protocol for what methods this class supports.</p> <h2>EVENTS</h2>
<p>Listed are the exported events that make their way into the PCJ session:</p>
<dl> 
<dt>set_auth</dt> 
<dd>This handles the initial SASL authentication portion of the connection.</dd> 
<dt>init_input_handler</dt> 
<dd>This is our entry point. This is what PCJ uses to deliver events to us. It handles various responses until the connection is initialized fully.</dd> 
<dt>build_tls_wheel</dt> 
<dd>If TLS is required by the server, this is where that negotiation process happens.</dd> 
<dt>challenge_response</dt> 
<dd>This handles the subsequent SASL authentication steps.</dd> 
<dt>binding</dt> 
<dd>This handles the domain binding</dd>
</dl> <h2>NOTES AND BUGS</h2>
<p>This Protocol may implement the spec, but this spec hasn't been touched in quite some time. If for some reason my implementation fails against a particular jabberd2 version, please let me know.</p>
<p>The underlying backend has changed this release to now use a new Node implementation based on XML::LibXML::Element. Please see POE::Filter::XML::Node documentation for the relevant API changes.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Nicholas Perez. Distributed under the GPL.</p>
