---
title: "rte_memseg_get_fd_offset_thread_unsafe(3)"
name: "rte_memseg_get_fd_offset_thread_unsafe"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memseg_get_fd_offset_thread_unsafe/"
description: "rte_memory.h"
---

<p>rte_memory.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_eal_memconfig.h&gt;
#include &lt;rte_fbarray.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_memseg struct rte_memseg_list</p><h3>Macros</h3><pre><code>#define SOCKET_ID_ANY -1
#define RTE_MEMSEG_FLAG_DO_NOT_FREE RTE_BIT32(0)
#define RTE_MEMSEG_FLAG_DIRTY RTE_BIT32(1)
#define RTE_MEM_EVENT_CALLBACK_NAME_LEN 64
#define RTE_MEM_ALLOC_VALIDATOR_NAME_LEN 64</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_memseg_walk_t) (const struct rte_memseg_list *msl, const struct rte_memseg *ms, void *arg)
typedef int(* rte_memseg_contig_walk_t) (const struct rte_memseg_list *msl, const struct rte_memseg *ms, size_t len, void *arg)
typedef int(* rte_memseg_list_walk_t) (const struct rte_memseg_list *msl, void *arg)
typedef void(* rte_mem_event_callback_t) (enum rte_mem_event event_type, const void *addr, size_t len, void *arg)
typedef int(* rte_mem_alloc_validator_t) (int socket_id, size_t cur_limit, size_t new_len)</code></pre><h3>Enumerations</h3><p>enum rte_mem_event { RTE_MEM_EVENT_ALLOC = 0, RTE_MEM_EVENT_FREE }</p><h3>Functions</h3><pre><code>int rte_mem_lock_page (const void *virt)
phys_addr_t rte_mem_virt2phy (const void *virt)
rte_iova_t rte_mem_virt2iova (const void *virt)
void * rte_mem_iova2virt (rte_iova_t iova)
struct rte_memseg * rte_mem_virt2memseg (const void *virt, const struct rte_memseg_list *msl)
struct rte_memseg_list * rte_mem_virt2memseg_list (const void *virt)
int rte_memseg_walk (rte_memseg_walk_t func, void *arg)
int rte_memseg_contig_walk (rte_memseg_contig_walk_t func, void *arg)
int rte_memseg_list_walk (rte_memseg_list_walk_t func, void *arg) __rte_locks_excluded(rte_mcfg_mem_get_lock())
int rte_memseg_walk_thread_unsafe (rte_memseg_walk_t func, void *arg)
int rte_memseg_contig_walk_thread_unsafe (rte_memseg_contig_walk_t func, void *arg)
int rte_memseg_list_walk_thread_unsafe (rte_memseg_list_walk_t func, void *arg)
int rte_memseg_get_fd (const struct rte_memseg *ms)
int rte_memseg_get_fd_thread_unsafe (const struct rte_memseg *ms)
int rte_memseg_get_fd_offset (const struct rte_memseg *ms, size_t *offset)
int rte_memseg_get_fd_offset_thread_unsafe (const struct rte_memseg *ms, size_t *offset)
int rte_extmem_register (void *va_addr, size_t len, rte_iova_t iova_addrs[], unsigned int n_pages, size_t page_sz)
int rte_extmem_unregister (void *va_addr, size_t len)
int rte_extmem_attach (void *va_addr, size_t len)
int rte_extmem_detach (void *va_addr, size_t len)
void rte_dump_physmem_layout (FILE *f)
uint64_t rte_eal_get_physmem_size (void)
unsigned rte_memory_get_nchannel (void)
unsigned rte_memory_get_nrank (void)
int rte_mem_check_dma_mask (uint8_t maskbits)
int rte_mem_check_dma_mask_thread_unsafe (uint8_t maskbits)
void rte_mem_set_dma_mask (uint8_t maskbits)
int rte_eal_using_phys_addrs (void)
int rte_mem_event_callback_register (const char *name, rte_mem_event_callback_t clb, void *arg)
int rte_mem_event_callback_unregister (const char *name, void *arg)
int rte_mem_alloc_validator_register (const char *name, rte_mem_alloc_validator_t clb, int socket_id, size_t limit)
Register validator callback for memory allocations. int rte_mem_alloc_validator_unregister (const char *name, int socket_id)
Unregister validator callback for memory allocations. __rte_experimental void rte_memzero_explicit (void *dst, size_t sz)
static __rte_experimental bool rte_memeq_timingsafe (const void *a, const void *b, size_t n)</code></pre><h2>Detailed Description</h2>
<p>Memory-related RTE API.</p>
<p>Definition in file <b>rte_memory.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define SOCKET_ID_ANY -1</h3>
<p>Any NUMA socket.</p>
<p>Definition at line <b>39</b> of file <b>rte_memory.h</b>.</p> <h3>#define RTE_MEMSEG_FLAG_DO_NOT_FREE <b>RTE_BIT32</b>(0)</h3>
<p>Prevent this segment from being freed back to the OS.</p>
<p>Definition at line <b>42</b> of file <b>rte_memory.h</b>.</p> <h3>#define RTE_MEMSEG_FLAG_DIRTY <b>RTE_BIT32</b>(1)</h3>
<p>This segment is not filled with zeros.</p>
<p>Definition at line <b>44</b> of file <b>rte_memory.h</b>.</p> <h3>#define RTE_MEM_EVENT_CALLBACK_NAME_LEN 64</h3>
<p>maximum length of callback name</p>
<p>Definition at line <b>609</b> of file <b>rte_memory.h</b>.</p> <h3>#define RTE_MEM_ALLOC_VALIDATOR_NAME_LEN 64</h3>
<p>maximum length of alloc validator name</p>
<p>Definition at line <b>665</b> of file <b>rte_memory.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_memseg_walk_t) (const struct <b>rte_memseg_list</b> *msl, const struct <b>rte_memseg</b> *ms, void *arg)</h3>
<p>Memseg walk function prototype.</p>

