---
title: "Cache::Ref::CART(3)"
name: "cache-ref-cart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-cart/"
description: "Cache::Ref::CART – CAR with temporal filtering"
---

<p>Cache::Ref::CART – CAR with temporal filtering</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::CART-&gt;new(
        size =&gt; $n,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This algorithm is an extension to Cache::Ref::CAR that has temporal filtering on the upgrading from MRU to MFU pool.</p>
<p>This means that two subsequent accesses to the same key do not automatically make it viable for long term caching, to get upgraded to MFU status a key must be expired but known in the history.</p>
<p>This is probably the most general purpose caching algorithm.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>size</dt> 
<dd>The size of the live entries. <p>Note that the cache also remembers this many expired keys, and keeps some metadata about those keys, so for memory usage the overhead is probably around double what Cache::Ref::LRU requires.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
