---
title: "Cache::SizeAwareCacheTester(3)"
name: "cache-sizeawarecachetester"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-sizeawarecachetester/"
description: "Cache::SizeAwareCacheTester – a class for regression testing size aware caches"
---

<p>Cache::SizeAwareCacheTester -- a class for regression testing size aware caches</p> <h2>DESCRIPTION</h2>
<p>The SizeCacheTester is used to verify that a cache implementation honors its contract with respect to resizing capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::SizeAwareMemoryCache;
  use Cache::SizeAwareCacheTester;
  my $cache = new Cache::SizeAwareMemoryCache( );
  my $cache_tester = new Cache::SizeAwareCacheTester( 1 );
  $cache_tester-&gt;test( $cache );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( </b><b>$initial_count</b><b> )</b></dt> 
<dd>Construct a new SizeAwareCacheTester object, with the counter starting at <i></i><i>$initial_count</i><i></i>.</dd> 
<dt><b>test( )</b></dt> 
<dd>Run the tests.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::BaseCacheTester, Cache::CacheTester</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
