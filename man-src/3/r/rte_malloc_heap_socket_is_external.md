---
title: "rte_malloc_heap_socket_is_external(3)"
name: "rte_malloc_heap_socket_is_external"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_malloc_heap_socket_is_external/"
description: "rte_malloc.h"
---

<p>rte_malloc.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stddef.h&gt;
#include &lt;rte_memory.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_malloc_socket_stats</p><h3>Macros</h3><pre><code>#define __rte_dealloc_free __rte_dealloc(rte_free, 1)</code></pre><h3>Functions</h3><pre><code>void rte_free (void *ptr)
__rte_experimental void rte_free_sensitive (void *ptr)
void * rte_malloc (const char *type, size_t size, unsigned align) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_zmalloc (const char *type, size_t size, unsigned align) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_calloc (const char *type, size_t num, size_t size, unsigned align) __rte_alloc_size(2
void * rte_realloc (void *ptr, size_t size, unsigned int align) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_realloc_socket (void *ptr, size_t size, unsigned int align, int socket) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_malloc_socket (const char *type, size_t size, unsigned align, int socket) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_zmalloc_socket (const char *type, size_t size, unsigned align, int socket) __rte_alloc_size(2) __rte_alloc_align(3) __rte_malloc __rte_dealloc_free
void * rte_calloc_socket (const char *type, size_t num, size_t size, unsigned align, int socket) __rte_alloc_size(2
int rte_malloc_validate (const void *ptr, size_t *size)
int rte_malloc_get_socket_stats (int socket, struct rte_malloc_socket_stats *socket_stats)
int rte_malloc_heap_memory_add (const char *heap_name, void *va_addr, size_t len, rte_iova_t iova_addrs[], unsigned int n_pages, size_t page_sz)
int rte_malloc_heap_memory_remove (const char *heap_name, void *va_addr, size_t len)
int rte_malloc_heap_memory_attach (const char *heap_name, void *va_addr, size_t len)
int rte_malloc_heap_memory_detach (const char *heap_name, void *va_addr, size_t len)
int rte_malloc_heap_create (const char *heap_name)
int rte_malloc_heap_destroy (const char *heap_name)
int rte_malloc_heap_get_socket (const char *name)
int rte_malloc_heap_socket_is_external (int socket_id)
void rte_malloc_dump_stats (FILE *f, const char *type)
void rte_malloc_dump_heaps (FILE *f)
rte_iova_t rte_malloc_virt2iova (const void *addr)</code></pre><h2>Detailed Description</h2>
<p>RTE Malloc. This library provides methods for dynamically allocating memory from hugepages.</p>
<p>Definition in file <b>rte_malloc.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define __rte_dealloc_free <b>__rte_dealloc</b>(<b>rte_free</b>, 1)</h3>
<p>Functions that expect return value to be freed with <b>rte_free()</b></p>
<p>Definition at line <b>37</b> of file <b>rte_malloc.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_free (void * ptr)</h3>
<p>Frees the memory space pointed to by the provided pointer.</p>

<p>This pointer must have been returned by a previous call to <b>rte_malloc()</b>, <b>rte_zmalloc()</b>, <b>rte_calloc()</b> or <b>rte_realloc()</b>. The behaviour of <b>rte_free()</b> is undefined if the pointer does not match this requirement.</p>

<p>If the pointer is NULL, the function does nothing.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> The pointer to memory to be freed.</p> <h3>__rte_experimental void rte_free_sensitive (void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Frees the memory space pointed to by the provided pointer and guarantees it will be zero'd before reuse. This function is slower than simple <b>rte_free()</b> it should only be used for security keys and other sensitive data.</p>

<p>This pointer must have been returned by a previous call to <b>rte_malloc()</b>, <b>rte_zmalloc()</b>, <b>rte_calloc()</b> or <b>rte_realloc()</b>. The behaviour of <b>rte_free()</b> is undefined if the pointer does not match this requirement.</p>

<p>If the pointer is NULL, the function does nothing.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> The pointer to memory to be freed.</p> <h3>void * rte_malloc (const char * type, size_t size, unsigned align)</h3>
<p>This function allocates memory from the huge-page area of memory. The memory is not cleared. In NUMA systems, the memory allocated resides on the same NUMA socket as the core that calls this function.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>size</i> Size (in bytes) to be allocated.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>void * rte_zmalloc (const char * type, size_t size, unsigned align)</h3>
<p>Allocate zeroed memory from the heap.</p>

<p>Equivalent to <b>rte_malloc()</b> except that the memory zone is initialised with zeros. In NUMA systems, the memory allocated resides on the same NUMA socket as the core that calls this function.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>size</i> Size (in bytes) to be allocated.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>void * rte_calloc (const char * type, size_t num, size_t size, unsigned align)</h3>
<p>Replacement function for calloc(), using huge-page memory. Memory area is initialised with zeros. In NUMA systems, the memory allocated resides on the same NUMA socket as the core that calls this function.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>num</i> Number of elements to be allocated.
<br/>
<i>size</i> Size (in bytes) of a single element.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>void * rte_realloc (void * ptr, size_t size, unsigned int align)</h3>
<p>Replacement function for realloc(), using huge-page memory. Reserved area memory is resized, preserving contents. In NUMA systems, the new area may not reside on the same NUMA node as the old one.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> Pointer to already allocated memory
<br/>
<i>size</i> Size (in bytes) of new area. If this is 0, memory is freed.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the reallocated memory.</li>
</ul> <h3>void * rte_realloc_socket (void * ptr, size_t size, unsigned int align, int socket)</h3>
<p>Replacement function for realloc(), using huge-page memory. Reserved area memory is resized, preserving contents. In NUMA systems, the new area resides on requested NUMA socket.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> Pointer to already allocated memory
<br/>
<i>size</i> Size (in bytes) of new area. If this is 0, memory is freed.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)
<br/>
<i>socket</i> NUMA socket to allocate memory on.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the reallocated memory.</li>
</ul> <h3>void * rte_malloc_socket (const char * type, size_t size, unsigned align, int socket)</h3>
<p>This function allocates memory from the huge-page area of memory. The memory is not cleared.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>size</i> Size (in bytes) to be allocated.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)
<br/>
<i>socket</i> NUMA socket to allocate memory on. If SOCKET_ID_ANY is used, this function will behave the same as <b>rte_malloc()</b>.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>void * rte_zmalloc_socket (const char * type, size_t size, unsigned align, int socket)</h3>
<p>Allocate zeroed memory from the heap.</p>

<p>Equivalent to <b>rte_malloc()</b> except that the memory zone is initialised with zeros.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>size</i> Size (in bytes) to be allocated.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)
<br/>
<i>socket</i> NUMA socket to allocate memory on. If SOCKET_ID_ANY is used, this function will behave the same as <b>rte_zmalloc()</b>.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>void * rte_calloc_socket (const char * type, size_t num, size_t size, unsigned align, int socket)</h3>
<p>Replacement function for calloc(), using huge-page memory. Memory area is initialised with zeros.</p>