<p>Returning 0 will continue walk Returning 1 will stop the walk Returning -1 will stop the walk and report error</p>
<p>Definition at line <b>167</b> of file <b>rte_memory.h</b>.</p> <h3><b>typedef</b> int(* rte_memseg_contig_walk_t) (const struct <b>rte_memseg_list</b> *msl, const struct <b>rte_memseg</b> *ms, size_t len, void *arg)</h3>
<p>Memseg contig walk function prototype. This will trigger a callback on every VA-contiguous area starting at memseg ms, so total valid VA space at each callback call will be [ms-&gt;addr, ms-&gt;addr + len).</p>

<p>Returning 0 will continue walk Returning 1 will stop the walk Returning -1 will stop the walk and report error</p>
<p>Definition at line <b>179</b> of file <b>rte_memory.h</b>.</p> <h3><b>typedef</b> int(* rte_memseg_list_walk_t) (const struct <b>rte_memseg_list</b> *msl, void *arg)</h3>
<p>Memseg list walk function prototype. This will trigger a callback on every allocated memseg list.</p>

<p>Returning 0 will continue walk Returning 1 will stop the walk Returning -1 will stop the walk and report error</p>
<p>Definition at line <b>190</b> of file <b>rte_memory.h</b>.</p> <h3><b>typedef</b> void(* rte_mem_event_callback_t) (enum <b>rte_mem_event</b> event_type, const void *addr, size_t len, void *arg)</h3>
<p>Function typedef used to register callbacks for memory events.</p>
<p>Definition at line <b>615</b> of file <b>rte_memory.h</b>.</p> <h3><b>typedef</b> int(* rte_mem_alloc_validator_t) (int socket_id, size_t cur_limit, size_t new_len)</h3>
<p>Function typedef used to register memory allocation validation callbacks.</p>

<p>Returning 0 will allow allocation attempt to continue. Returning -1 will prevent allocation from succeeding.</p>
<p>Definition at line <b>673</b> of file <b>rte_memory.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_mem_event</b></h3>
<p>Enum indicating which kind of memory event has happened. Used by callbacks to distinguish between memory allocations and deallocations.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MEM_EVENT_ALLOC </i></b></dt> 
<dd>Allocation event.</dd> 
<dt><b><i>RTE_MEM_EVENT_FREE </i></b></dt> 
<dd>Deallocation event.</dd>
</dl>
<p>Definition at line <b>605</b> of file <b>rte_memory.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_mem_lock_page (const void * virt)</h3>
<p>Lock page in physical memory and prevent from swapping.</p>

