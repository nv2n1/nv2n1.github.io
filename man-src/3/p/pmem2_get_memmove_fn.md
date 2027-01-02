---
title: "pmem2_get_memmove_fn(3)"
name: "pmem2_get_memmove_fn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_get_memmove_fn/"
description: "pmem2_get_memmove_fn(), pmem2_get_memset_fn(), pmem2_get_memcpy_fn() – get a function that provides optimized copying to persistent memory"
---

<p><b>pmem2_get_memmove_fn</b>(), <b>pmem2_get_memset_fn</b>(), <b>pmem2_get_memcpy_fn</b>() - get a function that provides optimized copying to persistent memory</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
typedef void *(*pmem2_memmove_fn)(void *pmemdest, const void *src, size_t len,
        unsigned flags);
typedef void *(*pmem2_memcpy_fn)(void *pmemdest, const void *src, size_t len,
        unsigned flags);
typedef void *(*pmem2_memset_fn)(void *pmemdest, int c, size_t len,
        unsigned flags);
struct pmem2_map;
pmem2_memmove_fn pmem2_get_memmove_fn(struct pmem2_map *map);
pmem2_memset_fn pmem2_get_memset_fn(struct pmem2_map *map);
pmem2_memcpy_fn pmem2_get_memcpy_fn(struct pmem2_map *map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_get_memmove_fn</b>(), <b>pmem2_get_memset_fn</b>(), <b>pmem2_get_memcpy_fn</b>() functions return a pointer to a function responsible for efficient storing and flushing of data for mapping <i>map</i>.</p>
<p><b>pmem2_memmove_fn</b>(), <b>pmem2_memset_fn</b>() and <b>pmem2_memcpy_fn</b>() functions provide the same memory copying functionalities as their namesakes <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) and <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), and ensure that the result has been flushed to persistence before returning (unless <b>PMEM2_F_MEM_NOFLUSH</b> flag was used).</p>
<p>For example, the following code:</p>
<dl> 
 
<dd> <pre>        memmove(dest, src, len);
        pmem2_persist_fn persist_fn = pmem2_get_persist_fn(map);
        persist_fn(dest, len);
    </pre> </dd>
</dl>
<p>is functionally equivalent to:</p>
<dl> 
 
<dd> <pre>        pmem2_memmove_fn memmove_fn = pmem2_get_memmove_fn(map);
        memmove_fn(dest, src, len, 0);
    </pre> </dd>
</dl>
<p>Unlike libc implementation, <b>libpmem2</b> functions guarantee that if destination buffer address and length are 8 byte aligned then all stores will be performed using at least 8 byte store instructions. This means that a series of 8 byte stores followed by <i>persist_fn</i> can be safely replaced by a single <i>memmove_fn</i> call.</p>
<p>The <i>flags</i> argument of all of the above functions has the same meaning. It can be 0 or a bitwise OR of one or more of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_NODRAIN</b> - modifies the behavior to skip the final <i>pmem2_drain_fn</i> step. This allows applications to optimize cases where several ranges are being copied to persistent memory, followed by a single call to <i>pmem2_drain_fn</i>. The following example illustrates how this flag might be used to avoid multiple calls to <i>pmem2_drain_fn</i> when copying several ranges of memory to pmem:</dd> 
 
<dd> <pre>pmem2_memcpy_fn memcpy_fn = pmem2_get_memcpy_fn(map);
pmem2_drain_fn drain_fn = pmem2_get_drain_fn(map);
/* ... write several ranges to pmem ... */
memcpy_fn(pmemdest1, src1, len1, PMEM2_F_MEM_NODRAIN);
memcpy_fn(pmemdest2, src2, len2, PMEM2_F_MEM_NODRAIN);
/* ... */
/* wait for any pmem stores to drain from HW buffers */
drain_fn();
    </pre> </dd> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_NOFLUSH</b> - Don’t flush anything. This implies <b>PMEM2_F_MEM_NODRAIN</b>. Using this flag only makes sense when it’s followed by any function that flushes data.</dd>
</dl>
<p>The remaining flags say <i>how</i> the operation should be done, and are merely hints.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_NONTEMPORAL</b> - Use non-temporal instructions. This flag is mutually exclusive with <b>PMEM2_F_MEM_TEMPORAL</b>. On x86_64 this flag is mutually exclusive with <b>PMEM2_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_TEMPORAL</b> - Use temporal instructions. This flag is mutually exclusive with <b>PMEM2_F_MEM_NONTEMPORAL</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_WC</b> - Use write combining mode. This flag is mutually exclusive with <b>PMEM2_F_MEM_WB</b>. On x86_64 this flag is mutually exclusive with <b>PMEM2_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_F_MEM_WB</b> - Use write back mode. This flag is mutually exclusive with <b>PMEM2_F_MEM_WC</b>. On x86_64 this is an alias for <b>PMEM2_F_MEM_TEMPORAL</b>.</dd>
</dl>
<p>Using an invalid combination of flags has undefined behavior.</p>
<p>Without any of the above flags <b>libpmem2</b> will try to guess the best strategy based on the data size. See <b>PMEM_MOVNT_THRESHOLD</b> description in <b>libpmem2</b>(7) for details.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_get_memmove_fn</b>(), <b>pmem2_get_memset_fn</b>(), <b>pmem2_get_memcpy_fn</b>() functions never return NULL.</p>
<p>They return the same function for the same mapping.</p>
<p>This means that it’s safe to cache their return values. However, these functions are very cheap (because their return values are precomputed), so caching may not be necessary.</p>
<p>If two (or more) mappings share the same <i>pmem2_memmove_fn</i>, <i>pmem2_memset_fn</i>, <i>pmem2_memcpy_fn</i> and they are adjacent to each other, it is safe to call these functions for a range spanning those mappings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>pmem2_get_drain_fn</b>(3), <b>pmem2_get_memcpy_fn</b>(3), <b>pmem2_get_memset_fn</b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_get_persist_fn</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
