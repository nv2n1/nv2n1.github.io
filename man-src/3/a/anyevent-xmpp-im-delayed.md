---
title: "AnyEvent::XMPP::IM::Delayed(3)"
name: "anyevent-xmpp-im-delayed"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-im-delayed/"
description: "AnyEvent::XMPP::IM::Delayed – A delayed \"XML\" stanza"
---

<p>AnyEvent::XMPP::IM::Delayed – A delayed &quot;XML&quot; stanza</p>  <h2>DESCRIPTION</h2>
<p>This module handles the delayed fields of stanzas and is a superclass of AnyEvent::XMPP::IM::Message and AnyEvent::XMPP::IM::Presence.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>The constructor takes no arguments and makes just a new object of this class.</dd> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object for this stream error.</dd> 
<dt><b>fetch_delay_from_node ($node)</b></dt> 
<dd>$node must be a AnyEvent::XMPP::Node. This method will try to fetch the delay information from the $node. It will look in the lists of child nodes for the delay elements and set it's values from there.</dd> 
<dt><b>delay_from</b></dt> 
<dd>This method returns either the original source of a maybe delayed stanza. It's the JID of the original entity that sent the stanza. <p>This method returns undef if this stanza was not delayed.</p> <p>And this method returns undef if this stanza had no details about who sent the message in the first place.</p> <p>To find out whether this stanza was delayed use the &quot;delay_stamp&quot; method.</p> </dd> 
<dt><b>delay_stamp</b></dt> 
<dd>This method returns the timestamp in XMPP format which can be fed to the &quot;from_xmpp_datetime&quot; function documented in AnyEvent::XMPP::Util. <p>(Please note that this might be a newstyle XEP-0087 timestamp or old style legacy timestamp)</p> <p>If the stanza was not delayed this method returns undef.</p> </dd> 
<dt><b>delay_reason</b></dt> 
<dd>This method might return a human readable string containing the reason why the stanza was delayed. <p>Will be undef if stanza contained no delay.</p> </dd> 
<dt><b>is_delayed</b></dt> 
<dd>If this method returns a true value then this stanza was delayed. Otherwise it returns undef.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
