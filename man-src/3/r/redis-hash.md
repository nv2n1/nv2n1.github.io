---
title: "Redis::Hash(3)"
name: "redis-hash"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redis-hash/"
description: "Redis::Hash – tie Perl hashes to Redis hashes"
---

<p>Redis::Hash – tie Perl hashes to Redis hashes</p> <h2>VERSION</h2>
<p>version 2.000</p> <h2>DESCRIPTION</h2>
<p>Ties a Perl hash to Redis. Note that it doesn't use Redis Hashes, but implements a fake hash using regular keys like &quot;prefix:KEY&quot;.</p>
<p>If no &quot;prefix&quot; is given, it will tie the entire Redis database as a hash.</p>
<p>Future versions will also allow you to use real Redis hash structures.</p> <h2>SYNOPSYS</h2>
<pre>    ## Create fake hash using keys like 'hash_prefix:KEY'
    tie %my_hash, 'Redis::Hash', 'hash_prefix', @Redis_new_parameters;
    ## Treat the entire Redis database as a hash
    tie %my_hash, 'Redis::Hash', undef, @Redis_new_parameters;
    $value = $my_hash{$key};
    $my_hash{$key} = $value;
    @keys   = keys %my_hash;
    @values = values %my_hash;
    %my_hash = reverse %my_hash;
    %my_hash = ();
</pre> <h2>AUTHORS</h2>
<ul> <li>Pedro Melo &lt;melo@cpan.org&gt;</li> <li>Damien Krotkine &lt;dams@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Pedro Melo, Damien Krotkine.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
