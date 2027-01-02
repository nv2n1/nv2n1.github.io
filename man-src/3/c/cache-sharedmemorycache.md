---
title: "Cache::SharedMemoryCache(3)"
name: "cache-sharedmemorycache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sharedmemorycache/"
description: "Cache::SharedMemoryCache – extends the MemoryCache."
---

<p>Cache::SharedMemoryCache -- extends the MemoryCache.</p> <h2>DESCRIPTION</h2>
<p>The SharedMemoryCache extends the MemoryCache class and binds the data store to shared memory so that separate process can use the same cache.</p>
<p>The official recommendation is now to use FileCache instead of SharedMemoryCache. The reasons for this include:</p>
<p>1) FileCache provides equal or better performance in all cases that we've been able to test. This is due to all modern OS's ability to buffer and cache file system accesses very well.</p>
<p>2) FileCache has no real limits on cached object size or the number of cached objects, whereas the SharedMemoryCache has limits, and rather low ones at that.</p>
<p>3) FileCache works well on every OS, whereas the SharedMemoryCache works only on systems that support IPC::ShareLite. And IPC::ShareLite is an impressive effort -- but think about how hard it is to get shared memory working properly on *one* system. Now imagine writing a wrapper around shared memory for many operating systems.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SharedMemoryCache;
  my %cache_options_= ( 'namespace' =&gt; 'MyNamespace',
                        'default_expires_in' =&gt; 600 );
  my $shared_memory_cache = 
    new Cache::SharedMemoryCache( \%cache_options ) or
      croak( "Couldn't instantiate SharedMemoryCache" );</code></pre><h2>METHODS</h2>
<p>See Cache::Cache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache for the standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache for the default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::MemoryCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
