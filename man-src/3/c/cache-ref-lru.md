---
title: "Cache::Ref::LRU(3)"
name: "cache-ref-lru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-lru/"
description: "Cache::Ref::LRU – Least recently used expiry policy"
---

<p>Cache::Ref::LRU – Least recently used expiry policy</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::LRU-&gt;new(
        size =&gt; $n,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of the least recently used expiry policy.</p>
<p>It provides both an array and a doubly linked list based implementation. See Cache::Ref for a discussion.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>size</dt> 
<dd>The size of the live entries.</dd> 
<dt>lru_class</dt> 
<dd>The class of the LRU list implementation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
