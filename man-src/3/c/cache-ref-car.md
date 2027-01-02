---
title: "Cache::Ref::CAR(3)"
name: "cache-ref-car"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-car/"
description: "Cache::Ref::CAR – CLOCK with Adaptive Replacement"
---

<p>Cache::Ref::CAR – CLOCK with Adaptive Replacement</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Cache::Ref::CAR-&gt;new(
        size =&gt; $n,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This algorithm is an implementation of http://www.almaden.ibm.com/cs/people/dmodha/clockfast.pdf.</p>
<p>See also Cache::Ref::CART which is probably more appropriate for random access work loads.</p>
<p>CAR balances between an MFU like policy and an MRU like policy, automatically tuning itself as the workload varies.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>size</dt> 
<dd>The size of the live entries. <p>Note that the cache also remembers this many expired keys, and keeps some metadata about those keys, so for memory usage the overhead is probably around double what Cache::Ref::LRU requires.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 174:</dt> 
<dd>alternative text 'http://www.almaden.ibm.com/cs/people/dmodha/clockfast.pdf' contains non-escaped | or /</dd>
</dl>
