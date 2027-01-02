---
title: "Cache::SizeAwareSharedMemoryCache(3)"
name: "cache-sizeawaresharedmemorycache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sizeawaresharedmemorycache/"
description: "Cache::SizeAwareSharedMemoryCache – extends Cache::SizeAwareMemoryCache"
---

<p>Cache::SizeAwareSharedMemoryCache -- extends Cache::SizeAwareMemoryCache</p> <h2>DESCRIPTION</h2>
<p>The SizeAwareSharedMemoryCache class adds the ability to dynamically limit the size (in bytes) of a shared memory based cache. This class also implements the SizeAwareCache interface, providing the 'max_size' option and the 'limit_size( $size )' method.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SizeAwareSharedMemoryCache;
  my $cache = 
    new Cache::SizeAwareSharedMemoryCache( { 'namespace' =&gt; 'MyNamespace',
                                             'default_expires_in' =&gt; 600,
                                             'max_size' =&gt; 10000 } );</code></pre><h2>METHODS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::SizeAwareCache, Cache::SharedMemoryCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
