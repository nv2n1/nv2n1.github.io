---
title: "Cache::SizeAwareMemoryCache(3)"
name: "cache-sizeawarememorycache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sizeawarememorycache/"
description: "Cache::SizeAwareMemoryCache – extends Cache::MemoryCache"
---

<p>Cache::SizeAwareMemoryCache -- extends Cache::MemoryCache</p> <h2>DESCRIPTION</h2>
<p>The SizeAwareMemoryCache class adds the ability to dynamically limit the size (in bytes) of a memory based cache. This class also implements the SizeAwareCache interface, providing the 'max_size' option and the 'limit_size( $size )' method.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SizeAwareMemoryCache;
  my $cache = 
    new Cache::SizeAwareMemoryCache( { 'namespace' =&gt; 'MyNamespace',
                                       'default_expires_in' =&gt; 600,
                                       'max_size' =&gt; 10000 } );</code></pre><h2>METHODS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::SizeAwareCache, Cache::MemoryCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
