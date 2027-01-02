---
title: "rte_memzone_reserve_aligned(3)"
name: "rte_memzone_reserve_aligned"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memzone_reserve_aligned/"
description: "rte_memzone.h"
---

<p>rte_memzone.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_memzone</p><h3>Macros</h3><pre><code>#define RTE_MEMZONE_2MB 0x00000001
#define RTE_MEMZONE_1GB 0x00000002
#define RTE_MEMZONE_16MB 0x00000100
#define RTE_MEMZONE_16GB 0x00000200
#define RTE_MEMZONE_256KB 0x00010000
#define RTE_MEMZONE_256MB 0x00020000
#define RTE_MEMZONE_512MB 0x00040000
#define RTE_MEMZONE_4GB 0x00080000
#define RTE_MEMZONE_SIZE_HINT_ONLY 0x00000004
#define RTE_MEMZONE_IOVA_CONTIG 0x00100000
#define RTE_MEMZONE_NAMESIZE 32</code></pre><h3>Functions</h3><pre><code>int rte_memzone_max_set (size_t max)
size_t rte_memzone_max_get (void)
const struct rte_memzone * rte_memzone_reserve (const char *name, size_t len, int socket_id, unsigned flags)
const struct rte_memzone * rte_memzone_reserve_aligned (const char *name, size_t len, int socket_id, unsigned flags, unsigned align)
const struct rte_memzone * rte_memzone_reserve_bounded (const char *name, size_t len, int socket_id, unsigned flags, unsigned align, unsigned bound)
int rte_memzone_free (const struct rte_memzone *mz)
const struct rte_memzone * rte_memzone_lookup (const char *name)
void rte_memzone_dump (FILE *f)
void rte_memzone_walk (void(*func)(const struct rte_memzone *, void *arg), void *arg)</code></pre><h2>Detailed Description</h2>
<p>RTE Memzone</p>

<p>The goal of the memzone allocator is to reserve contiguous portions of physical memory. These zones are identified by a name.</p>

<p>The memzone descriptors are shared by all partitions and are located in a known place of physical memory. This zone is accessed using rte_eal_get_configuration(). The lookup (by name) of a memory zone can be done in any partition and returns the same physical address.</p>

<p>A reserved memory zone cannot be unreserved. The reservation shall be done at initialization time only.</p>
<p>Definition in file <b>rte_memzone.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MEMZONE_2MB 0x00000001</h3>
<p>Use 2MB pages.</p>
<p>Definition at line <b>33</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_1GB 0x00000002</h3>
<p>Use 1GB pages.</p>
<p>Definition at line <b>34</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_16MB 0x00000100</h3>
<p>Use 16MB pages.</p>
<p>Definition at line <b>35</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_16GB 0x00000200</h3>
<p>Use 16GB pages.</p>
<p>Definition at line <b>36</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_256KB 0x00010000</h3>
<p>Use 256KB pages.</p>
<p>Definition at line <b>37</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_256MB 0x00020000</h3>
<p>Use 256MB pages.</p>
<p>Definition at line <b>38</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_512MB 0x00040000</h3>
<p>Use 512MB pages.</p>
<p>Definition at line <b>39</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_4GB 0x00080000</h3>
<p>Use 4GB pages.</p>
<p>Definition at line <b>40</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_SIZE_HINT_ONLY 0x00000004</h3>
<p>Use available page size</p>
<p>Definition at line <b>41</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_IOVA_CONTIG 0x00100000</h3>
<p>Ask for IOVA-contiguous memzone.</p>
<p>Definition at line <b>42</b> of file <b>rte_memzone.h</b>.</p> <h3>#define RTE_MEMZONE_NAMESIZE 32</h3>
<p>Maximum length of memory zone name.</p>
<p>Definition at line <b>50</b> of file <b>rte_memzone.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_memzone_max_set (size_t max)</h3>
<p>Set the maximum number of memzones.</p>

<p>This function can only be called prior to <b>rte_eal_init()</b>.</p>

<p><b>Parameters</b></p>
<p><i>max</i> Maximum number of memzones.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 otherwise.</p> <h3>size_t rte_memzone_max_get (void )</h3>
<p>Get the maximum number of memzones.</p>

<p><b>Note</b></p>
<p>: The maximum value will not change after calling <b>rte_eal_init()</b>.</p>
<p><b>Returns</b></p>
<p>Maximum number of memzones.</p> <h3>const struct <b>rte_memzone</b> * rte_memzone_reserve (const char * name, size_t len, int socket_id, unsigned flags)</h3>
<p>Reserve a portion of physical memory.</p>

