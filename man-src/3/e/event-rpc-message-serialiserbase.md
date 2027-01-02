---
title: "Event::RPC::Message::SerialiserBase(3)"
name: "event-rpc-message-serialiserbase"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-message-serialiserbase/"
description: "Event::RPC::Message::SerialiserBase – Base for some message classes"
---

<p>Event::RPC::Message::SerialiserBase – Base for some message classes</p> <h2>SYNOPSIS</h2>
<pre><code>  # Internal module. No documented public interface.</code></pre><h2>DESCRIPTION</h2>
<p>This module implements universal FREEZE/THAW methodes for JSON and CBOR based message format classes. Unfortunately these modules can't take callbacks for these tasks but require to pollute UNIVERSAL namespace for this, so when loading several modules overriding these methodes by each other throw warnings. This module exist just to prevent these.</p> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern at zyn dot de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
