---
title: "Cache::Ref::GCLOCK(3)"
name: "cache-ref-gclock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-gclock/"
description: "Cache::Ref::GCLOCK – GCLOCK cache replacement algorithm"
---

<p>Cache::Ref::GCLOCK – GCLOCK cache replacement algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::GCLOCK-&gt;new(
        size =&gt; $n,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This algorithm is related to Cache::Ref::CLOCK but instead of starting all cache hits from &quot;k&quot;, a counter is increased on every hit.</p>
<p>This provides behavior which models an LFU expiry policy (without taking into account the full keyspace).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>size</dt> 
<dd>The size of the live entries.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
