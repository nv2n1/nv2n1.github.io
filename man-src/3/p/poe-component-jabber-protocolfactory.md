---
title: "POE::Component::Jabber::ProtocolFactory(3)"
name: "poe-component-jabber-protocolfactory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-protocolfactory/"
description: "POE::Component::Jabber::ProtocolFactory – protected helper class to handle different protocols"
---

<p>POE::Component::Jabber::ProtocolFactory – protected helper class to handle different protocols</p> <h2>SYNOPSIS</h2>
<pre><code>PCJ::ProtocolFactory is a protected helper class used to instantiate specific Protocols based on exported constants</code></pre><h2>DESCRIPTION</h2>
<p>PCJ internally uses PCJ::ProtocolFactory to turn the ConnectionType argument into a Protocol object used to implement the various supported dialects. This is why the accepted arguments are exported as constants upon use.</p> <h2>FUNCTIONS</h2>
<p>By default no functions are exported beyond the accepted arguments. Only a package function is available:</p>
<dl> 
<dt>get_guts [Protected]</dt> 
<dd>get_guts takes a single argument and that is a defined constant exported by this module. It returns a PCJ::Protocol object. <p>See PCJ::Protocol for details on its methods and implementing different Protocols.</p> </dd>
</dl> <h2>CONSTANTS</h2>
<p>Below are the constants that are exported. Their names are rather self-explanatory:</p>
<dl> 
<dt>XMPP</dt> 
 
<dt>LEGACY</dt> 
 
<dt>JABBERD14_COMPONENT</dt> 
 
<dt>JABBERD20_COMPONENT</dt> 

</dl> <h2>NOTES</h2>
<p>All supported Protocol types are implemented herein. get_guts will confess if it receives an invalid argument.</p> <h2>AUTHOR</h2>
<p>(c) Copyright 2007-2009 Nicholas Perez. Released under the GPL.</p>
