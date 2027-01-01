---
title: "pmem_memmove_nodrain(3)"
name: "pmem_memmove_nodrain"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem_memmove_nodrain/"
description: "pmem_memmove_nodrain – functions that provide optimized copying to persistent memory"
---

<p><b>pmem_memmove</b>(), <b>pmem_memcpy</b>(), <b>pmem_memset</b>(), <b>pmem_memmove_persist</b>(), <b>pmem_memcpy_persist</b>(), <b>pmem_memset_persist</b>(), <b>pmem_memmove_nodrain</b>(), <b>pmem_memcpy_nodrain</b>(), <b>pmem_memset_nodrain</b>() - functions that provide optimized copying to persistent memory</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem.h&gt;
void *pmem_memmove(void *pmemdest, const void *src, size_t len, unsigned flags);
void *pmem_memcpy(void *pmemdest, const void *src, size_t len, unsigned flags);
void *pmem_memset(void *pmemdest, int c, size_t len, unsigned flags);
void *pmem_memmove_persist(void *pmemdest, const void *src, size_t len);
void *pmem_memcpy_persist(void *pmemdest, const void *src, size_t len);
void *pmem_memset_persist(void *pmemdest, int c, size_t len);
void *pmem_memmove_nodrain(void *pmemdest, const void *src, size_t len);
void *pmem_memcpy_nodrain(void *pmemdest, const void *src, size_t len);
void *pmem_memset_nodrain(void *pmemdest, int c, size_t len);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>pmem_memmove</b>(), <b>pmem_memcpy</b>() and <b>pmem_memset</b>() functions provide the same memory copying as their namesakes <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) and <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), and ensure that the result has been flushed to persistence before returning (unless <b>PMEM_F_MEM_NOFLUSH</b> flag was used).</p>
<p>For example, the following code is functionally equivalent to <b>pmem_memmove</b>() (with flags equal to 0):</p>
<dl> 
 
<dd> <pre>    memmove(dest, src, len);
    pmem_persist(dest, len);
    </pre> </dd>
</dl>
<p>Calling <b>pmem_memmove</b>() may out-perform the above code, because <b>libpmem</b>(7) implementation may take advantage of the fact that <i>pmemdest</i> is persistent memory and use instructions such as <i>non-temporal</i> stores to avoid the need to flush processor caches.</p> <p>WARNING: Using these functions where <b>pmem_is_pmem</b>(3) returns false may not do anything useful. Use libc functions in that case.</p> <p>Unlike libc implementation, <b>libpmem</b> functions guarantee that if destination buffer address and length are 8 byte aligned then all stores will be performed using at least 8 byte store instructions. This means that a series of 8 byte stores followed by <b>pmem_persist</b>(3) can be safely replaced by a single call to one of the above functions.</p>
<p>The <i>flags</i> argument of all of the above functions has the same meaning. It can be 0 or a bitwise OR of one or more of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_NODRAIN</b> - modifies the behavior to skip the final <b>pmem_drain</b>() step. This allows applications to optimize cases where several ranges are being copied to persistent memory, followed by a single call to <b>pmem_drain</b>(). The following example illustrates how this flag might be used to avoid multiple calls to <b>pmem_drain</b>() when copying several ranges of memory to pmem:</dd> 
 
<dd> <pre>/* ... write several ranges to pmem ... */
pmem_memcpy(pmemdest1, src1, len1, PMEM_F_MEM_NODRAIN);
pmem_memcpy(pmemdest2, src2, len2, PMEM_F_MEM_NODRAIN);
/* ... */
/* wait for any pmem stores to drain from HW buffers */
pmem_drain();
    </pre> </dd> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_NOFLUSH</b> - Don’t flush anything. This implies <b>PMEM_F_MEM_NODRAIN</b>. Using this flag only makes sense when it’s followed by any function that flushes data.</dd>
</dl>
<p>The remaining flags say <i>how</i> the operation should be done, and are merely hints.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_NONTEMPORAL</b> - Use non-temporal instructions. This flag is mutually exclusive with <b>PMEM_F_MEM_TEMPORAL</b>. On x86_64 this flag is mutually exclusive with <b>PMEM_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_TEMPORAL</b> - Use temporal instructions. This flag is mutually exclusive with <b>PMEM_F_MEM_NONTEMPORAL</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_WC</b> - Use write combining mode. This flag is mutually exclusive with <b>PMEM_F_MEM_WB</b>. On x86_64 this flag is mutually exclusive with <b>PMEM_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEM_F_MEM_WB</b> - Use write back mode. This flag is mutually exclusive with <b>PMEM_F_MEM_WC</b>. On x86_64 this is an alias for <b>PMEM_F_MEM_TEMPORAL</b>.</dd>
</dl>
<p>Using an invalid combination of flags has undefined behavior.</p>
<p>Without any of the above flags <b>libpmem</b> will try to guess the best strategy based on size. See <b>PMEM_MOVNT_THRESHOLD</b> description in <b>libpmem</b>(7) for details.</p>
<p><b>pmem_memmove_persist</b>() is an alias for <b>pmem_memmove</b>() with flags equal to 0.</p>
<p><b>pmem_memcpy_persist</b>() is an alias for <b>pmem_memcpy</b>() with flags equal to 0.</p>
<p><b>pmem_memset_persist</b>() is an alias for <b>pmem_memset</b>() with flags equal to 0.</p>
<p><b>pmem_memmove_nodrain</b>() is an alias for <b>pmem_memmove</b>() with flags equal to <b>PMEM_F_MEM_NODRAIN</b>.</p>
<p><b>pmem_memcpy_nodrain</b>() is an alias for <b>pmem_memcpy</b>() with flags equal to <b>PMEM_F_MEM_NODRAIN</b>.</p>
<p><b>pmem_memset_nodrain</b>() is an alias for <b>pmem_memset</b>() with flags equal to <b>PMEM_F_MEM_NODRAIN</b>.</p> <h2>RETURN VALUE</h2>
<p>All of the above functions return address of the destination buffer.</p> <h2>CAVEATS</h2>
<p>After calling any of the functions with <b>PMEM_F_MEM_NODRAIN</b> flag you should not expect memory to be visible to other threads before calling <b>pmem_drain</b>(3) or any of the <i>_persist</i> functions. This is because on x86_64 those functions may use non-temporal store instructions, which are weakly ordered. See “Intel 64 and IA-32 Architectures Software Developer’s Manual”, Volume 1, “Caching of Temporal vs. Non-Temporal Data” section for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>libpmem</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
