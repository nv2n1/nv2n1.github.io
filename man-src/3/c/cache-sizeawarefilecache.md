---
title: "Cache::SizeAwareFileCache(3)"
name: "cache-sizeawarefilecache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sizeawarefilecache/"
description: "Cache::SizeAwareFileCache – extends Cache::FileCache"
---

<p>Cache::SizeAwareFileCache -- extends Cache::FileCache</p> <h2>DESCRIPTION</h2>
<p>The SizeAwareFileCache class adds the ability to dynamically limit the size (in bytes) of a file system based cache. This class also implements the SizeAwareCache interface, providing the 'max_size' option and the 'limit_size( $size )' method.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SizeAwareFileCache;
  my $cache =
    new Cache::SizeAwareFileCache( { 'namespace' =&gt; 'MyNamespace',
                                     'default_expires_in' =&gt; 600,
                                     'max_size' =&gt; 10000 } );</code></pre><h2>METHODS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache and Cache::SizeAwareCache for the default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::SizeAwareCache, Cache::FileCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Also: Portions of this code are a rewrite of David Coppit's excellent extensions to the original File::Cache</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
