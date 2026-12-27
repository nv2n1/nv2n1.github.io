---
title: "DBI::Util::CacheMemory(3)"
name: "dbi-util-cachememory"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-util-cachememory/"
description: "DBI::Util::CacheMemory – a very fast but very minimal subset of Cache::Memory"
---

<p>DBI::Util::CacheMemory – a very fast but very minimal subset of Cache::Memory</p> <h2>DESCRIPTION</h2>
<p>Like Cache::Memory (part of the Cache distribution) but doesn't support any fancy features.</p>
<p>This module aims to be a very fast compatible strict sub-set for simple cases, such as basic client-side caching for DBD::Gofer.</p>
<p>Like Cache::Memory, and other caches in the Cache and Cache::Cache distributions, the data will remain in the cache until cleared, it expires, or the process dies. The cache object simply going out of scope will <i>not</i> destroy the data.</p> <h2>METHODS WITH CHANGES</h2> <h3>new</h3>
<p>All options except &quot;namespace&quot; are ignored.</p> <h3>set</h3>
<p>Doesn't support expiry.</p> <h3>purge</h3>
<p>Same as <b>clear()</b> - deletes everything in the namespace.</p> <h2>METHODS WITHOUT CHANGES</h2>
<dl> 
<dt>clear</dt> 
 
<dt>count</dt> 
 
<dt>exists</dt> 
 
<dt>remove</dt> 

</dl> <h2>UNSUPPORTED METHODS</h2>
<p>If it's not listed above, it's not supported.</p>