<p><b>Parameters</b></p>
<p><i>type</i> A string identifying the type of allocated objects (useful for tracing). Can be NULL.
<br/>
<i>num</i> Number of elements to be allocated.
<br/>
<i>size</i> Size (in bytes) of a single element.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two. (Minimum alignment is the cacheline size, i.e. 64-bytes)
<br/>
<i>socket</i> NUMA socket to allocate memory on. If SOCKET_ID_ANY is used, this function will behave the same as <b>rte_calloc()</b>.</p>
<p><b>Returns</b></p> <ul> <li>NULL on error. Not enough memory, or invalid arguments (size is 0, align is not a power of two).</li> <li>Otherwise, the pointer to the allocated object.</li>
</ul> <h3>int rte_malloc_validate (const void * ptr, size_t * size)</h3>
<p>If malloc debug is enabled, check a memory block for header and trailer markers to indicate that all is well with the block. If size is non-null, also return the size of the block.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> pointer to the start of a data block, must have been returned by a previous call to <b>rte_malloc()</b>, <b>rte_zmalloc()</b>, <b>rte_calloc()</b> or <b>rte_realloc()</b>
<br/>
<i>size</i> if non-null, and memory block pointer is valid, returns the size of the memory block</p>
<p><b>Returns</b></p>
<p>-1 on error, invalid pointer passed or header and trailer markers are missing or corrupted 0 on success</p> <h3>int rte_malloc_get_socket_stats (int socket, struct <b>rte_malloc_socket_stats</b> * socket_stats)</h3>
<p>Get heap statistics for the specified heap.</p>

