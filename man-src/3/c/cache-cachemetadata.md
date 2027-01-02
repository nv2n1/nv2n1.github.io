---
title: "Cache::CacheMetaData(3)"
name: "cache-cachemetadata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-cachemetadata/"
description: "Cache::CacheMetaData – data about objects in the cache"
---

<p>Cache::CacheMetaData -- data about objects in the cache</p> <h2>DESCRIPTION</h2>
<p>The CacheMetaData object is used by size aware caches to keep track of the state of the cache and efficiently return information such as an objects size or an ordered list of identifiers to be removed when a cache size is being limited. End users will not normally use CacheMetaData directly.</p> <h2>SYNOPSIS</h2>
<pre><code> use Cache::CacheMetaData;
 my $cache_meta_data = new Cache::CacheMetaData( );
 foreach my $key ( $cache-&gt;get_keys( ) )
 {
    my $object = $cache-&gt;get_object( $key ) or
      next;
    $cache_meta_data-&gt;insert( $object );
  }
 my $current_size = $cache_meta_data-&gt;get_cache_size( );
 my @removal_list = $cache_meta_data-&gt;build_removal_list( );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( )</b></dt> 
<dd>Construct a new Cache::CacheMetaData object</dd> 
<dt><b>insert( </b><b>$object</b><b> )</b></dt> 
<dd>Inform the CacheMetaData about the object <i></i><i>$object</i><i></i> in the cache.</dd> 
<dt><b>remove( </b><b>$key</b><b> )</b></dt> 
<dd>Inform the CacheMetaData that the object specified by <i></i><i>$key</i><i></i> is no longer in the cache.</dd> 
<dt><b>build_removal_list( )</b></dt> 
<dd>Create a list of the keys in the cache, ordered as follows: <p>1) objects that expire now</p> <p>2) objects expiring at a particular time, with ties broken by the time at which they were least recently accessed</p> <p>3) objects that never expire, sub ordered by the time at which they were least recently accessed</p> <p>NOTE: This could be improved further by taking the size into account on accessed_at ties. However, this type of tie is unlikely in normal usage.</p> </dd> 
<dt><b>build_object_size( </b><b>$key</b><b> )</b></dt> 
<dd>Return the size of an object specified by <i></i><i>$key</i><i></i>.</dd>
</dl> <h2>PROPERTIES</h2>
<dl> 
<dt><b>get_cache_size</b></dt> 
<dd>The total size of the objects in the cache</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::CacheSizer, Cache::SizeAwareCache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
