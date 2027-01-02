---
title: "CHI::Driver::Memory(3)"
name: "chi-driver-memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-memory/"
description: "CHI::Driver::Memory – In-process memory based cache"
---

<p>CHI::Driver::Memory – In-process memory based cache</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $hash = {};
    my $cache = CHI-&gt;new( driver =&gt; 'Memory', datastore =&gt; $hash );
    my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 1 );
    my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 0 );</code></pre><h2>DESCRIPTION</h2>
<p>This cache driver stores data on a per-process basis. This is the fastest of the cache implementations, but data can not be shared between processes. Data will remain in the cache until cleared, expired, or the process dies.</p>
<p>To maintain the same semantics as other caches, references to data structures are deep-copied on set and get. Thus, modifications to the original data structure will not affect the data structure stored in the cache, and vice versa. See CHI::Driver::RawMemory for a faster memory cache that sacrifices this behavior.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<p>When using this driver, the following options can be passed to CHI-&gt;<b>new()</b> in addition to the CHI. One of <i>datastore</i> or <i>global</i> must be specified, or else a warning (possibly an error eventually) will be thrown.</p>
<dl> 
<dt>datastore [HASHREF]</dt> 
<dd>A reference to a hash to be used for storage. Within the hash, each namespace is used as a key to a second-level hash. This hash may be passed to multiple CHI::Driver::Memory constructors.</dd> 
<dt>global [BOOL]</dt> 
<dd>Use a standard global datastore. Multiple caches created with this set to true will see the same data. Before 0.21, this was the default behavior; now it must be specified explicitly (to avoid accidentally sharing the same datastore in unrelated code). <p>If this is set to false then datastore will be set to a new reference to a hash.</p> </dd>
</dl> <h2>DISCARD POLICY</h2>
<p>For size aware caches, this driver implements an 'LRU' policy, which discards the least recently used items first. This is the default policy.</p> <h2>SEE ALSO</h2>
<p>CHI::Driver::RawMemory, CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
