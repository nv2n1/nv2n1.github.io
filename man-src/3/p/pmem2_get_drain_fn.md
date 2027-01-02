---
title: "pmem2_get_drain_fn(3)"
name: "pmem2_get_drain_fn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_get_drain_fn/"
description: "pmem2_get_drain_fn() – get a drain function"
---

<p><b>pmem2_get_drain_fn</b>() - get a drain function</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
typedef void (*pmem2_drain_fn)(void);
struct pmem2_map;
pmem2_drain_fn pmem2_get_drain_fn(struct pmem2_map *map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_get_drain_fn</b>() function returns a pointer to a function responsible for efficiently draining flushes (see <b>pmem2_get_flush_fn</b>(3)) in the range owned by <i>map</i>. Draining, in this context, means making sure that the flushes before this operation won’t be reordered after it. While it is not strictly true, draining can be thought of as waiting for previous flushes to complete.</p>
<p>If two (or more) mappings share the same drain function, it is safe to call this function once for all flushes belonging to those mappings.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_get_drain_fn</b>() function never returns NULL.</p>
<p>The <b>pmem2_get_drain_fn</b>() for the same <i>map</i> always returns the same function. This means that it’s safe to cache its return value. However, this function is very cheap (because it returns a precomputed value), so caching may not be necessary.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_get_flush_fn</b>(3), <b>pmem2_get_persist_fn</b>(3), <b>pmem2_map_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