<p><b>Note</b></p>
<p>This function is not thread-safe with respect to <b>rte_malloc_heap_create()</b><b>/</b><b>rte_malloc_heap_destroy()</b><b> functions.</b></p>
<p><b>Parameters</b></p>
<p><i>socket</i> An unsigned integer specifying the socket to get heap statistics for
<br/>
<i>socket_stats</i> A structure which provides memory to store statistics</p>
<p><b>Returns</b></p>
<p>Null on error Pointer to structure storing statistics on success</p> <h3>int rte_malloc_heap_memory_add (const char * heap_name, void * va_addr, size_t len, <b>rte_iova_t</b> iova_addrs[], unsigned int n_pages, size_t page_sz)</h3>
<p>Add memory chunk to a heap with specified name.</p>

<p><b>Note</b></p>
<p>Multiple memory chunks can be added to the same heap</p>
<p>Before accessing this memory in other processes, it needs to be attached in each of those processes by calling <b>rte_malloc_heap_memory_attach</b><b> in each other process.</b></p>

<p>Memory must be previously allocated for DPDK to be able to use it as a malloc heap. Failing to do so will result in undefined behavior, up to and including segmentation faults.</p>

<p>Calling this function will erase any contents already present at the supplied memory address.</p> <p><b>Parameters</b></p>
<p><i>heap_name</i> Name of the heap to add memory chunk to
<br/>
<i>va_addr</i> Start of virtual area to add to the heap. Must be aligned by page_sz.
<br/>
<i>len</i> Length of virtual area to add to the heap. Must be aligned by page_sz.
<br/>
<i>iova_addrs</i> Array of page IOVA addresses corresponding to each page in this memory area. Can be NULL, in which case page IOVA addresses will be set to RTE_BAD_IOVA.
<br/>
<i>n_pages</i> Number of elements in the iova_addrs array. Ignored if iova_addrs is NULL.
<br/>
<i>page_sz</i> Page size of the underlying memory</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid EPERM - attempted to add memory to a reserved heap ENOSPC - no more space in internal config to store a new memory chunk</li>
</ul> <h3>int rte_malloc_heap_memory_remove (const char * heap_name, void * va_addr, size_t len)</h3>
<p>Remove memory chunk from heap with specified name.</p>

<p><b>Note</b></p>
<p>Memory chunk being removed must be the same as one that was added; partially removing memory chunks is not supported</p>
<p>Memory area must not contain any allocated elements to allow its removal from the heap</p>

<p>All other processes must detach from the memory chunk prior to it being removed from the heap.</p> <p><b>Parameters</b></p>
<p><i>heap_name</i> Name of the heap to remove memory from
<br/>
<i>va_addr</i> Virtual address to remove from the heap
<br/>
<i>len</i> Length of virtual area to remove from the heap</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - one of the parameters was invalid EPERM - attempted to remove memory from a reserved heap ENOENT - heap or memory chunk was not found EBUSY - memory chunk still contains data</li>
</ul> <h3>int rte_malloc_heap_memory_attach (const char * heap_name, void * va_addr, size_t len)</h3>
<p>Attach to an already existing chunk of external memory in another process.</p>

<p><b>Note</b></p>
<p>This function must be called before any attempt is made to use an already existing external memory chunk. This function does <i>not</i> need to be called if a call to <b>rte_malloc_heap_memory_add</b><b> was made in the current process.</b></p>
<p><b>Parameters</b></p>
<p><i>heap_name</i> Heap name to which this chunk of memory belongs
<br/>
<i>va_addr</i> Start address of memory chunk to attach to
<br/>
<i>len</i> Length of memory chunk to attach to</p>
<p><b>Returns</b></p>
<p>0 on successful attach -1 on unsuccessful attach, with rte_errno set to indicate cause for error: EINVAL - one of the parameters was invalid EPERM - attempted to attach memory to a reserved heap ENOENT - heap or memory chunk was not found</p> <h3>int rte_malloc_heap_memory_detach (const char * heap_name, void * va_addr, size_t len)</h3>
<p>Detach from a chunk of external memory in secondary process.</p>

