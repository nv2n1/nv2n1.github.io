---
title: "pmemobj_f_mem_nontemporal(3)"
name: "pmemobj_f_mem_nontemporal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_f_mem_nontemporal/"
description: "pmemobj_f_mem_nontemporal – low-level memory manipulation functions"
---

<p><b>pmemobj_persist</b>(), <b>pmemobj_xpersist</b>(), <b>pmemobj_flush</b>(), <b>pmemobj_xflush</b>(), <b>pmemobj_drain</b>(), <b>pmemobj_memcpy</b>(), <b>pmemobj_memmove</b>(), <b>pmemobj_memset</b>(), <b>pmemobj_memcpy_persist</b>(), <b>pmemobj_memset_persist</b>() - low-level memory manipulation functions</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
void pmemobj_persist(PMEMobjpool *pop, const void *addr,
    size_t len);
void pmemobj_flush(PMEMobjpool *pop, const void *addr,
    size_t len);
void pmemobj_drain(PMEMobjpool *pop);
int pmemobj_xpersist(PMEMobjpool *pop, const void *addr,
    size_t len, unsigned flags);
int pmemobj_xflush(PMEMobjpool *pop, const void *addr,
    size_t len, unsigned flags);
void *pmemobj_memcpy(PMEMobjpool *pop, void *dest,
    const void *src, size_t len, unsigned flags);
void *pmemobj_memmove(PMEMobjpool *pop, void *dest,
    const void *src, size_t len, unsigned flags);
void *pmemobj_memset(PMEMobjpool *pop, void *dest,
    int c, size_t len, unsigned flags);
void *pmemobj_memcpy_persist(PMEMobjpool *pop, void *dest,
    const void *src, size_t len);
void *pmemobj_memset_persist(PMEMobjpool *pop, void *dest,
    int c, size_t len);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>libpmemobj</b>-specific low-level memory manipulation functions described here leverage the knowledge of the additional configuration options available for <b>libpmemobj</b>(7) pools, such as replication. They also take advantage of the type of storage behind the pool and use appropriate flush/drain functions. It is advised to use these functions in conjunction with <b>libpmemobj</b>(7) objects rather than using low-level memory manipulation functions from <b>libpmem</b>.</p>
