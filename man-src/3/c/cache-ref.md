---
title: "Cache::Ref(3)"
name: "cache-ref"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref/"
description: "Cache::Ref – Memory only cache of live references"
---

<p>Cache::Ref – Memory only cache of live references</p> <h2>SYNOPSIS</h2>
<pre><code>    # this class is just a base class and a documentation start point
    # just use the various algorithms directly
    use Cache::Ref::CART;
    my $cache = Cache::Ref::CART-&gt;new( size =&gt; 1024 );
    # add a cache value or set an existing key to a new value
    $cache-&gt;set(foo =&gt; $some_object);
    # get a value
    $cache-&gt;get("foo"); # also takes a list of keys
    # remove a key before it has normally expired
    $cache-&gt;remove("foo");
    # remove all cached data
    $cache-&gt;clear;
    # 'hit' is like 'get' without the overhead of obtaining the value
    # it's useful for keeping values from expiring when you already have
    # the values
    $cache-&gt;hit("foo"); # also takes a list of keys</code></pre><h2>DESCRIPTION</h2>
<p>Unlike CHI which attempts to address the problem of caching things persistently, this module implements in memory caching, designed primarily for <b>shared references</b> in memory.</p>
<p>This collection of classes implements a number of semi related algorithms.</p> <h2>METHODS</h2>
<dl> 
<dt>get @keys</dt> 
<dd>Fetch entries from the cache.</dd> 
<dt>hit @keys</dt> 
<dd>Promote @keys in the cache. <p>Same effect as &quot;get&quot; except it doesn't actually return anything.</p> </dd> 
<dt>set $key =&gt; $value</dt> 
<dd>Adds an entry to the cache.</dd> 
<dt>compute $key, sub { ...; return $value }</dt> 
<dd>Calls &quot;get&quot; with $key. If there's a hit the value is returned. Otherwise the code block is executed to compute the value, and the result is stored in the cache using &quot;set&quot;.</dd> 
<dt>remove @keys</dt> 
<dd>Remove specific entries from the cache.</dd> 
<dt>expire $x</dt> 
<dd>Remove $x many entries from the cache. Hopefully the entries removed are the most useless ones. <p>$x defaults to 1.</p> </dd> 
<dt>clear</dt> 
<dd>Empty the cache.</dd>
</dl> <h2>ALGORITHMS</h2> <h3>FIFO</h3>
<p>This is a simple FIFO queue where a &quot;set&quot; places the element on the head of a queue, and if the size is too big an element will be discarded from the tail of the queue.</p>
<p>Cache::Bounded provides similar behavior, but flushing happens periodically and in bigger numbers. Therefore, performance will be better on very high cache usage, when hits don't matter that much.</p>
<p>This implementation has the lowest memory overhead, due to the simplicity of its data structures (just a hash and an array).</p>
<p>Its expiry policy is appropriate for when the data set has a high locality of reference, and random access is generally confined to neighbors, as a part of some larger scan.</p>
<p>For truly random access cache hit rates will suffer.</p>
<p>Long term utility of cache entries is not considered at all, so scans will poison the cache.</p>
<p>This is the only algorithm for which &quot;get&quot; (and &quot;hit&quot;) has no side effects.</p> <h3>LRU</h3>
<p>This implementation uses an LRU list of entries (two implementations are provided for trading off memory for speed).</p>
<p>Long term utility of cache entries is not considered at all, so scans will poison the cache.</p>
<p><i>Cache::Ref::Util::LRU::List</i></p>
<p>Uses a doubly linked list to perform MRU propagation.</p>
<p>Faster than Array.</p>
<p>Cache hits and LRU removal is O(1).</p>
<p><i>Cache::Ref::Util::LRU::Array</i></p>
<p>Generally slower for a cache size bigger than about 10 elements, but uses less memory due to the compact layout.</p>
<p>Cache hits are O(cache size). LRU removal is O(1).</p> <h3>CLOCK</h3>
<p>This is an implementation of second chance FIFO, using a circular buffer.</p>
<p>Second chance FIFO is a very simple approximation of LRU. The CLOCK algorithm has its origins in Multics' virtual memory paging implementation.</p>
<p>It's slightly more general purpose than FIFO when dealing with random access.</p>
<p>Long term utility of cache entries is not considered at all, so scans will poison the cache.</p>
<p>Using values of &quot;k&quot; bigger than 1 (the default), more accurate approximations of LRU can be made, at the cost of more complicated expiry.</p> <h3>GCLOCK</h3>
<p>Tries to approximate LFU instead of LRU.</p>
<p>Cache hits increment a counter by one, instead of resetting it to the constant &quot;k&quot;.</p>
<p>Cache replacement decays existing counters just like CLOCK.</p> <h3>CAR</h3>
<p>CLOCK with Adaptive Removal.</p>
<p>A self tuning cache that varies between approximations of LRU and LFU expiry.</p>
<p>Has the highest memory overhead of all the implementations due to the extent of the metadata it maintains.</p>
<p>However, this overhead is still small for when sizeable objects are involved.</p>
<p>Resistent to cache poisoning when scanning.</p> <h3>CART</h3>
<p>CAR with temporal filtering.</p>
<p>Like CAR but does not promote a cache entry to the long term usefulness set due to frequent successive access.</p>
<p>This is probably the most general purpose algorithm.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CHI</dt> 
<dd>Appropriate for persistent caching of data with complex expiry.</dd> 
<dt>Cache::Cascade</dt> 
<dd>Can be used to layer Cache::Ref over other caches (e.g. CHI).</dd> 
<dt>Cache::Bounded</dt> 
<dd>A simpler implementation with similar goals (memory only caching), designed for when cache misses are not very high cost, so cache hits have an extremely low overhead and the policy is very simplistic.</dd> 
<dt>Cache::Weak</dt> 
<dd>Caches shared references for as long as there is some other reference to those objects.</dd> 
<dt>Cache::Profile</dt> 
<dd>Designed to help choose an appropriate cache layer.</dd> 
<dt>Algorithm information</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Cache_algorithms&gt; <p>&lt;http://en.wikipedia.org/wiki/Page_replacement_algorithm&gt;</p> <p>&lt;http://www.almaden.ibm.com/cs/people/dmodha/clockfast.pdf&gt;</p> </dd>
</dl> <h2>VERSION CONTROL</h2>
<p>&lt;http://github.com/nothingmuch/Cache-Ref&gt;</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
