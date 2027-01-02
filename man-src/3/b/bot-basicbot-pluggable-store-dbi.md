---
title: "Bot::BasicBot::Pluggable::Store::DBI(3)"
name: "bot-basicbot-pluggable-store-dbi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-store-dbi/"
description: "Bot::BasicBot::Pluggable::Store::DBI – use DBI to provide a storage backend"
---

<p>Bot::BasicBot::Pluggable::Store::DBI – use DBI to provide a storage backend</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  my $store = Bot::BasicBot::Pluggable::Store::DBI-&gt;new(
    dsn          =&gt; "dbi:mysql:bot",
    user         =&gt; "user",
    password     =&gt; "password",
    table        =&gt; "brane",
    # create indexes on key/values?
    create_index =&gt; 1,
  );
  $store-&gt;set( "namespace", "key", "value" );</code></pre><h2>DESCRIPTION</h2>
<p>This is a Bot::BasicBot::Pluggable::Store that uses a database to store the values set by modules. Complex values are stored using Storable.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
