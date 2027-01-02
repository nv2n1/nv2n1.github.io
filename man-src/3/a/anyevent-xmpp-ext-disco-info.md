---
title: "AnyEvent::XMPP::Ext::Disco::Info(3)"
name: "anyevent-xmpp-ext-disco-info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-disco-info/"
description: "AnyEvent::XMPP::Ext::Disco::Info – Service discovery info"
---

<p>AnyEvent::XMPP::Ext::Disco::Info – Service discovery info</p>  <h2>DESCRIPTION</h2>
<p>This class represents the result of a disco info request sent by a &quot;AnyEvent::XMPP::Ext::Disco&quot; handler.</p> <h2>METHODS</h2>
<dl> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object of the IQ query.</dd> 
<dt><b>jid ()</b></dt> 
<dd>Returns the JID these items belong to.</dd> 
<dt><b>node ()</b></dt> 
<dd>Returns the node these items belong to (may be undef).</dd> 
<dt><b>identities ()</b></dt> 
<dd>Returns a list of hashrefs which contain following keys:  <pre>   category, type, name, xml_node
    </pre> <p>&quot;category&quot; is the category of the identity. &quot;type&quot; is the type of the identity. &quot;name&quot; is the human readable name of the identity and might be undef. &quot;xml_node&quot; is the AnyEvent::XMPP::Node object of the &lt;identity/&gt; node.</p> <p>&quot;category&quot; and &quot;type&quot; may be one of those defined on:</p>  <pre>   http://www.xmpp.org/registrar/disco-categories.html
    </pre> </dd> 
<dt><b>features ()</b></dt> 
<dd>Returns a hashref of key/value pairs where the key is the feature name as listed on:  <pre>   http://www.xmpp.org/registrar/disco-features.html
    </pre> <p>and the value is a AnyEvent::XMPP::Node object for the &lt;feature/&gt; node.</p> </dd> 
<dt><b>debug_dump ()</b></dt> 
<dd>Prints the information of this Info object to stdout.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