<p><b>Parameters</b></p>
<p><i>virt</i> The virtual address.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p> <h3><b>phys_addr_t</b> rte_mem_virt2phy (const void * virt)</h3>
<p>Get physical address of any mapped virtual address in the current process. It is found by browsing the /proc/self/pagemap special file. The page must be locked.</p>

<p><b>Parameters</b></p>
<p><i>virt</i> The virtual address.</p>
<p><b>Returns</b></p>
<p>The physical address or RTE_BAD_IOVA on error.</p> <h3><b>rte_iova_t</b> rte_mem_virt2iova (const void * virt)</h3>
<p>Get IO virtual address of any mapped virtual address in the current process.</p>

<p><b>Note</b></p>
<p>This function will not check internal page table. Instead, in IOVA as PA mode, it will fall back to getting real physical address (which may not match the expected IOVA, such as what was specified for external memory).</p>
<p><b>Parameters</b></p>
<p><i>virt</i> The virtual address.</p>
<p><b>Returns</b></p>
<p>The IO address or RTE_BAD_IOVA on error.</p> <h3>void * rte_mem_iova2virt (<b>rte_iova_t</b> iova)</h3>
<p>Get virtual memory address corresponding to iova address.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>iova</i> The iova address.</p>
<p><b>Returns</b></p>
<p>Virtual address corresponding to iova address (or NULL if address does not exist within DPDK memory map).</p> <h3>struct <b>rte_memseg</b> * rte_mem_virt2memseg (const void * virt, const struct <b>rte_memseg_list</b> * msl)</h3>
<p>Get memseg to which a particular virtual address belongs.</p>

<p><b>Parameters</b></p>
<p><i>virt</i> The virtual address.
<br/>
<i>msl</i> The memseg list in which to look up based on virt address (can be NULL).</p>
<p><b>Returns</b></p>
<p>Memseg pointer on success, or NULL on error.</p> <h3>struct <b>rte_memseg_list</b> * rte_mem_virt2memseg_list (const void * virt)</h3>
<p>Get memseg list corresponding to virtual memory address.</p>

<p><b>Parameters</b></p>
<p><i>virt</i> The virtual address.</p>
<p><b>Returns</b></p>
<p>Memseg list to which this virtual address belongs to.</p> <h3>int rte_memseg_walk (<b>rte_memseg_walk_t</b> func, void * arg)</h3>
<p>Walk list of all memsegs.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p>This function will also walk through externally allocated segments. It is up to the user to decide whether to skip through these segments.</p> <p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_contig_walk (<b>rte_memseg_contig_walk_t</b> func, void * arg)</h3>
<p>Walk each VA-contiguous area.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p>This function will also walk through externally allocated segments. It is up to the user to decide whether to skip through these segments.</p> <p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_list_walk (<b>rte_memseg_list_walk_t</b> func, void * arg)</h3>
<p>Walk each allocated memseg list.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p>This function will also walk through externally allocated segments. It is up to the user to decide whether to skip through these segments.</p> <p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_walk_thread_unsafe (<b>rte_memseg_walk_t</b> func, void * arg)</h3>
<p>Walk list of all memsegs without performing any locking.</p>

<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call from within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_contig_walk_thread_unsafe (<b>rte_memseg_contig_walk_t</b> func, void * arg)</h3>
<p>Walk each VA-contiguous area without performing any locking.</p>

<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call from within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_list_walk_thread_unsafe (<b>rte_memseg_list_walk_t</b> func, void * arg)</h3>
<p>Walk each allocated memseg list without performing any locking.</p>

<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call from within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p>
<p><b>Returns</b></p>
<p>0 if walked over the entire list 1 if stopped by the user -1 if user function reported error</p> <h3>int rte_memseg_get_fd (const struct <b>rte_memseg</b> * ms)</h3>
<p>Return file descriptor associated with a particular memseg (if available).</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p>This returns an internal file descriptor. Performing any operations on this file descriptor is inherently dangerous, so it should be treated as read-only for all intents and purposes.</p> <p><b>Parameters</b></p>
<p><i>ms</i> A pointer to memseg for which to get file descriptor.</p>
<p><b>Returns</b></p>
<p>Valid file descriptor in case of success. -1 in case of error, with <b>rte_errno</b><b> set to the following values:</b></p><ul> <li>EINVAL - ms pointer was NULL or did not point to a valid memseg</li> <li>ENODEV - ms fd is not available</li> <li>ENOENT - ms is an unused segment</li> <li>ENOTSUP - segment fd's are not supported</li>
</ul> <h3>int rte_memseg_get_fd_thread_unsafe (const struct <b>rte_memseg</b> * ms)</h3>
<p>Return file descriptor associated with a particular memseg (if available).</p>