<p><b>pmemobj_persist</b>() forces any changes in the range [<i>addr</i>, <i>addr</i>+<i>len</i>) to be stored durably in persistent memory. Internally this may call either <b>pmem_msync</b>(3) or <b>pmem_persist</b>(3). There are no alignment restrictions on the range described by <i>addr</i> and <i>len</i>, but <b>pmemobj_persist</b>() may expand the range as necessary to meet platform alignment requirements.</p> <p>WARNING: Like <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), there is nothing atomic or transactional about this call. Any unwritten stores in the given range will be written, but some stores may have already been written by virtue of normal cache eviction/replacement policies. Correctly written code must not depend on stores waiting until <b>pmemobj_persist</b>() is called to become persistent - they can become persistent at any time before <b>pmemobj_persist</b>() is called.</p> <p>The <b>pmemobj_flush</b>() and <b>pmemobj_drain</b>() functions provide partial versions of the <b>pmemobj_persist</b>() function described above. These functions allow advanced programs to create their own variations of <b>pmemobj_persist</b>(). For example, a program that needs to flush several discontiguous ranges can call <b>pmemobj_flush</b>() for each range and then follow up by calling <b>pmemobj_drain</b>() once. For more information on partial flushing operations, see <b>pmem_flush</b>(3).</p>
<p><b>pmemobj_xpersist</b>() is a version of <b>pmemobj_persist</b>() function with additional <i>flags</i> argument. It supports only the <b>PMEMOBJ_F_RELAXED</b> flag. This flag indicates that memory transfer operation does not require 8-byte atomicity guarantees.</p>
<p><b>pmemobj_xflush</b>() is a version of <b>pmemobj_flush</b>() function with additional <i>flags</i> argument. It supports only the <b>PMEMOBJ_F_RELAXED</b> flag.</p>
<p>The <b>pmemobj_memmove</b>(), <b>pmemobj_memcpy</b>() and <b>pmemobj_memset</b>() functions provide the same memory copying as their namesakes <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), and <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), and ensure that the result has been flushed to persistence before returning (unless <b>PMEMOBJ_MEM_NOFLUSH</b> flag was used). Valid flags for those functions:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_RELAXED</b> - This flag indicates that memory transfer operation does not require 8-byte atomicity guarantees.</dd> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_MEM_NOFLUSH</b> - Don’t flush anything. This implies <b>PMEMOBJ_F_MEM_NODRAIN</b>. Using this flag only makes sense when it’s followed by any function that flushes data.</dd>
</dl>
<p>The remaining flags say <i>how</i> the operation should be done, and are merely hints.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_MEM_NONTEMPORAL</b> - Use non-temporal instructions. This flag is mutually exclusive with <b>PMEMOBJ_F_MEM_TEMPORAL</b>. On x86_64 this flag is mutually exclusive with <b>PMEMOBJ_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_MEM_TEMPORAL</b> - Use temporal instructions. This flag is mutually exclusive with <b>PMEMOBJ_F_MEM_NONTEMPORAL</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_MEM_WC</b> - Use write combining mode. This flag is mutually exclusive with <b>PMEMOBJ_F_MEM_WB</b>. On x86_64 this is an alias for <b>PMEMOBJ_F_MEM_NONTEMPORAL</b>. On x86_64 this flag is mutually exclusive with <b>PMEMOBJ_F_MEM_NOFLUSH</b>.</dd> 
<dt>•</dt> 
<dd><b>PMEMOBJ_F_MEM_WB</b> - Use write back mode. This flag is mutually exclusive with <b>PMEMOBJ_F_MEM_WC</b>. On x86_64 this is an alias for <b>PMEMOBJ_F_MEM_TEMPORAL</b>.</dd>
</dl>
<p><b>pmemobj_memcpy_persist</b>() is an alias for <b>pmemobj_memcpy</b>() with flags equal to 0.</p>
<p><b>pmemobj_memset_persist</b>() is an alias for <b>pmemobj_memset</b>() with flags equal to 0.</p> <h2>RETURN VALUE</h2>
<p><b>pmemobj_memmove</b>(), <b>pmemobj_memcpy</b>(), <b>pmemobj_memset</b>(), <b>pmemobj_memcpy_persist</b>() and <b>pmemobj_memset_persist</b>() return destination buffer.</p>
<p><b>pmemobj_persist</b>(), <b>pmemobj_flush</b>() and <b>pmemobj_drain</b>() do not return any value.</p>
<p><b>pmemobj_xpersist</b>() and <b>pmemobj_xflush</b>() returns non-zero value and sets errno to EINVAL only if not supported flags has been provided.</p> <h2>EXAMPLES</h2>
<p>The following code is functionally equivalent to <b>pmemobj_memcpy_persist</b>():</p>
<dl> 
 
<dd> <pre>void *
pmemobj_memcpy_persist(PMEMobjpool *pop, void *dest,
    const void *src, size_t len)
{
    void *retval = memcpy(dest, src, len);
    pmemobj_persist(pop, dest, len);
    return retval;
}
    </pre> </dd>
</dl>
<p><b>pmemobj_persist</b>() can be thought of as this:</p>
<dl> 
 
<dd> <pre>void
pmemobj_persist(PMEMobjpool *pop, const void *addr, size_t len)
{
    /* flush the processor caches */
    pmemobj_flush(pop, addr, len);
    /* wait for any pmem stores to drain from HW buffers */
    pmemobj_drain(pop);
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>pmem_msync</b>(3), <b>pmem_persist</b>(3), <b>libpmem</b>(7) <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