<p>This function reserves some memory and returns a pointer to a correctly filled memzone descriptor. If the allocation cannot be done, return NULL.</p>

<p><b>Note</b></p>
<p>Reserving memzones with len set to 0 will only attempt to allocate memzones from memory that is already available. It will not trigger any new allocations.</p>
<p>: When reserving memzones with len set to 0, it is preferable to also set a valid socket_id. Setting socket_id to SOCKET_ID_ANY is supported, but will likely not yield expected results. Specifically, the resulting memzone may not necessarily be the biggest memzone available, but rather biggest memzone available on socket id corresponding to an lcore from which reservation was called.</p> <p><b>Parameters</b></p>
<p><i>name</i> The name of the memzone. If it already exists, the function will fail and return NULL.
<br/>
<i>len</i> The size of the memory to be reserved. If it is 0, the biggest contiguous zone will be reserved.
<br/>
<i>socket_id</i> The socket identifier in the case of NUMA. The value can be SOCKET_ID_ANY if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> The flags parameter is used to request memzones to be taken from specifically sized hugepages.</p><ul> <li>RTE_MEMZONE_2MB - Reserved from 2MB pages</li> <li>RTE_MEMZONE_1GB - Reserved from 1GB pages</li> <li>RTE_MEMZONE_16MB - Reserved from 16MB pages</li> <li>RTE_MEMZONE_16GB - Reserved from 16GB pages</li> <li>RTE_MEMZONE_256KB - Reserved from 256KB pages</li> <li>RTE_MEMZONE_256MB - Reserved from 256MB pages</li> <li>RTE_MEMZONE_512MB - Reserved from 512MB pages</li> <li>RTE_MEMZONE_4GB - Reserved from 4GB pages</li> <li>RTE_MEMZONE_SIZE_HINT_ONLY - Allow alternative page size to be used if the requested page size is unavailable. If this flag is not set, the function will return error on an unavailable size request.</li> <li>RTE_MEMZONE_IOVA_CONTIG - Ensure reserved memzone is IOVA-contiguous. This option should be used when allocating memory intended for hardware rings etc.</li>
</ul> <p><b>Returns</b></p>
<p>A pointer to a correctly-filled read-only memzone descriptor, or NULL on error. On error case, rte_errno will be set appropriately:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li> <li>EINVAL - invalid parameters</li>
</ul> <h3>const struct <b>rte_memzone</b> * rte_memzone_reserve_aligned (const char * name, size_t len, int socket_id, unsigned flags, unsigned align)</h3>
<p>Reserve a portion of physical memory with alignment on a specified boundary.</p>

<p>This function reserves some memory with alignment on a specified boundary, and returns a pointer to a correctly filled memzone descriptor. If the allocation cannot be done or if the alignment is not a power of 2, returns NULL.</p>

<p><b>Note</b></p>
<p>Reserving memzones with len set to 0 will only attempt to allocate memzones from memory that is already available. It will not trigger any new allocations.</p>
<p>: When reserving memzones with len set to 0, it is preferable to also set a valid socket_id. Setting socket_id to SOCKET_ID_ANY is supported, but will likely not yield expected results. Specifically, the resulting memzone may not necessarily be the biggest memzone available, but rather biggest memzone available on socket id corresponding to an lcore from which reservation was called.</p> <p><b>Parameters</b></p>
<p><i>name</i> The name of the memzone. If it already exists, the function will fail and return NULL.
<br/>
<i>len</i> The size of the memory to be reserved. If it is 0, the biggest contiguous zone will be reserved.
<br/>
<i>socket_id</i> The socket identifier in the case of NUMA. The value can be SOCKET_ID_ANY if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> The flags parameter is used to request memzones to be taken from specifically sized hugepages.</p><ul> <li>RTE_MEMZONE_2MB - Reserved from 2MB pages</li> <li>RTE_MEMZONE_1GB - Reserved from 1GB pages</li> <li>RTE_MEMZONE_16MB - Reserved from 16MB pages</li> <li>RTE_MEMZONE_16GB - Reserved from 16GB pages</li> <li>RTE_MEMZONE_256KB - Reserved from 256KB pages</li> <li>RTE_MEMZONE_256MB - Reserved from 256MB pages</li> <li>RTE_MEMZONE_512MB - Reserved from 512MB pages</li> <li>RTE_MEMZONE_4GB - Reserved from 4GB pages</li> <li>RTE_MEMZONE_SIZE_HINT_ONLY - Allow alternative page size to be used if the requested page size is unavailable. If this flag is not set, the function will return error on an unavailable size request.</li> <li>RTE_MEMZONE_IOVA_CONTIG - Ensure reserved memzone is IOVA-contiguous. This option should be used when allocating memory intended for hardware rings etc.</li>
</ul>
<p><i>align</i> Alignment for resulting memzone. Must be a power of 2.</p> <p><b>Returns</b></p>
<p>A pointer to a correctly-filled read-only memzone descriptor, or NULL on error. On error case, rte_errno will be set appropriately:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li> <li>EINVAL - invalid parameters</li>
</ul> <h3>const struct <b>rte_memzone</b> * rte_memzone_reserve_bounded (const char * name, size_t len, int socket_id, unsigned flags, unsigned align, unsigned bound)</h3>
<p>Reserve a portion of physical memory with specified alignment and boundary.</p>

