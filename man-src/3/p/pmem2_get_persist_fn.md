---
title: "pmem2_get_persist_fn(3)"
name: "pmem2_get_persist_fn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_get_persist_fn/"
description: "pmem2_get_persist_fn() – get a persist function"
---

<p><b>pmem2_get_persist_fn</b>() - get a persist function</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
typedef void (*pmem2_persist_fn)(const void *ptr, size_t size);
struct pmem2_map;
pmem2_persist_fn pmem2_get_persist_fn(struct pmem2_map *map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_get_persist_fn</b>() function returns a pointer to a function responsible for efficiently persisting data in the range owned by the <i>map</i>.</p>
<p>Persisting data using <i>pmem2_persist_fn</i> guarantees that the data is stored durably by the time it returns.</p>
<p>There are no alignment restrictions on the range described by <i>ptr</i> and <i>size</i>, but <i>pmem2_persist_fn</i> may expand the range as necessary to meet platform alignment requirements.</p>
<p>There is nothing atomic or transactional about <i>pmem2_persist_fn</i>. Any unwritten stores in the given range will be written, but some stores may have already been written by virtue of normal cache eviction/replacement policies. Correctly written code must not depend on stores waiting until <i>pmem2_persist_fn</i> is called to become persistent – they can become persistent at any time before <i>pmem2_persist_fn</i> is called.</p>
<p>If two (or more) mappings share the same <i>pmem2_persist_fn</i> and they are adjacent to each other, it is safe to call this function for a range spanning those mappings.</p>
<p>Internally <i>pmem2_persist_fn</i> performs two operations:</p>
<dl> 
<dt>•</dt> 
<dd>memory flush (<b>pmem2_get_flush_fn</b>(3)), which can be reordered by the CPU with other flushes</dd> 
<dt>•</dt> 
<dd>drain (<b>pmem2_get_drain_fn</b>(3)), which makes sure that the flushes before this operation won’t be reordered after it</dd>
</dl>
<p>So this code:</p>
<dl> 
 
<dd> <pre>pmem2_persist_fn persist_fn = pmem2_get_persist_fn(map);
persist_fn(addr, len);
    </pre> </dd>
</dl>
<p>is equivalent of:</p>
<dl> 
 
<dd> <pre>pmem2_flush_fn flush_fn = pmem2_get_flush_fn(map);
pmem2_drain_fn drain_fn = pmem2_get_drain_fn(map);
flush_fn(addr, len);
drain_fn();
    </pre> </dd>
</dl>
<p>Advanced applications may want to flush multiple discontiguous regions and perform the drain operation only once.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_get_persist_fn</b>() function never returns NULL.</p>
<p>The <b>pmem2_get_persist_fn</b>() for the same <i>map</i> always returns the same function. This means that it’s safe to cache its return value. However, this function is very cheap (because it returns a precomputed value), so caching may not be necessary.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_get_drain_fn</b>(3), <b>pmem2_get_flush_fn</b>(3), <b>pmem2_map_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
