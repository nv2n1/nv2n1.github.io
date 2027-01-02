---
title: "Bot::BasicBot::Pluggable::Store::Memory(3)"
name: "bot-basicbot-pluggable-store-memory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-store-memory/"
description: "Bot::BasicBot::Pluggable::Store::Memory – use memory (RAM) to provide a storage backend"
---

<p>Bot::BasicBot::Pluggable::Store::Memory – use memory (RAM) to provide a storage backend</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Bot::BasicBot::Pluggable::Store::Memory-&gt;new();
  $store-&gt;set( "namespace", "key", "value" );</code></pre><h2>DESCRIPTION</h2>
<p>This is a Bot::BasicBot::Pluggable::Store that uses memory (RAM) to store the values set by modules. To spell the obvious out, this means that your data won't persist between invocations of your bot. So this is mainly for testing and storing data for a short time.</p>
<p>This module is just a bare bone subclass of Bot::BasicBot::Pluggable::Store and does not implement any methods of its own. In a perfect world Bot::BasicBot::Pluggable::Store would just be a abstract base class, but it was implemented as normale in-memory storage class. Due to Bot::BasicBot::Pluggable object creation you can either specify a already created storage object or a string that is simply appended to &quot;Bot::BasicBot::Pluggable::Store::&quot;. So if you just want to use memory storage you have to load it this way:</p>

<pre>  my $bot =&gt; Bot::BasicBot::Pluggable-&gt;new ( store =&gt; Bot::BasicBot::Pluggable::Store-&gt;new() );
</pre>
<p>Now you can use load it as any other storage module:</p>

<pre>  my $bot =&gt; Bot::BasicBot::Pluggable-&gt;new ( store =&gt; 'Memory' );
</pre>
<p>In this way we don't break any existing code.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