<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call from within memory-related callback functions.</p>
<p>This returns an internal file descriptor. Performing any operations on this file descriptor is inherently dangerous, so it should be treated as read-only for all intents and purposes.</p> <p><b>Parameters</b></p>
<p><i>ms</i> A pointer to memseg for which to get file descriptor.</p>
<p><b>Returns</b></p>
<p>Valid file descriptor in case of success. -1 in case of error, with <b>rte_errno</b><b> set to the following values:</b></p><ul> <li>EINVAL - ms pointer was NULL or did not point to a valid memseg</li> <li>ENODEV - ms fd is not available</li> <li>ENOENT - ms is an unused segment</li> <li>ENOTSUP - segment fd's are not supported</li>
</ul> <h3>int rte_memseg_get_fd_offset (const struct <b>rte_memseg</b> * ms, size_t * offset)</h3>
<p>Get offset into segment file descriptor associated with a particular memseg (if available).</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>ms</i> A pointer to memseg for which to get file descriptor.
<br/>
<i>offset</i> A pointer to offset value where the result will be stored.</p>
<p><b>Returns</b></p>
<p>Valid file descriptor in case of success. -1 in case of error, with <b>rte_errno</b><b> set to the following values:</b></p><ul> <li>EINVAL - ms pointer was NULL or did not point to a valid memseg</li> <li>EINVAL - offset pointer was NULL</li> <li>ENODEV - ms fd is not available</li> <li>ENOENT - ms is an unused segment</li> <li>ENOTSUP - segment fd's are not supported</li>
</ul> <h3>int rte_memseg_get_fd_offset_thread_unsafe (const struct <b>rte_memseg</b> * ms, size_t * offset)</h3>
<p>Get offset into segment file descriptor associated with a particular memseg (if available).</p>

<p><b>Note</b></p>
<p>This function does not perform any locking, and is only safe to call from within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>ms</i> A pointer to memseg for which to get file descriptor.
<br/>
<i>offset</i> A pointer to offset value where the result will be stored.</p>
<p><b>Returns</b></p>
<p>Valid file descriptor in case of success. -1 in case of error, with <b>rte_errno</b><b> set to the following values:</b></p><ul> <li>EINVAL - ms pointer was NULL or did not point to a valid memseg</li> <li>EINVAL - offset pointer was NULL</li> <li>ENODEV - ms fd is not available</li> <li>ENOENT - ms is an unused segment</li> <li>ENOTSUP - segment fd's are not supported</li>
</ul> <h3>int rte_extmem_register (void * va_addr, size_t len, <b>rte_iova_t</b> iova_addrs[], unsigned int n_pages, size_t page_sz)</h3>
<p>Register external memory chunk with DPDK.</p>

<p><b>Note</b></p>
<p>Using this API is mutually exclusive with <b>rte_malloc</b><b> family of API's.</b></p>
<p>This API will not perform any DMA mapping. It is expected that user will do that themselves.</p>

<p>Before accessing this memory in other processes, it needs to be attached in each of those processes by calling <b>rte_extmem_attach</b><b> in each other process.</b></p> <p><b>Parameters</b></p>
<p><i>va_addr</i> Start of virtual area to register. Must be aligned by page_sz.
<br/>
<i>len</i> Length of virtual area to register. Must be aligned by page_sz.
<br/>
<i>iova_addrs</i> Array of page IOVA addresses corresponding to each page in this memory area. Can be NULL, in which case page IOVA addresses will be set to RTE_BAD_IOVA.
<br/>
<i>n_pages</i> Number of elements in the iova_addrs array. Ignored if iova_addrs is NULL.
<br/>
<i>page_sz</i> Page size of the underlying memory</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid EEXIST - memory chunk is already registered ENOSPC - no more space in internal config to store a new memory chunk</li>
</ul> <h3>int rte_extmem_unregister (void * va_addr, size_t len)</h3>
<p>Unregister external memory chunk with DPDK.</p>

