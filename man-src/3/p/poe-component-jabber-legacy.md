---
title: "POE::Component::Jabber::Legacy(3)"
name: "poe-component-jabber-legacy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-legacy/"
description: "POE::Component::Jabber::Legacy – connect using the pre-XMPP Jabber protocol"
---

<p>POE::Component::Jabber::Legacy – connect using the pre-XMPP Jabber protocol</p> <h2>SYNOPSIS</h2>
<p>PCJ::Legacy is a Protocol implementation for the legacy (ie. Pre-XMPP) Jabber protocol.</p><h2>DESCRIPTION</h2>
<p>PCJ::Legacy implements the simple iq:auth authentication mechanism defined in the deprecated XEP at http://www.xmpp.org/extensions/xep-0078.html. This Protocol class is mainly used for connecting to legacy jabber servers that do not conform the to XMPP1.0 RFC.</p> <h2>METHODS</h2>
<p>Please see PCJ::Protocol for what methods this class supports.</p> <h2>EVENTS</h2>
<p>Listed below are the exported events that end up in PCJ's main session:</p>
<dl> 
<dt>set_auth</dt> 
<dd>This handles construction and sending of the iq:auth query.</dd> 
<dt>init_input_handler</dt> 
<dd>This is our main entry point. This is used by PCJ to deliver all input events until we are finished. Also handles responses to authentication.</dd>
</dl> <h2>NOTES AND BUGS</h2>
<p>Ideally, this class wouldn't be necessary, but there is a large unmoving mass of entrenched users and administrators that refuse to migrate to XMPP. It largely doesn't help that debian still ships jabberd 1.4.3 which does NOT support XMPP.</p>
<p>The underlying backend has changed this release to now use a new Node implementation based on XML::LibXML::Element. Please see POE::Filter::XML::Node documentation for the relevant API changes.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2003-2009 Nicholas Perez. Distributed under the GPL.</p>
