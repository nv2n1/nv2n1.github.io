---
title: "rte_gpu_comm_populate_list_pkts(3)"
name: "rte_gpu_comm_populate_list_pkts"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gpu_comm_populate_list_pkts/"
description: "rte_gpudev.h"
---

<p>rte_gpudev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_gpu_info struct rte_gpu_comm_flag struct rte_gpu_comm_pkt struct rte_gpu_comm_list</p><h3>Macros</h3><pre><code>#define RTE_GPU_DEFAULT_MAX 32
#define RTE_GPU_ID_NONE -1
#define RTE_GPU_ID_ANY INT16_MIN
#define RTE_GPU_CALLBACK_ANY_DATA ((void *)-1)
#define RTE_GPU_VOLATILE(x)
#define RTE_GPU_COMM_LIST_PKTS_MAX 1024
#define RTE_GPU_FOREACH(dev_id)
#define RTE_GPU_FOREACH_PARENT(dev_id)
#define RTE_GPU_FOREACH_CHILD(dev_id, parent)</code></pre><h3>Typedefs</h3><pre><code>typedef void rte_gpu_callback_t(int16_t dev_id, enum rte_gpu_event event, void *user_data)</code></pre><h3>Enumerations</h3><p>enum rte_gpu_event { RTE_GPU_EVENT_NEW, RTE_GPU_EVENT_DEL } enum rte_gpu_comm_flag_type { RTE_GPU_COMM_FLAG_CPU = 0 } enum rte_gpu_comm_list_status { RTE_GPU_COMM_LIST_FREE = 0, RTE_GPU_COMM_LIST_READY, RTE_GPU_COMM_LIST_DONE, RTE_GPU_COMM_LIST_ERROR }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_gpu_init (size_t dev_max)
__rte_experimental uint16_t rte_gpu_count_avail (void)
__rte_experimental bool rte_gpu_is_valid (int16_t dev_id)
__rte_experimental int16_t rte_gpu_add_child (const char *name, int16_t parent, uint64_t child_context)
__rte_experimental int16_t rte_gpu_find_next (int16_t dev_id, int16_t parent)
__rte_experimental int rte_gpu_close (int16_t dev_id)
__rte_experimental int rte_gpu_callback_register (int16_t dev_id, enum rte_gpu_event event, rte_gpu_callback_t *function, void *user_data)
__rte_experimental int rte_gpu_callback_unregister (int16_t dev_id, enum rte_gpu_event event, rte_gpu_callback_t *function, void *user_data)
__rte_experimental int rte_gpu_info_get (int16_t dev_id, struct rte_gpu_info *info)
__rte_experimental void * rte_gpu_mem_alloc (int16_t dev_id, size_t size, unsigned int align) __rte_alloc_size(2)
__rte_experimental int rte_gpu_mem_free (int16_t dev_id, void *ptr)
__rte_experimental int rte_gpu_mem_register (int16_t dev_id, size_t size, void *ptr)
__rte_experimental int rte_gpu_mem_unregister (int16_t dev_id, void *ptr)
__rte_experimental void * rte_gpu_mem_cpu_map (int16_t dev_id, size_t size, void *ptr)
__rte_experimental int rte_gpu_mem_cpu_unmap (int16_t dev_id, void *ptr)
__rte_experimental int rte_gpu_wmb (int16_t dev_id)
__rte_experimental int rte_gpu_comm_create_flag (uint16_t dev_id, struct rte_gpu_comm_flag *devflag, enum rte_gpu_comm_flag_type mtype)
__rte_experimental int rte_gpu_comm_destroy_flag (struct rte_gpu_comm_flag *devflag)
__rte_experimental int rte_gpu_comm_set_flag (struct rte_gpu_comm_flag *devflag, uint32_t val)
__rte_experimental int rte_gpu_comm_get_flag_value (struct rte_gpu_comm_flag *devflag, uint32_t *val)
__rte_experimental struct rte_gpu_comm_list * rte_gpu_comm_create_list (uint16_t dev_id, uint32_t num_comm_items)
__rte_experimental int rte_gpu_comm_destroy_list (struct rte_gpu_comm_list *comm_list, uint32_t num_comm_items)
__rte_experimental int rte_gpu_comm_populate_list_pkts (struct rte_gpu_comm_list *comm_list_item, struct rte_mbuf **mbufs, uint32_t num_mbufs)
__rte_experimental int rte_gpu_comm_set_status (struct rte_gpu_comm_list *comm_list_item, enum rte_gpu_comm_list_status status)
__rte_experimental int rte_gpu_comm_get_status (struct rte_gpu_comm_list *comm_list_item, enum rte_gpu_comm_list_status *status)
__rte_experimental int rte_gpu_comm_cleanup_list (struct rte_gpu_comm_list *comm_list_item)</code></pre><h2>Detailed Description</h2>
<p>Generic library to interact with GPU computing device.</p>