<p>This function reserves some memory with specified alignment and boundary, and returns a pointer to a correctly filled memzone descriptor. If the allocation cannot be done or if the alignment or boundary are not a power of 2, returns NULL. Memory buffer is reserved in a way, that it wouldn't cross specified boundary. That implies that requested length should be less or equal then boundary.</p>

<p><b>Note</b></p>
<p>Reserving memzones with len set to 0 will only attempt to allocate memzones from memory that is already available. It will not trigger any new allocations.</p>
<p>: When reserving memzones with len set to 0, it is preferable to also set a valid socket_id. Setting socket_id to SOCKET_ID_ANY is supported, but will likely not yield expected results. Specifically, the resulting memzone may not necessarily be the biggest memzone available, but rather biggest memzone available on socket id corresponding to an lcore from which reservation was called.</p> <p><b>Parameters</b></p>
<p><i>name</i> The name of the memzone. If it already exists, the function will fail and return NULL.
<br/>
<i>len</i> The size of the memory to be reserved. If it is 0, the biggest contiguous zone will be reserved.
<br/>
<i>socket_id</i> The socket identifier in the case of NUMA. The value can be SOCKET_ID_ANY if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> The flags parameter is used to request memzones to be taken from specifically sized hugepages.</p><ul> <li>RTE_MEMZONE_2MB - Reserved from 2MB pages</li> <li>RTE_MEMZONE_1GB - Reserved from 1GB pages</li> <li>RTE_MEMZONE_16MB - Reserved from 16MB pages</li> <li>RTE_MEMZONE_16GB - Reserved from 16GB pages</li> <li>RTE_MEMZONE_256KB - Reserved from 256KB pages</li> <li>RTE_MEMZONE_256MB - Reserved from 256MB pages</li> <li>RTE_MEMZONE_512MB - Reserved from 512MB pages</li> <li>RTE_MEMZONE_4GB - Reserved from 4GB pages</li> <li>RTE_MEMZONE_SIZE_HINT_ONLY - Allow alternative page size to be used if the requested page size is unavailable. If this flag is not set, the function will return error on an unavailable size request.</li> <li>RTE_MEMZONE_IOVA_CONTIG - Ensure reserved memzone is IOVA-contiguous. This option should be used when allocating memory intended for hardware rings etc.</li>
</ul>
<p><i>align</i> Alignment for resulting memzone. Must be a power of 2. <br/> <i>bound</i> Boundary for resulting memzone. Must be a power of 2 or zero. Zero value implies no boundary condition.</p> <p><b>Returns</b></p>
<p>A pointer to a correctly-filled read-only memzone descriptor, or NULL on error. On error case, rte_errno will be set appropriately:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li> <li>EINVAL - invalid parameters</li>
</ul> <h3>int rte_memzone_free (const struct <b>rte_memzone</b> * mz)</h3>
<p>Free a memzone.</p>

<p><b>Parameters</b></p>
<p><i>mz</i> A pointer to the memzone</p>
<p><b>Returns</b></p>
<p>-EINVAL - invalid parameter. 0 - success</p> <h3>const struct <b>rte_memzone</b> * rte_memzone_lookup (const char * name)</h3>
<p>Lookup for a memzone.</p>

<p>Get a pointer to a descriptor of an already reserved memory zone identified by the name given as an argument.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the memzone.</p>
<p><b>Returns</b></p>
<p>A pointer to a read-only memzone descriptor.</p> <h3>void rte_memzone_dump (FILE * f)</h3>
<p>Dump all reserved memzones to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>void rte_memzone_walk (void(* func )(const struct <b>rte_memzone</b> *, void *arg), void * arg)</h3>
<p>Walk list of all memzones</p>

<p><b>Parameters</b></p>
<p><i>func</i> Iterator function
<br/>
<i>arg</i> Argument passed to iterator</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
