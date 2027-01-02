---
title: "Cache::Ref::CAR::Base(3)"
name: "cache-ref-car-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-ref-car-base/"
description: "Cache::Ref::CAR::Base – base clase for CAR and CART"
---

<p>Cache::Ref::CAR::Base – base clase for CAR and CART</p> <h2>SYNOPSIS</h2>
<pre><code>    # see CAR or CART</code></pre><h2>DESCRIPTION</h2>
<p>This role provides the common functionality for Cache::Ref::CAR and Cache::Ref::CART.</p> <h2>METHODS</h2>
<dl> 
<dt>get @keys</dt> 
<dd>Fetch data from the cache</dd> 
<dt>set $key, $value</dt> 
<dd>Insert data to the cache</dd> 
<dt>remove @keys</dt> 
<dd>Remove entries from the cache. Not in the original CAR algorithm description.</dd> 
<dt>expire $x</dt> 
<dd>Removes $x elements from the cache (hopefully the most useless ones). The default value for $x is 1.</dd>
</dl>
<p># ex: set sw=4 et:</p> <h2>AUTHOR</h2>
<p>Yuval Kogman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
