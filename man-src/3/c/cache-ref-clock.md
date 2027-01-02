---
title: "Cache::Ref::CLOCK(3)"
name: "cache-ref-clock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-clock/"
description: "Cache::Ref::CLOCK – CLOCK cache replacement algorithm"
---

<p>Cache::Ref::CLOCK – CLOCK cache replacement algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::CLOCK-&gt;new(
        size =&gt; $n,
        k    =&gt; $k,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This algorithm is provides a second chance FIFO cache expiry policy using a circular buffer.</p>
<p>It is a very well accepted page replacement algorithm, but largely for reasons which are irrelevant in this context (cache hits don't need to be serialized in a multiprocessing context as they only require an idempotent operation (setting a bit to 1)).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>size</dt> 
<dd>The size of the live entries.</dd> 
<dt>k</dt> 
<dd>This is the initial value given to all hit entries. <p>As the hand moves through the circular buffer it decrements the counters.</p> <p>The default is 1, providing semantics similar to a second chance FIFO cache.</p> <p>Larger values of &quot;k&quot; model LRU more accurately.</p> <p>This is pretty silly though, as Cache::Ref::LRU is probably way more efficient for any &quot;k&quot; bigger than 1.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
