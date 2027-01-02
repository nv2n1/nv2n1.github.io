---
title: "Event::RPC::Message::Storable(3)"
name: "event-rpc-message-storable"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-message-storable/"
description: "Event::RPC::Message::Storable – Storable message formatting"
---

<p>Event::RPC::Message::Storable – Storable message formatting</p> <h2>SYNOPSIS</h2>
<pre><code>  # Internal module. No documented public interface.</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the message formatting of Event::RPC using Storable. Objects of this class are created internally by Event::RPC::Server and Event::RPC::Client and performs message passing over the network.</p> <h2>IMPORTANT NOTE</h2>
<p>This module is shipped for client/server backward compatibility with Event::RPC prior to 1.06. Due to security considerations it's not recommended to use Storable in real world szenarios. Better use one of the other alternatives (Sereal, CBOR or JSON).</p> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern at zyn dot de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
