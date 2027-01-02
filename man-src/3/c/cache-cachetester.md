---
title: "Cache::CacheTester(3)"
name: "cache-cachetester"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-cachetester/"
description: "Cache::CacheTester – a class for regression testing caches"
---

<p>Cache::CacheTester -- a class for regression testing caches</p> <h2>DESCRIPTION</h2>
<p>The CacheTester is used to verify that a cache implementation honors its contract.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::MemoryCache;
  use Cache::CacheTester;
  my $cache = new Cache::MemoryCache( );
  my $cache_tester = new Cache::CacheTester( 1 );
  $cache_tester-&gt;test( $cache );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new( </b><b>$initial_count</b><b> )</b></dt> 
<dd>Construct a new CacheTester object, with the counter starting at <i></i><i>$initial_count</i><i></i>.</dd> 
<dt><b>test( )</b></dt> 
<dd>Run the tests.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache::Cache, Cache::BaseCacheTester</p> <h2>AUTHOR</h2>
<p>Original author: DeWitt Clinton &lt;dewitt@unto.net&gt;</p>
<p>Last author: $Author: dclinton $</p>
<p>Copyright (C) 2001-2003 DeWitt Clinton</p>
