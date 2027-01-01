---
title: "RTE_MAP_FORCE_ADDRESS_NOREPLACE(3)"
name: "rte_map_force_address_noreplace"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_map_force_address_noreplace/"
description: "rte_eal_paging.h"
---

<p>rte_eal_paging.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Enumerations</h3><p>enum rte_mem_prot { RTE_PROT_READ = 1 &lt;&lt; 0, RTE_PROT_WRITE = 1 &lt;&lt; 1, RTE_PROT_EXECUTE = 1 &lt;&lt; 2 } enum rte_map_flags { RTE_MAP_SHARED = 1 &lt;&lt; 0, RTE_MAP_ANONYMOUS = 1 &lt;&lt; 1, RTE_MAP_PRIVATE = 1 &lt;&lt; 2, RTE_MAP_FORCE_ADDRESS = 1 &lt;&lt; 3, RTE_MAP_FORCE_ADDRESS_NOREPLACE = 1 &lt;&lt; 4 }</p><h3>Functions</h3><pre><code>__rte_internal void * rte_mem_map (void *requested_addr, size_t size, int prot, int flags, int fd, uint64_t offset)
__rte_internal int rte_mem_unmap (void *virt, size_t size)
__rte_internal size_t rte_mem_page_size (void)
__rte_internal int rte_mem_lock (const void *virt, size_t size)</code></pre><h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_mem_prot</b></h3>
<p>Memory protection flags.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PROT_READ </i></b></dt> 
<dd>Read access.</dd> 
<dt><b><i>RTE_PROT_WRITE </i></b></dt> 
<dd>Write access.</dd> 
<dt><b><i>RTE_PROT_EXECUTE </i></b></dt> 
<dd>Code execution.</dd>
</dl>
<p>Definition at line <b>20</b> of file <b>rte_eal_paging.h</b>.</p> <h3>enum <b>rte_map_flags</b></h3>
<p>Additional flags for memory mapping.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MAP_SHARED </i></b></dt> 
<dd>Changes to the mapped memory are visible to other processes.</dd> 
<dt><b><i>RTE_MAP_ANONYMOUS </i></b></dt> 
<dd>Mapping is not backed by a regular file.</dd> 
<dt><b><i>RTE_MAP_PRIVATE </i></b></dt> 
<dd>Copy-on-write mapping, changes are invisible to other processes.</dd> 
<dt><b><i>RTE_MAP_FORCE_ADDRESS </i></b></dt> 
<dd>Force mapping to the requested address. This flag should be used with caution, because to fulfill the request implementation may remove all other mappings in the requested region. However, it is not required to do so, thus mapping with this flag may fail.</dd> 
<dt><b><i>RTE_MAP_FORCE_ADDRESS_NOREPLACE </i></b></dt> 
<dd>Force mapping to the requested address, but fail if a preexisting mapping collides with the request.</dd>
</dl>
<p>Definition at line <b>27</b> of file <b>rte_eal_paging.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_internal void * rte_mem_map (void * requested_addr, size_t size, int prot, int flags, int fd, uint64_t offset)</h3>
<p>Map a portion of an opened file or the page file into memory.</p>

<p>This function is similar to POSIX <a href="/docs/linux/man/3-mmap/">mmap</a>(3) with common MAP_ANONYMOUS extension, except for the return value.</p>

<p><b>Parameters</b></p>
<p><i>requested_addr</i> Desired virtual address for mapping. Can be NULL to let OS choose.
<br/>
<i>size</i> Size of the mapping in bytes.
<br/>
<i>prot</i> Protection flags, a combination of <b>rte_mem_prot</b> values.
<br/>
<i>flags</i> Additional mapping flags, a combination of <b>rte_map_flags</b>.
<br/>
<i>fd</i> Mapped file descriptor. Can be negative for anonymous mapping.
<br/>
<i>offset</i> Offset of the mapped region in fd. Must be 0 for anonymous mappings.</p>
<p><b>Returns</b></p>
<p>Mapped address or NULL on failure and rte_errno is set to OS error.</p> <h3>__rte_internal int rte_mem_unmap (void * virt, size_t size)</h3>
<p>OS-independent implementation of POSIX <a href="/docs/linux/man/3-munmap/">munmap</a>(3).</p> <h3>__rte_internal size_t rte_mem_page_size (void )</h3>
<p>Get system page size. This function never fails.</p>

<p><b>Returns</b></p>
<p>Page size in bytes.</p> <h3>__rte_internal int rte_mem_lock (const void * virt, size_t size)</h3>
<p>Lock in physical memory all pages crossed by the address region.</p>

<p><b>Parameters</b></p>
<p><i>virt</i> Base virtual address of the region.
<br/>
<i>size</i> Size of the region.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p>
<p><b>See also</b></p>
<p><b>rte_mem_page_size()</b> to retrieve the page size.</p>
<p><b>rte_mem_lock_page()</b> to lock an entire single page.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