<p><b>Note</b></p>
<p>Using this API is mutually exclusive with <b>rte_malloc</b><b> family of API's.</b></p>
<p>This API will not perform any DMA unmapping. It is expected that user will do that themselves.</p>

<p>Before calling this function, all other processes must call <b>rte_extmem_detach</b><b> to detach from the memory area.</b></p> <p><b>Parameters</b></p>
<p><i>va_addr</i> Start of virtual area to unregister
<br/>
<i>len</i> Length of virtual area to unregister</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid ENOENT - memory chunk was not found</li>
</ul> <h3>int rte_extmem_attach (void * va_addr, size_t len)</h3>
<p>Attach to external memory chunk registered in another process.</p>

<p><b>Note</b></p>
<p>Using this API is mutually exclusive with <b>rte_malloc</b><b> family of API's.</b></p>
<p>This API will not perform any DMA mapping. It is expected that user will do that themselves.</p> <p><b>Parameters</b></p>
<p><i>va_addr</i> Start of virtual area to register
<br/>
<i>len</i> Length of virtual area to register</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid ENOENT - memory chunk was not found</li>
</ul> <h3>int rte_extmem_detach (void * va_addr, size_t len)</h3>
<p>Detach from external memory chunk registered in another process.</p>

<p><b>Note</b></p>
<p>Using this API is mutually exclusive with <b>rte_malloc</b><b> family of API's.</b></p>
<p>This API will not perform any DMA unmapping. It is expected that user will do that themselves.</p> <p><b>Parameters</b></p>
<p><i>va_addr</i> Start of virtual area to unregister
<br/>
<i>len</i> Length of virtual area to unregister</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid ENOENT - memory chunk was not found</li>
</ul> <h3>void rte_dump_physmem_layout (FILE * f)</h3>
<p>Dump the physical memory layout to a file.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>uint64_t rte_eal_get_physmem_size (void )</h3>
<p>Get the total amount of available physical memory.</p>

<p><b>Note</b></p>
<p>This function read-locks the memory hotplug subsystem, and thus cannot be used within memory-related callback functions.</p>
<p><b>Returns</b></p>
<p>The total amount of available physical memory in bytes.</p> <h3>unsigned rte_memory_get_nchannel (void )</h3>
<p>Get the number of memory channels.</p>

<p><b>Returns</b></p>
<p>The number of memory channels on the system. The value is 0 if unknown or not the same on all devices.</p> <h3>unsigned rte_memory_get_nrank (void )</h3>
<p>Get the number of memory ranks.</p>

<p><b>Returns</b></p>
<p>The number of memory ranks on the system. The value is 0 if unknown or not the same on all devices.</p> <h3>int rte_mem_check_dma_mask (uint8_t maskbits)</h3>
<p>Check if all currently allocated memory segments are compliant with supplied DMA address width.</p>

<p><b>Parameters</b></p>
<p><i>maskbits</i> Address width to check against.</p> <h3>int rte_mem_check_dma_mask_thread_unsafe (uint8_t maskbits)</h3>
<p>Check if all currently allocated memory segments are compliant with supplied DMA address width. This function will use rte_memseg_walk_thread_unsafe instead of rte_memseg_walk implying memory_hotplug_lock will not be acquired avoiding deadlock during memory initialization.</p>

<p>This function is just for EAL core memory internal use. Drivers should use the previous rte_mem_check_dma_mask.</p>

<p><b>Parameters</b></p>
<p><i>maskbits</i> Address width to check against.</p> <h3>void rte_mem_set_dma_mask (uint8_t maskbits)</h3>
<p>Set dma mask to use once memory initialization is done. Previous functions rte_mem_check_dma_mask and rte_mem_check_dma_mask_thread_unsafe can not be used safely until memory has been initialized.</p> <h3>int rte_eal_using_phys_addrs (void )</h3>
<p>Drivers based on uio will not load unless physical addresses are obtainable. It is only possible to get physical addresses when running as a privileged user.</p>

<p><b>Returns</b></p>
<p>1 if the system is able to obtain physical addresses. 0 if using DMA addresses through an IOMMU.</p> <h3>int rte_mem_event_callback_register (const char * name, <b>rte_mem_event_callback_t</b> clb, void * arg)</h3>
<p>Function used to register callbacks for memory events.</p>

