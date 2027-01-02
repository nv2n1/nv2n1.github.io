---
title: "AnyEvent::XMPP::Error::Stream(3)"
name: "anyevent-xmpp-error-stream"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error-stream/"
description: "AnyEvent::XMPP::Error::Stream – XML Stream errors"
---

<p>AnyEvent::XMPP::Error::Stream – XML Stream errors</p>
<p>Subclass of AnyEvent::XMPP::Error</p> <h3>METHODS</h3>
<dl> 
<dt><b>xml_node ()</b></dt> 
<dd>Returns the AnyEvent::XMPP::Node object for this stream error.</dd> 
<dt><b>name ()</b></dt> 
<dd>Returns the name of the error. That might be undef, one of the following strings or some other string that has been discovered by a heuristic (because some servers send errors that are not in the RFC).  <pre>   bad-format
   bad-namespace-prefix
   conflict
   connection-timeout
   host-gone
   host-unknown
   improper-addressing
   internal-server-error
   invalid-from
   invalid-id
   invalid-namespace
   invalid-xml
   not-authorized
   policy-violation
   remote-connection-failed
   resource-constraint
   restricted-xml
   see-other-host
   system-shutdown
   undefined-condition
   unsupported-stanza-type
   unsupported-version
   xml-not-well-formed
    </pre> </dd> 
<dt><b>text ()</b></dt> 
<dd>The humand readable error portion. Might be undef if none was received.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
