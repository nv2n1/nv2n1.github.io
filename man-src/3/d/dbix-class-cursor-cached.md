---
title: "DBIx::Class::Cursor::Cached(3)"
name: "dbix-class-cursor-cached"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-cursor-cached/"
description: "DBIx::Class::Cursor::Cached – cursor class with built-in caching support"
---

<p>DBIx::Class::Cursor::Cached – cursor class with built-in caching support</p> <h2>SYNOPSIS</h2>
<pre><code>  my $schema = SchemaClass-&gt;connect(
    $dsn, $user, $pass, { cursor_class =&gt; 'DBIx::Class::Cursor::Cached' }
  );
  $schema-&gt;default_resultset_attributes({
    cache_object =&gt; Cache::FileCache-&gt;new({ namespace =&gt; 'SchemaClass' }),
  });
  my $rs = $schema-&gt;resultset('CD')-&gt;search(undef, { cache_for =&gt; 300 });
  my @cds = $rs-&gt;all; # fills cache
  $rs = $schema-&gt;resultset('CD')-&gt;search(undef, { cache_for =&gt; 300 });
    # refresh resultset
  @cds = $rs-&gt;all; # uses cache, no SQL run
  $rs-&gt;cursor-&gt;clear_cache; # deletes data from cache
  @cds = $rs-&gt;all; # refills cache</code></pre><h2>AUTHOR</h2>
<p>Matt S Trout &lt;mst@shadowcat.co.uk&gt; http://www.shadowcat.co.uk/</p>
<p>Initial development sponsored by and (c) Takkle, Inc. 2007</p> <h2>LICENSE</h2>
<p>This library is free software under the same license as perl itself</p>