<p><b>Note</b></p>
<p>callbacks will happen while memory hotplug subsystem is write-locked, therefore some functions (e.g. <b>rte_memseg_walk()</b><b>) will cause a deadlock when called from within such callbacks.</b></p>
<p>mem event callbacks not being supported is an expected error condition, so user code needs to handle this situation. In these cases, return value will be -1, and rte_errno will be set to ENOTSUP.</p> <p><b>Parameters</b></p>
<p><i>name</i> Name associated with specified callback to be added to the list.
<br/>
<i>clb</i> Callback function pointer.
<br/>
<i>arg</i> Argument to pass to the callback.</p>
<p><b>Returns</b></p>
<p>0 on successful callback register -1 on unsuccessful callback register, with rte_errno value indicating reason for failure.</p> <h3>int rte_mem_event_callback_unregister (const char * name, void * arg)</h3>
<p>Function used to unregister callbacks for memory events.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name associated with specified callback to be removed from the list.
<br/>
<i>arg</i> Argument to look for among callbacks with specified callback name.</p>
<p><b>Returns</b></p>
<p>0 on successful callback unregister -1 on unsuccessful callback unregister, with rte_errno value indicating reason for failure.</p> <h3>int rte_mem_alloc_validator_register (const char * name, <b>rte_mem_alloc_validator_t</b> clb, int socket_id, size_t limit)</h3>
<p>Register validator callback for memory allocations. Callbacks registered by this function will be called right before memory allocator is about to trigger allocation of more pages from the system if said allocation will bring total memory usage above specified limit on specified socket. User will be able to cancel pending allocation if callback returns -1.</p>

<p><b>Note</b></p>
<p>callbacks will happen while memory hotplug subsystem is write-locked, therefore some functions (e.g. <b>rte_memseg_walk()</b><b>) will cause a deadlock when called from within such callbacks.</b></p>
<p>validator callbacks not being supported is an expected error condition, so user code needs to handle this situation. In these cases, return value will be -1, and rte_errno will be set to ENOTSUP.</p> <p><b>Parameters</b></p>
<p><i>name</i> Name associated with specified callback to be added to the list.
<br/>
<i>clb</i> Callback function pointer.
<br/>
<i>socket_id</i> Socket ID on which to watch for allocations.
<br/>
<i>limit</i> Limit above which to trigger callbacks.</p>
<p><b>Returns</b></p>
<p>0 on successful callback register -1 on unsuccessful callback register, with rte_errno value indicating reason for failure.</p> <h3>int rte_mem_alloc_validator_unregister (const char * name, int socket_id)</h3>
<p>Unregister validator callback for memory allocations.</p>
<p><b>Parameters</b></p>
<p><i>name</i> Name associated with specified callback to be removed from the list.
<br/>
<i>socket_id</i> Socket ID on which to watch for allocations.</p>
<p><b>Returns</b></p>
<p>0 on successful callback unregister -1 on unsuccessful callback unregister, with rte_errno value indicating reason for failure.</p> <h3>__rte_experimental void rte_memzero_explicit (void * dst, size_t sz)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Fill memory with zero's (e.g. sensitive keys). Normally using memset() is fine, but in cases where clearing out local data before going out of scope is required, use <b>rte_memzero_explicit()</b> instead to prevent the compiler from optimizing away the zeroing operation.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Target buffer.
<br/>
<i>sz</i> Number of bytes to fill.</p> <h3>__rte_experimental bool rte_memeq_timingsafe (const void * a, const void * b, size_t n) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Timing-safe memory equality comparison.</p>

<p>This function compares two memory regions in constant time, making it resistant to timing side-channel attacks. The execution time depends only on the length parameter, not on the actual data values being compared.</p>

<p>This is particularly important for cryptographic operations where timing differences could leak information about secret keys, passwords, or other sensitive data.</p>

<p><b>Parameters</b></p>
<p><i>a</i> Pointer to the first memory region to compare.
<br/>
<i>b</i> Pointer to the second memory region to compare.
<br/>
<i>n</i> Number of bytes to compare.</p>
<p><b>Returns</b></p>
<p>true if the memory regions are identical, false if they differ.</p>
<p>Definition at line <b>775</b> of file <b>rte_memory.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
