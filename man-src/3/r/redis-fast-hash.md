---
title: "Redis::Fast::Hash(3)"
name: "redis-fast-hash"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-fast-hash/"
description: "Redis::Fast::Hash – Ties a Perl hash to Redis::Fast."
---

<pre>    Redis::Fast::Hash - tie Perl hashes to Redis hashes
</pre> <h2>SYNOPSYS</h2>
<pre>    ## Create fake hash using keys like 'hash_prefix:KEY'
    tie %my_hash, 'Redis::Fast::Hash', 'hash_prefix', @Redis_new_parameters;
    ## Treat the entire Redis database as a hash
    tie %my_hash, 'Redis::Fast::Hash', undef, @Redis_new_parameters;
    $value = $my_hash{$key};
    $my_hash{$key} = $value;
    @keys   = keys %my_hash;
    @values = values %my_hash;
    %my_hash = reverse %my_hash;
    %my_hash = ();
</pre> <h2>DESCRIPTION</h2>
<p>Ties a Perl hash to Redis::Fast. Note that it doesn't use Redis Hashes, but implements a fake hash using regular keys like &quot;prefix:KEY&quot;.</p>
<p>If no &quot;prefix&quot; is given, it will tie the entire Redis database as a hash.</p>
<p>Future versions will also allow you to use real Redis hash structures.</p>
