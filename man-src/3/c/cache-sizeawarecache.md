---
title: "Cache::SizeAwareCache(3)"
name: "cache-sizeawarecache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sizeawarecache/"
description: "Cache::SizeAwareCache – extends the Cache interface."
---

<p>Cache::SizeAwareCache -- extends the Cache interface.</p> <h2>DESCRIPTION</h2>
<p>The SizeAwareCache interface is implemented by classes that support all of the Cache::Cache interface in addition to the limit_size and max_size features of a size aware cache.</p>
<p>The default cache size limiting algorithm works by removing cache objects in the following order until the desired limit is reached:</p>

<pre>  1) objects that have expired
  2) objects that are least recently accessed
  3) objects that expire next
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SizeAwareCache;
  use vars qw( @ISA );
  @ISA = qw( Cache::SizeAwareCache );</code></pre><h2>CONSTANTS</h2>
<p>Please see Cache::Cache for standard constants</p>
<dl> 
<dt><i></i><i>$NO_MAX_SIZE</i><i></i></dt> 
<dd>The cache has no size restrictions</dd>
</dl> <h2>METHODS</h2>
<p>Please see Cache::Cache for the standard methods</p>
<dl> 
<dt><b>limit_size( </b><b>$new_size</b><b> )</b></dt> 
<dd>Attempt to resize the cache such that the total disk usage is under the <i></i><i>$new_size</i><i></i> parameter. <i></i><i>$new_size</i><i></i> represents t size (in bytes) that the cache should be limited to. Note that this is only a one time adjustment. To maintain the cache size, consider using the <i>max_size</i> option, although it is considered very expensive, and can often be better achieved by periodically calling <i>limit_size</i>.</dd>
</dl> <h2>OPTIONS</h2>
<p>Please see Cache::Cache for the standard options</p>
<dl> 
<dt><i>max_size</i></dt> 
<dd>Sets the max_size property (size in bytes), which is described in detail below. Defaults to <i></i><i>$NO_MAX_SIZE</i><i></i>.</dd>
</dl> <h2>PROPERTIES</h2>
<p>Please see Cache::Cache for standard properties</p>
<dl> 
<dt><b>(get|set)_max_size</b></dt> 
<dd>If this property is set, then the cache will try not to exceed the max size value (in bytes) specified. NOTE: This causes the size of the cache to be checked on every set, and can be considered *very* expensive in some implementations. A good alternative approach is leave max_size as $NO_MAX_SIZE and to periodically limit the size of the cache by calling the limit_size( $size ) method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
