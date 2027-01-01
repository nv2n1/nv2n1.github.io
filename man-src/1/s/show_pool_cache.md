---
title: "SHOW_POOL_CACHE(1)"
name: "show_pool_cache"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show_pool_cache/"
description: "SHOW_POOL_CACHE – displays cache storage statistics"
---

<p>SHOW_POOL_CACHE – displays cache storage statistics</p> <h2>SYNOPSIS</h2>
<pre><code>   SHOW POOL_CACHE
  </code></pre><h2>DESCRIPTION</h2>
<p><b>SHOW POOL_CACHE</b> displays in memory query cache statistics if in memory query cache is enabled. Here is an example session: See Table 28, “Items displayed in show pool_cache” for a description of each item.</p>
 <pre>    test=# \x
    \x
    Expanded display is on.
    test=# show pool_cache;
    show pool_cache;
    -[ RECORD 1 ]---------------+---------
    num_cache_hits              | 891703
    num_selects                 | 99995
    cache_hit_ratio             | 0.90
    num_hash_entries            | 131072
    used_hash_entries           | 99992
    num_cache_entries           | 99992
    used_cache_entries_size     | 12482600
    free_cache_entries_size     | 54626264
    fragment_cache_entries_size | 0
   </pre> 

<p><br/>
<b>Note</b>
</p><p>If the cache storage is memcached, values for all columns except num_cache_hits, num_selects and cache_hit_ratio show 0.</p>
 <p><b>Table 28. Items displayed in show pool_cache</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td>num_cache_hits</td> <td>The number of hits against the query cache.</td> </tr> <tr> <td>num_selects</td> <td>The number of SELECT that did not hit against the query cache.</td> </tr> <tr> <td>cache_hit_ratio</td> <td>The cache hit ratio. Calculated as num_cache_hits/(num_cache_hits+num_selects).</td> </tr> <tr> <td>num_hash_entries</td> <td>The number of entries in the hash table used to manage the cache. In order to manage large number of cache Pgpool-II uses the hash table. The number of hash entries is automatically adjusted to the nearest power of two greater than memqcache_max_num_cache. For example, 100,000, which is the default for memqcache_max_num_cache is adjusted to 131,072 (2 to the 17th power).</td> </tr> <tr> <td>used_hash_entries</td> <td>The number of used hash entries. If the value approaches num_hash_entries, it is recommended to increase num_hash_entries. Even if all the hash table entries are used, no error is raised. However, performance suffers because hash table entries and caches are reused to register new cache entries.</td> </tr> <tr> <td>num_cache_entries</td> <td>The number of cache entries already used. In the current implementation the number should be identical to used_hash_entries.</td> </tr> <tr> <td>free_cache_entries_size</td> <td>The size in bytes of the unused cache. As this value approaches 0, it removes the registered cache and registers a new cache, which does not cause an error, but reduces performance. Consider to increase memqcache_total_size.</td> </tr> <tr> <td>fragment_cache_entries_size</td> <td>The size in bytes of the fragmented cache. When a registered cache is evicted, the space becomes fragmented until the next time that block is reused. Pgpool-II writes cache in fixed-size 	blocks specified 	by memqcache_cache_block_size. When a 	registered cache is evicted, the space becomes fragmented 	until the next time that block is reused. fragment_cache_entries_size displays the 	total size of such fragmented regions.</td> </tr>
</table>
