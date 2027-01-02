---
title: "AnyEvent::XMPP::Ext::Disco::Items(3)"
name: "anyevent-xmpp-ext-disco-items"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-disco-items/"
description: "AnyEvent::XMPP::Ext::Disco::Items – Service discovery items"
---

<p>AnyEvent::XMPP::Ext::Disco::Items – Service discovery items</p>  <h2>DESCRIPTION</h2>
<p>This class represents the result of a disco items request sent by a &quot;AnyEvent::XMPP::Ext::Disco&quot; handler.</p> <h2>METHODS</h2>
<dl> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object of the IQ query.</dd> 
<dt><b>jid ()</b></dt> 
<dd>Returns the JID these items belong to.</dd> 
<dt><b>node ()</b></dt> 
<dd>Returns the node these items belong to (may be undef).</dd> 
<dt><b>items ()</b></dt> 
<dd>Returns a list of hashreferences which contain following keys:  <pre>  jid, name, node and xml_node
    </pre> <p>&quot;jid&quot; contains the JID of the item. &quot;name&quot; contains the name of the item and might be undef. &quot;node&quot; contains the node id of the item and might be undef. &quot;xml_node&quot; contains the AnyEvent::XMPP::Node object of the item for further analyses.</p> </dd> 
<dt><b>debug_dump ()</b></dt> 
<dd>Prints these items to stdout for debugging.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
