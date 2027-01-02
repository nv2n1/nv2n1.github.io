---
title: "Cache::NullCache(3)"
name: "cache-nullcache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-nullcache/"
description: "Cache::NullCache – implements the Cache interface."
---

<p>Cache::NullCache -- implements the Cache interface.</p> <h2>DESCRIPTION</h2>
<p>The NullCache class implements the Cache::Cache interface, but does not actually persist data. This is useful when developing and debugging a system and you wish to easily turn off caching. As a result, all calls to get and get_object will return undef.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::NullCache;
  my $cache = new Cache::NullCache( );
  See Cache::Cache for the usage synopsis.</code></pre><h2>METHODS</h2>
<p>See Cache::Cache for the API documentation.</p> <h2>OPTIONS</h2>
<p>See Cache::Cache for standard options.</p> <h2>PROPERTIES</h2>
<p>See Cache::Cache for default properties.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Original author: Jay Sachs</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001 Jay Sachs, 2002 DeWitt Clinton</p>