<p><b>Note</b></p>
<p>This function must be called in before any attempt is made to remove external memory from the heap in another process. This function does <i>not</i> need to be called if a call to <b>rte_malloc_heap_memory_remove</b><b> will be called in current process.</b></p>
<p><b>Parameters</b></p>
<p><i>heap_name</i> Heap name to which this chunk of memory belongs
<br/>
<i>va_addr</i> Start address of memory chunk to attach to
<br/>
<i>len</i> Length of memory chunk to attach to</p>
<p><b>Returns</b></p>
<p>0 on successful detach -1 on unsuccessful detach, with rte_errno set to indicate cause for error: EINVAL - one of the parameters was invalid EPERM - attempted to detach memory from a reserved heap ENOENT - heap or memory chunk was not found</p> <h3>int rte_malloc_heap_create (const char * heap_name)</h3>
<p>Creates a new empty malloc heap with a specified name.</p>

<p><b>Note</b></p>
<p>Heaps created via this call will automatically get assigned a unique socket ID, which can be found using <b>rte_malloc_heap_get_socket()</b><b></b></p>
<p><b>Parameters</b></p>
<p><i>heap_name</i> Name of the heap to create.</p>
<p><b>Returns</b></p> <ul> <li>0 on successful creation</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - heap_name was NULL, empty or too long EEXIST - heap by name of heap_name already exists ENOSPC - no more space in internal config to store a new heap</li>
</ul> <h3>int rte_malloc_heap_destroy (const char * heap_name)</h3>
<p>Destroys a previously created malloc heap with specified name.</p>

<p><b>Note</b></p>
<p>This function will return a failure result if not all memory allocated from the heap has been freed back to the heap</p>
<p>This function will return a failure result if not all memory segments were removed from the heap prior to its destruction</p> <p><b>Parameters</b></p>
<p><i>heap_name</i> Name of the heap to create.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-1 in case of error, with rte_errno set to one of the following: EINVAL - heap_name was NULL, empty or too long ENOENT - heap by the name of heap_name was not found EPERM - attempting to destroy reserved heap EBUSY - heap still contains data</li>
</ul> <h3>int rte_malloc_heap_get_socket (const char * name)</h3>
<p>Find socket ID corresponding to a named heap.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Heap name to find socket ID for</p>
<p><b>Returns</b></p>
<p>Socket ID in case of success (a non-negative number) -1 in case of error, with rte_errno set to one of the following: EINVAL - name was NULL ENOENT - heap identified by the name name was not found</p> <h3>int rte_malloc_heap_socket_is_external (int socket_id)</h3>
<p>Check if a given socket ID refers to externally allocated memory.</p>

<p><b>Note</b></p>
<p>Passing SOCKET_ID_ANY will return 0.</p>
<p><b>Parameters</b></p>
<p><i>socket_id</i> Socket ID to check</p>
<p><b>Returns</b></p>
<p>1 if socket ID refers to externally allocated memory 0 if socket ID refers to internal DPDK memory -1 if socket ID is invalid</p> <h3>void rte_malloc_dump_stats (FILE * f, const char * type)</h3>
<p>Dump statistics.</p>

<p>Dump for the specified type to a file. If the type argument is NULL, all memory types will be dumped.</p>

<p><b>Note</b></p>
<p>This function is not thread-safe with respect to <b>rte_malloc_heap_create()</b><b>/</b><b>rte_malloc_heap_destroy()</b><b> functions.</b></p>
<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>type</i> Deprecated parameter unused.</p> <h3>void rte_malloc_dump_heaps (FILE * f)</h3>
<p>Dump contents of all malloc heaps to a file.</p>

<p><b>Note</b></p>
<p>This function is not thread-safe with respect to <b>rte_malloc_heap_create()</b><b>/</b><b>rte_malloc_heap_destroy()</b><b> functions.</b></p>
<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3><b>rte_iova_t</b> rte_malloc_virt2iova (const void * addr)</h3>
<p>Return the IO address of a virtual address obtained through rte_malloc</p>

<p><b>Parameters</b></p>
<p><i>addr</i> Address obtained from a previous rte_malloc call</p>
<p><b>Returns</b></p>
<p>RTE_BAD_IOVA on error otherwise return an address suitable for IO</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