<p>The API is not thread-safe. Device management must be done by a single thread.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Definition in file <b>rte_gpudev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GPU_DEFAULT_MAX 32</h3>
<p>Maximum number of devices if <b>rte_gpu_init()</b> is not called.</p>
<p>Definition at line <b>32</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_ID_NONE -1</h3>
<p>Empty device ID.</p>
<p>Definition at line <b>35</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_ID_ANY INT16_MIN</h3>
<p>Catch-all device ID.</p>
<p>Definition at line <b>37</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_CALLBACK_ANY_DATA ((void *)-1)</h3>
<p>Catch-all callback data.</p>
<p>Definition at line <b>40</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_VOLATILE( x)</h3>
<p><b>Value:</b></p>
<pre>(*(volatile typeof(x) *)&amp;(x))</pre>

<p>Access variable as volatile.</p>
<p>Definition at line <b>43</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_COMM_LIST_PKTS_MAX 1024</h3>
<p>Max number of packets per communication list.</p>
<p>Definition at line <b>46</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_FOREACH( dev_id)</h3>
<p><b>Value:</b></p>
<pre>    RTE_GPU_FOREACH_CHILD(dev_id, RTE_GPU_ID_ANY)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Macro to iterate over all valid GPU devices.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The ID of the next possible valid device, usually 0 to iterate all.</p>
<p>Definition at line <b>238</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_FOREACH_PARENT( dev_id)</h3>
<p><b>Value:</b></p>
<pre>    RTE_GPU_FOREACH_CHILD(dev_id, RTE_GPU_ID_NONE)</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Macro to iterate over all valid computing devices having no parent.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The ID of the next possible valid device, usually 0 to iterate all.</p>
<p>Definition at line <b>250</b> of file <b>rte_gpudev.h</b>.</p> <h3>#define RTE_GPU_FOREACH_CHILD( dev_id, parent)</h3>
<p><b>Value:</b></p>
<pre>    for (dev_id = rte_gpu_find_next(0, parent); \
         dev_id &gt;= 0; \
         dev_id = rte_gpu_find_next(dev_id + 1, parent))</pre>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Macro to iterate over all valid children of a computing device parent.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The ID of the next possible valid device, usually 0 to iterate all.
<br/>
<i>parent</i> The device ID of the parent.</p>
<p>Definition at line <b>264</b> of file <b>rte_gpudev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void rte_gpu_callback_t(int16_t dev_id, enum <b>rte_gpu_event</b> event, void *user_data)</h3>
<p>Prototype of event callback function.</p>
<p>Definition at line <b>77</b> of file <b>rte_gpudev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_gpu_event</b></h3>
<p>Flags passed in notification callback.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_GPU_EVENT_NEW </i></b></dt> 
<dd>Device is just initialized.</dd> 
<dt><b><i>RTE_GPU_EVENT_DEL </i></b></dt> 
<dd>Device is going to be released.</dd>
</dl>
<p>Definition at line <b>69</b> of file <b>rte_gpudev.h</b>.</p> <h3>enum <b>rte_gpu_comm_flag_type</b></h3>
<p>Memory where communication flag is allocated.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_GPU_COMM_FLAG_CPU </i></b></dt> 
<dd>Allocate flag on CPU memory visible from device.</dd>
</dl>
<p>Definition at line <b>81</b> of file <b>rte_gpudev.h</b>.</p> <h3>enum <b>rte_gpu_comm_list_status</b></h3>
<p>Possible status for the list of packets shared among CPU and device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_GPU_COMM_LIST_FREE </i></b></dt> 
<dd>Packet list can be filled with new mbufs, no one is using it.</dd> 
<dt><b><i>RTE_GPU_COMM_LIST_READY </i></b></dt> 
<dd>Packet list has been filled with new mbufs and it's ready to be used .</dd> 
<dt><b><i>RTE_GPU_COMM_LIST_DONE </i></b></dt> 
<dd>Packet list has been processed, it's ready to be freed.</dd> 
<dt><b><i>RTE_GPU_COMM_LIST_ERROR </i></b></dt> 
<dd>Some error occurred during packet list processing.</dd>
</dl>
<p>Definition at line <b>105</b> of file <b>rte_gpudev.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_gpu_init (size_t dev_max)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Initialize the device array before probing devices. If not called, the maximum of probed devices is RTE_GPU_DEFAULT_MAX.</p>

