---
title: "Bot::BasicBot::Pluggable::Store::Deep(3)"
name: "bot-basicbot-pluggable-store-deep"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-store-deep/"
description: "Bot::BasicBot::Pluggable::Store::Deep – use DBM::Deep to provide a storage backend"
---

<p>Bot::BasicBot::Pluggable::Store::Deep – use DBM::Deep to provide a storage backend</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Bot::BasicBot::Pluggable::Store::Deep-&gt;new(
    file =&gt; "filename"
  );
  $store-&gt;set( "namespace", "key", "value" );</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;Bot::BasicBot::Pluggable::Store&quot; that uses &quot;DBM::Deep&quot; to store the values set by modules.</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005, Simon Wistow</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
