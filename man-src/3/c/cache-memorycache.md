---
title: "Cache::MemoryCache(3)"
name: "cache-memorycache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-memorycache/"
description: "Cache::MemoryCache – implements the Cache interface."
---

<p>Cache::MemoryCache -- implements the Cache interface.</p> <h2>DESCRIPTION</h2>
<p>The MemoryCache class implements the Cache interface. This cache stores data on a per-process basis. This is the fastest of the cache implementations, but data can not be shared between processes with the MemoryCache. However, the data will remain in the cache until cleared, it expires, or the process dies. The cache object simply going out of scope will not destroy the data.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::MemoryCache;
  my $cache = new Cache::MemoryCache( { 'namespace' =&gt; 'MyNamespace',
                                        'default_expires_in' =&gt; 600 } );
  See Cache::Cache for the usage synopsis.</code></pre><h2>METHODS</h2>
<p>See Cache::Cache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache for standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache for default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
