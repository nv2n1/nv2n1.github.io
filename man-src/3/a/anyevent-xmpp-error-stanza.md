---
title: "AnyEvent::XMPP::Error::Stanza(3)"
name: "anyevent-xmpp-error-stanza"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-stanza/"
description: "AnyEvent::XMPP::Error::Stanza – Stanza errors"
---

<p>AnyEvent::XMPP::Error::Stanza – Stanza errors</p>
<p>Subclass of AnyEvent::XMPP::Error</p> <h3>METHODS</h3>
<dl> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object for this Stanza error. This method returns undef if the Stanza timeouted. <p>In the case of a timeout the &quot;condition&quot; method returns &quot;client-timeout&quot;, &quot;type&quot; returns 'cancel' and &quot;code&quot; undef.</p> </dd> 
<dt><b>type ()</b></dt> 
<dd>This method returns one of:  <pre>   'cancel', 'continue', 'modify', 'auth' and 'wait'
    </pre> </dd> 
<dt><b>code ()</b></dt> 
<dd>This method returns the error code if one was found.</dd> 
<dt><b>condition ()</b></dt> 
<dd>Returns the error condition string if one was found when receiving the Stanza error. It can be undef or one of:  <pre>   bad-request
   conflict
   feature-not-implemented
   forbidden
   gone
   internal-server-error
   item-not-found
   jid-malformed
   not-acceptable
   not-allowed
   not-authorized
   payment-required
   recipient-unavailable
   redirect
   registration-required
   remote-server-not-found
   remote-server-timeout
   resource-constraint
   service-unavailable
   subscription-required
   undefined-condition
   unexpected-request
    </pre> </dd> 
<dt><b>condition_node ()</b></dt> 
<dd>Returns the error condition node if one was found when receiving the Stanza error. This is mostly for debugging purposes.</dd> 
<dt><b>text ()</b></dt> 
<dd>The humand readable error portion. Might be undef if none was received.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
