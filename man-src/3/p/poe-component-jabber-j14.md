---
title: "POE::Component::Jabber::J14(3)"
name: "poe-component-jabber-j14"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-j14/"
description: "POE::Component::Jabber::J14 – connect to the jabberd14 router as a service"
---

<p>POE::Component::Jabber::J14 – connect to the jabberd14 router as a service</p> <h2>SYNOPSIS</h2>
<pre><code>PCJ::J14 is a Protocol implementation that connects as a service to a jabberd14 server.</code></pre><h2>DESCRIPTION</h2>
<p>PCJ::J14 authenticates with the server backend using the method outlined in XEP-114 (Jabber Component Protocol) [http://www.xmpp.org/extensions/xep-0114.html]</p> <h2>METHODS</h2>
<p>Please see PCJ::Protocol for what methods this class supports.</p> <h2>EVENTS</h2>
<p>Listed below are the exported events that end up in PCJ's main session:</p>
<dl> 
<dt>set_auth</dt> 
<dd>This event constructs and sends the &lt;handshake/&gt; element for authentication.</dd> 
<dt>init_input_handler</dt> 
<dd>This is out main entry point that PCJ uses to send us all of the input. It handles the authentication response.</dd>
</dl> <h2>NOTES AND BUGS</h2>
<p>This only implements the jabber:component:accept namespace (ie. the component initiates the connection to the server).</p>
<p>Also be aware that before this protocol was documented as an XEP, it was widely implemented with loose rules. I conform to this document. If there is a problem with the implementation against older server implementations, let me know.</p>
<p>The underlying backend has changed this release to now use a new Node implementation based on XML::LibXML::Element. Please see POE::Filter::XML::Node documentation for the relevant API changes.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Nicholas Perez. Distributed under the GPL.</p>