<p><b>Parameters</b></p>
<p><i>dev_max</i> Maximum number of devices.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENOMEM if out of memory</li> <li>EINVAL if 0 size</li> <li>EBUSY if already initialized</li>
</ul> <h3>__rte_experimental uint16_t rte_gpu_count_avail (void )</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Return the number of GPU detected and associated to DPDK.</p>

<p><b>Returns</b></p>
<p>The number of available computing devices.</p> <h3>__rte_experimental bool rte_gpu_is_valid (int16_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Check if the device is valid and initialized in DPDK.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The input device ID.</p>
<p><b>Returns</b></p> <ul> <li>True if dev_id is a valid and initialized computing device.</li> <li>False otherwise.</li>
</ul> <h3>__rte_experimental int16_t rte_gpu_add_child (const char * name, int16_t parent, uint64_t child_context)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create a virtual device representing a context in the parent device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Unique string to identify the device.
<br/>
<i>parent</i> Device ID of the parent.
<br/>
<i>child_context</i> Opaque context handler.</p>
<p><b>Returns</b></p>
<p>Device ID of the new created child, -rte_errno otherwise:</p><ul> <li>EINVAL if empty name</li> <li>ENAMETOOLONG if long name</li> <li>EEXIST if existing device name</li> <li>ENODEV if invalid parent</li> <li>EPERM if secondary process</li> <li>ENOENT if too many devices</li> <li>ENOMEM if out of space</li>
</ul> <h3>__rte_experimental int16_t rte_gpu_find_next (int16_t dev_id, int16_t parent)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the ID of the next valid GPU initialized in DPDK.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The initial device ID to start the research.
<br/>
<i>parent</i> The device ID of the parent. RTE_GPU_ID_NONE means no parent. RTE_GPU_ID_ANY means no or any parent.</p>
<p><b>Returns</b></p>
<p>Next device ID corresponding to a valid and initialized computing device, RTE_GPU_ID_NONE if there is none.</p> <h3>__rte_experimental int rte_gpu_close (int16_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Close device or child context. All resources are released.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID to close.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_callback_register (int16_t dev_id, enum <b>rte_gpu_event</b> event, <b>rte_gpu_callback_t</b> * function, void * user_data)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Register a function as event callback. A function may be registered multiple times for different events.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID to get notified about. RTE_GPU_ID_ANY means all devices.
<br/>
<i>event</i> Device event to be registered for.
<br/>
<i>function</i> Callback function to be called on event.
<br/>
<i>user_data</i> Optional parameter passed in the callback.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if NULL function</li> <li>ENOMEM if out of memory</li>
</ul> <h3>__rte_experimental int rte_gpu_callback_unregister (int16_t dev_id, enum <b>rte_gpu_event</b> event, <b>rte_gpu_callback_t</b> * function, void * user_data)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Unregister for an event.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID to be silenced. RTE_GPU_ID_ANY means all devices.
<br/>
<i>event</i> Registered event.
<br/>
<i>function</i> Registered function.
<br/>
<i>user_data</i> Optional parameter as registered. RTE_GPU_CALLBACK_ANY_DATA is a catch-all.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if NULL function</li>
</ul> <h3>__rte_experimental int rte_gpu_info_get (int16_t dev_id, struct <b>rte_gpu_info</b> * info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Return device specific info.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID to get info.
<br/>
<i>info</i> Memory structure to fill with the info.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if NULL info</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental void * rte_gpu_mem_alloc (int16_t dev_id, size_t size, unsigned int align)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Allocate a chunk of memory in the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID requiring allocated memory.
<br/>
<i>size</i> Number of bytes to allocate. Requesting 0 will do nothing.
<br/>
<i>align</i> If 0, the return is a pointer that is suitably aligned for any kind of variable (in the same manner as malloc()). Otherwise, the return is a pointer that is a multiple of <i>align</i>. In this case, it must obviously be a power of two.</p>
<p><b>Returns</b></p>
<p>A pointer to the allocated memory, otherwise NULL and rte_errno is set:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if align is not a power of two</li> <li>ENOTSUP if operation not supported by the driver</li> <li>E2BIG if size is higher than limit</li> <li>ENOMEM if out of space</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_mem_free (int16_t dev_id, void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Deallocate a chunk of memory allocated with <b>rte_gpu_mem_alloc()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.
<br/>
<i>ptr</i> Pointer to the memory area to be deallocated. NULL is a no-op accepted value.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>ENOTSUP if operation not supported by the driver</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_mem_register (int16_t dev_id, size_t size, void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Register a chunk of memory on the CPU usable by the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID requiring allocated memory.
<br/>
<i>size</i> Number of bytes to allocate. Requesting 0 will do nothing.
<br/>
<i>ptr</i> Pointer to the memory area to be registered. NULL is a no-op accepted value.</p>
<p><b>Returns</b></p>
<p>A pointer to the allocated memory, otherwise NULL and rte_errno is set:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if reserved flags</li> <li>ENOTSUP if operation not supported by the driver</li> <li>E2BIG if size is higher than limit</li> <li>ENOMEM if out of space</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_mem_unregister (int16_t dev_id, void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Deregister a chunk of memory previously registered with <b>rte_gpu_mem_register()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.
<br/>
<i>ptr</i> Pointer to the memory area to be unregistered. NULL is a no-op accepted value.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>ENOTSUP if operation not supported by the driver</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental void * rte_gpu_mem_cpu_map (int16_t dev_id, size_t size, void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Map a chunk of GPU memory to make it accessible from the CPU using the memory pointer returned by the function. GPU memory has to be allocated via <b>rte_gpu_mem_alloc()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device ID requiring mapped memory.
<br/>
<i>size</i> Number of bytes to map. Requesting 0 will do nothing.
<br/>
<i>ptr</i> Pointer to the GPU memory area to be mapped. NULL is a no-op accepted value.</p>
<p><b>Returns</b></p>
<p>A pointer to the mapped GPU memory usable by the CPU, otherwise NULL and rte_errno is set:</p><ul> <li>ENODEV if invalid dev_id</li> <li>ENOTSUP if operation not supported by the driver</li> <li>E2BIG if size is higher than limit</li> <li>ENOMEM if out of space</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_mem_cpu_unmap (int16_t dev_id, void * ptr)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Unmap a chunk of GPU memory previously mapped with <b>rte_gpu_mem_cpu_map()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.
<br/>
<i>ptr</i> Pointer to the GPU memory area to be unmapped. NULL is a no-op accepted value.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>ENOTSUP if operation not supported by the driver</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_wmb (int16_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enforce a GPU write memory barrier.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>ENOTSUP if operation not supported by the driver</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_comm_create_flag (uint16_t dev_id, struct <b>rte_gpu_comm_flag</b> * devflag, enum <b>rte_gpu_comm_flag_type</b> mtype)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create a communication flag that can be shared between CPU threads and device workload to exchange some status info (e.g. work is done, processing can start, etc..).</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.
<br/>
<i>devflag</i> Pointer to the memory area of the devflag structure.
<br/>
<i>mtype</i> Type of memory to allocate the communication flag.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if invalid inputs</li> <li>ENOTSUP if operation not supported by the driver</li> <li>ENOMEM if out of space</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_comm_destroy_flag (struct <b>rte_gpu_comm_flag</b> * devflag)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Deallocate a communication flag.</p>

<p><b>Parameters</b></p>
<p><i>devflag</i> Pointer to the memory area of the devflag structure.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENODEV if invalid dev_id</li> <li>EINVAL if NULL devflag</li> <li>ENOTSUP if operation not supported by the driver</li> <li>EPERM if driver error</li>
</ul> <h3>__rte_experimental int rte_gpu_comm_set_flag (struct <b>rte_gpu_comm_flag</b> * devflag, uint32_t val)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set the value of a communication flag as the input value. Flag memory area is treated as volatile. The flag must have been allocated with RTE_GPU_COMM_FLAG_CPU.</p>

<p><b>Parameters</b></p>
<p><i>devflag</i> Pointer to the memory area of the devflag structure.
<br/>
<i>val</i> Value to set in the flag.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental int rte_gpu_comm_get_flag_value (struct <b>rte_gpu_comm_flag</b> * devflag, uint32_t * val)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the value of the communication flag. Flag memory area is treated as volatile. The flag must have been allocated with RTE_GPU_COMM_FLAG_CPU.</p>

<p><b>Parameters</b></p>
<p><i>devflag</i> Pointer to the memory area of the devflag structure.
<br/>
<i>val</i> Flag output value.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental struct <b>rte_gpu_comm_list</b> * rte_gpu_comm_create_list (uint16_t dev_id, uint32_t num_comm_items)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Create a communication list that can be used to share packets between CPU and device. Each element of the list contains:</p>
<ul> <li>a packet list of RTE_GPU_COMM_LIST_PKTS_MAX elements</li> <li>number of packets in the list</li> <li>a status flag to communicate if the packet list is FREE, READY to be processed, DONE with processing.</li>
</ul>
<p>The list is allocated in CPU-visible memory. At creation time, every list is in FREE state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Reference device ID.
<br/>
<i>num_comm_items</i> Number of items in the communication list.</p>
<p><b>Returns</b></p>
<p>A pointer to the allocated list, otherwise NULL and rte_errno is set:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental int rte_gpu_comm_destroy_list (struct <b>rte_gpu_comm_list</b> * comm_list, uint32_t num_comm_items)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Destroy a communication list.</p>

<p><b>Parameters</b></p>
<p><i>comm_list</i> Communication list to be destroyed.
<br/>
<i>num_comm_items</i> Number of items in the communication list.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental int rte_gpu_comm_populate_list_pkts (struct <b>rte_gpu_comm_list</b> * comm_list_item, struct <b>rte_mbuf</b> ** mbufs, uint32_t num_mbufs)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Populate the packets list of the communication item with info from a list of mbufs. Status flag of that packet list is set to READY.</p>

<p><b>Parameters</b></p>
<p><i>comm_list_item</i> Communication list item to fill.
<br/>
<i>mbufs</i> List of mbufs.
<br/>
<i>num_mbufs</i> Number of mbufs.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>EINVAL if invalid input params</li> <li>ENOTSUP if mbufs are chained (multiple segments)</li>
</ul> <h3>__rte_experimental int rte_gpu_comm_set_status (struct <b>rte_gpu_comm_list</b> * comm_list_item, enum <b>rte_gpu_comm_list_status</b> status)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set status flag value of a communication list item.</p>

<p><b>Parameters</b></p>
<p><i>comm_list_item</i> Communication list item to query.
<br/>
<i>status</i> Status value to set.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental int rte_gpu_comm_get_status (struct <b>rte_gpu_comm_list</b> * comm_list_item, enum <b>rte_gpu_comm_list_status</b> * status)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get status flag value of a communication list item.</p>

<p><b>Parameters</b></p>
<p><i>comm_list_item</i> Communication list item to query. Input parameter.
<br/>
<i>status</i> Communication list item status flag value. Output parameter.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h3>__rte_experimental int rte_gpu_comm_cleanup_list (struct <b>rte_gpu_comm_list</b> * comm_list_item)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Reset a communication list item to the original state. The status flag set to FREE and mbufs are returned to the pool.</p>

<p><b>Parameters</b></p>
<p><i>comm_list_item</i> Communication list item to reset.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><dl> 
<dt>•</dt> 
<dd>EINVAL if invalid input params</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
