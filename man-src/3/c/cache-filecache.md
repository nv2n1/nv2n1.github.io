---
title: "Cache::FileCache(3)"
name: "cache-filecache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-filecache/"
description: "Cache::FileCache – implements the Cache interface."
---

<p>Cache::FileCache -- implements the Cache interface.</p> <h2>DESCRIPTION</h2>
<p>The FileCache class implements the Cache interface. This cache stores data in the filesystem so that it can be shared between processes.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::FileCache;
  my $cache = new Cache::FileCache( { 'namespace' =&gt; 'MyNamespace',
                                      'default_expires_in' =&gt; 600 } );
  See Cache::Cache for the usage synopsis.</code></pre><h2>METHODS</h2>
<p>See Cache::Cache for the API documentation.</p>
<dl> 
<dt><b>Clear( [$cache_root] )</b></dt> 
<dd>See Cache::Cache, with the optional <i></i><i>$cache_root</i><i></i> parameter.</dd> 
<dt><b>Purge( [$cache_root] )</b></dt> 
<dd>See Cache::Cache, with the optional <i></i><i>$cache_root</i><i></i> parameter.</dd> 
<dt><b>Size( [$cache_root] )</b></dt> 
<dd>See Cache::Cache, with the optional <i></i><i>$cache_root</i><i></i> parameter.</dd>
</dl> <h2>OPTIONS</h2>
<p>See Cache::Cache for standard options. Additionally, options are set by passing in a reference to a hash containing any of the following keys:</p>
<dl> 
<dt><i>cache_root</i></dt> 
<dd>The location in the filesystem that will hold the root of the cache. Defaults to the 'FileCache' under the OS default temp directory ( often '/tmp' on UNIXes ) unless explicitly set.</dd> 
<dt><i>cache_depth</i></dt> 
<dd>The number of subdirectories deep to cache object item. This should be large enough that no cache directory has more than a few hundred objects. Defaults to 3 unless explicitly set.</dd> 
<dt><i>directory_umask</i></dt> 
<dd>The directories in the cache on the filesystem should be globally writable to allow for multiple users. While this is a potential security concern, the actual cache entries are written with the user's umask, thus reducing the risk of cache poisoning. If you desire it to only be user writable, set the 'directory_umask' option to '077' or similar. Defaults to '000' unless explicitly set.</dd>
</dl> <h2>PROPERTIES</h2>
<p>See Cache::Cache for default properties.</p>
<dl> 
<dt><b>(get|set)_cache_root</b></dt> 
<dd>See the definition above for the option <i>cache_root</i></dd> 
<dt><b>(get|set)_cache_depth</b></dt> 
<dd>See the definition above for the option <i>cache_depth</i></dd> 
<dt><b>(get|set)_directory_umask</b></dt> 
<dd>See the definition above for the option <i>directory_umask</i></dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
