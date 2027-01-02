---
title: "Cache::CacheSizer(3)"
name: "cache-cachesizer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-cachesizer/"
description: "Cache::CacheSizer – component object for managing the size of caches"
---

<p>Cache::CacheSizer -- component object for managing the size of caches</p> <h2>DESCRIPTION</h2>
<p>The CacheSizer class is used internally in SizeAware caches such as SizeAwareFileCache to encapsulate the logic of limiting cache size.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::CacheSizer;
  my $sizer = new Cache::CacheSizer( $cache, $max_size );
  $sizer-&gt;limit_size( $new_size );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( </b><b>$cache</b><b>, </b><b>$max_size</b><b> )</b></dt> 
<dd>Construct a new Cache::CacheSizer object for the cache <i></i><i>$cache</i><i></i> with a maximum size of <i></i><i>$max_size</i><i></i>.</dd> 
<dt><b>update_access_time( </b><b>$key</b><b> )</b></dt> 
<dd>Inform the cache that the object specified by <i></i><i>$key</i><i></i> has been accessed.</dd> 
<dt><b>limit_size( </b><b>$new_size</b><b> )</b></dt> 
<dd>Use the sizing algorithms to get the cache down under <i></i><i>$new_size</i><i></i> if possible.</dd>
</dl> <h2>PROPERTIES</h2>
<dl> 
<dt><b>get_max_size</b></dt> 
<dd>The desired size limit for the cache under control.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::CacheMetaData, Cache::SizeAwareCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
