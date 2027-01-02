---
title: "AnyEvent::XMPP::Error(3)"
name: "anyevent-xmpp-error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-error/"
description: "AnyEvent::XMPP::Error – Error class hierarchy for error reporting"
---

<p>AnyEvent::XMPP::Error – Error class hierarchy for error reporting</p> <h2>SYNOPSIS</h2>
<pre><code>   die $error-&gt;string;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a helper class for abstracting any kind of error that occurs in AnyEvent::XMPP.</p>
<p>You receive instances of these objects by various events.</p> <h2>SUPER CLASS</h2>
<p>AnyEvent::XMPP::Error - The super class of all errors</p> <h3>METHODS</h3>
<p>These methods are implemented by all subclasses.</p>
<dl> 
<dt><b>string ()</b></dt> 
<dd>Returns a humand readable string for this error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
