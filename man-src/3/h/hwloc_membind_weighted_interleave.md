---
title: "HWLOC_MEMBIND_WEIGHTED_INTERLEAVE(3)"
name: "hwloc_membind_weighted_interleave"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_membind_weighted_interleave/"
description: "hwlocality_membinding – Memory binding"
---

<p>hwlocality_membinding – Memory binding</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_membind_policy_t { HWLOC_MEMBIND_DEFAULT, HWLOC_MEMBIND_FIRSTTOUCH, HWLOC_MEMBIND_BIND, HWLOC_MEMBIND_INTERLEAVE, HWLOC_MEMBIND_WEIGHTED_INTERLEAVE, HWLOC_MEMBIND_NEXTTOUCH, HWLOC_MEMBIND_MIXED } enum hwloc_membind_flags_t { HWLOC_MEMBIND_PROCESS, HWLOC_MEMBIND_THREAD, HWLOC_MEMBIND_STRICT, HWLOC_MEMBIND_MIGRATE, HWLOC_MEMBIND_NOCPUBIND, HWLOC_MEMBIND_BYNODESET }</p><h3>Functions</h3><pre><code>int hwloc_set_membind (hwloc_topology_t topology, hwloc_const_bitmap_t set, hwloc_membind_policy_t policy, int flags)
int hwloc_get_membind (hwloc_topology_t topology, hwloc_bitmap_t set, hwloc_membind_policy_t *policy, int flags)
int hwloc_set_proc_membind (hwloc_topology_t topology, hwloc_pid_t pid, hwloc_const_bitmap_t set, hwloc_membind_policy_t policy, int flags)
int hwloc_get_proc_membind (hwloc_topology_t topology, hwloc_pid_t pid, hwloc_bitmap_t set, hwloc_membind_policy_t *policy, int flags)
int hwloc_set_area_membind (hwloc_topology_t topology, const void *addr, size_t len, hwloc_const_bitmap_t set, hwloc_membind_policy_t policy, int flags)
int hwloc_get_area_membind (hwloc_topology_t topology, const void *addr, size_t len, hwloc_bitmap_t set, hwloc_membind_policy_t *policy, int flags)
int hwloc_get_area_memlocation (hwloc_topology_t topology, const void *addr, size_t len, hwloc_bitmap_t set, int flags)
void * hwloc_alloc (hwloc_topology_t topology, size_t len)
void * hwloc_alloc_membind (hwloc_topology_t topology, size_t len, hwloc_const_bitmap_t set, hwloc_membind_policy_t policy, int flags)
void * hwloc_alloc_membind_policy (hwloc_topology_t topology, size_t len, hwloc_const_bitmap_t set, hwloc_membind_policy_t policy, int flags)
int hwloc_free (hwloc_topology_t topology, void *addr, size_t len)</code></pre><h2>Detailed Description</h2>
<p>Memory binding can be done three ways:</p>

<ul> <li>explicit memory allocation thanks to <b>hwloc_alloc_membind()</b> and friends: the binding will have effect on the memory allocated by these functions.</li> <li>implicit memory binding through binding policy: <b>hwloc_set_membind()</b> and friends only define the current policy of the process, which will be applied to the subsequent calls to malloc() and friends.</li> <li>migration of existing memory ranges, thanks to <b>hwloc_set_area_membind()</b> and friends, which move already-allocated data.</li>
</ul>
<p>Not all operating systems support all three ways. <b>hwloc_topology_get_support()</b> may be used to query about the actual memory binding support in the currently used operating system.</p>

<p>When the requested binding operation is not available and the <b>HWLOC_MEMBIND_STRICT</b> flag was passed, the function returns -1. errno will be set to ENOSYS when the system does support the specified action or policy (e.g., some systems only allow binding memory on a per-thread basis, whereas other systems only allow binding memory for all threads in a process). errno will be set to EXDEV when the requested set can not be enforced (e.g., some systems only allow binding memory to a single NUMA node).</p>

<p>If <b>HWLOC_MEMBIND_STRICT</b> was not passed, the function may fail as well, or the operating system may use a slightly different operation (with side-effects, smaller binding set, etc.) when the requested operation is not exactly supported.</p>

<p>The most portable form that should be preferred over the others whenever possible is as follows. It allocates some memory hopefully bound to the specified set. To do so, hwloc will possibly have to change the current memory binding policy in order to actually get the memory bound, if the OS does not provide any other way to simply allocate bound memory without changing the policy for all allocations. That is the difference with <b>hwloc_alloc_membind()</b>, which will never change the current memory binding policy.</p>

<pre>hwloc_alloc_membind_policy(topology, size, set,
                           HWLOC_MEMBIND_BIND, 0);</pre>
<p>Each hwloc memory binding function takes a bitmap argument that is a CPU set by default, or a NUMA memory node set if the flag <b>HWLOC_MEMBIND_BYNODESET</b> is specified. See <b>Object Sets (hwloc_cpuset_t and hwloc_nodeset_t)</b> and <b>The bitmap API</b> for a discussion of CPU sets and NUMA memory node sets. It is also possible to convert between CPU set and node set using <b>hwloc_cpuset_to_nodeset()</b> or <b>hwloc_cpuset_from_nodeset()</b>.</p>

<p>Memory binding by CPU set cannot work for CPU-less NUMA memory nodes. Binding by nodeset should therefore be preferred whenever possible.</p>

<p><b>See also</b></p>
<p>Some example codes are available under doc/examples/ in the source tree.</p>
<p><b>Note</b></p>
<p>On some operating systems, memory binding affects the CPU binding; see <b>HWLOC_MEMBIND_NOCPUBIND</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_membind_flags_t</b></h3>
<p>Memory binding flags. These flags can be used to refine the binding policy. All flags can be logically OR'ed together with the exception of <b>HWLOC_MEMBIND_PROCESS</b> and <b>HWLOC_MEMBIND_THREAD</b>; these two flags are mutually exclusive.</p>

<p>Not all systems support all kinds of binding. <b>hwloc_topology_get_support()</b> may be used to query about the actual memory binding support in the currently used operating system. See the &quot;Detailed Description&quot; section of <b>Memory binding</b> for a description of errors that can occur.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_MEMBIND_PROCESS </i></b></dt> 
<dd>Set policy for all threads of the specified (possibly multithreaded) process. This flag is mutually exclusive with <b>HWLOC_MEMBIND_THREAD</b>.</dd> 
<dt><b><i>HWLOC_MEMBIND_THREAD </i></b></dt> 
<dd>Set policy for a specific thread of the current process. This flag is mutually exclusive with <b>HWLOC_MEMBIND_PROCESS</b>.</dd> 
<dt><b><i>HWLOC_MEMBIND_STRICT </i></b></dt> 
<dd>Request strict binding from the OS. The function will fail if the binding can not be guaranteed / completely enforced.  </dd>
</dl>
<p>This flag has slightly different meanings depending on which function it is used with.</p>
<dl> 
<dt><b><i>HWLOC_MEMBIND_MIGRATE </i></b></dt> 
<dd>Migrate existing allocated memory. If the memory cannot be migrated and the <b>HWLOC_MEMBIND_STRICT</b> flag is passed, an error will be returned.</dd> 
<dt><b><i>HWLOC_MEMBIND_NOCPUBIND </i></b></dt> 
<dd>Avoid any effect on CPU binding. On some operating systems, some underlying memory binding functions also bind the application to the corresponding CPU(s). Using this flag will cause hwloc to avoid using OS functions that could potentially affect CPU bindings. Note, however, that using NOCPUBIND may reduce hwloc's overall memory binding support. Specifically: some of hwloc's memory binding functions may fail with errno set to ENOSYS when used with NOCPUBIND.</dd> 
<dt><b><i>HWLOC_MEMBIND_BYNODESET </i></b></dt> 
<dd>Consider the bitmap argument as a nodeset. The bitmap argument is considered a nodeset if this flag is given, or a cpuset otherwise by default.  </dd>
</dl>
<p>Memory binding by CPU set cannot work for CPU-less NUMA memory nodes. Binding by nodeset should therefore be preferred whenever possible.</p> <h3>enum <b>hwloc_membind_policy_t</b></h3>
<p>Memory binding policy. These constants can be used to choose the binding policy. Only one policy can be used at a time (i.e., the values cannot be OR'ed together).</p>

<p>Not all systems support all kinds of binding. <b>hwloc_topology_get_support()</b> may be used to query about the actual memory binding policy support in the currently used operating system. See the &quot;Detailed Description&quot; section of <b>Memory binding</b> for a description of errors that can occur.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_MEMBIND_DEFAULT </i></b></dt> 
<dd>Reset the memory allocation policy to the system default. Depending on the operating system, this may correspond to <b>HWLOC_MEMBIND_FIRSTTOUCH</b> (Linux, FreeBSD), or <b>HWLOC_MEMBIND_BIND</b> (AIX, HP-UX, Solaris, Windows). This policy is never returned by get membind functions. The nodeset argument is ignored.</dd> 
<dt><b><i>HWLOC_MEMBIND_FIRSTTOUCH </i></b></dt> 
<dd>Allocate each memory page individually on the local NUMA node of the thread that touches it. The given nodeset should usually be <b>hwloc_topology_get_topology_nodeset()</b> so that the touching thread may run and allocate on any node in the system.  </dd>
</dl>
<p>On AIX, if the nodeset is smaller, pages are allocated locally (if the local node is in the nodeset) or from a random non-local node (otherwise).</p>
<dl> 
<dt><b><i>HWLOC_MEMBIND_BIND </i></b></dt> 
<dd>Allocate memory on the specified nodes. The actual behavior may slightly vary between operating systems, especially when (some of) the requested nodes are full. On Linux, by default, the MPOL_PREFERRED_MANY (or MPOL_PREFERRED) policy is used. However, if the hwloc strict flag is also given, the Linux MPOL_BIND policy is rather used.</dd> 
<dt><b><i>HWLOC_MEMBIND_INTERLEAVE </i></b></dt> 
<dd>Allocate memory on the given nodes in an interleaved / round-robin manner. The precise layout of the memory across multiple NUMA nodes is OS/system specific. Interleaving can be useful when threads distributed across the specified NUMA nodes will all be accessing the whole memory range concurrently, since the interleave will then balance the memory references.</dd> 
<dt><b><i>HWLOC_MEMBIND_WEIGHTED_INTERLEAVE </i></b></dt> 
<dd>Allocate memory on the given nodes in an interleaved / weighted manner. The precise layout of the memory across multiple NUMA nodes is OS/system specific. Weighted interleaving can be useful when threads distributed across the specified NUMA nodes with different bandwidth capabilities will all be accessing the whole memory range concurrently, since the interleave will then balance the memory references.</dd> 
<dt><b><i>HWLOC_MEMBIND_NEXTTOUCH </i></b></dt> 
<dd>For each page bound with this policy, by next time it is touched (and next time only), it is moved from its current location to the local NUMA node of the thread where the memory reference occurred (if it needs to be moved at all).</dd> 
<dt><b><i>HWLOC_MEMBIND_MIXED </i></b></dt> 
<dd>Returned by get_membind() functions when multiple threads or parts of a memory area have differing memory binding policies. Also returned when binding is unknown because binding hooks are empty when the topology is loaded from XML without HWLOC_THISSYSTEM=1, etc.</dd>
</dl> <h2>Function Documentation</h2> <h3>void * hwloc_alloc (<b>hwloc_topology_t</b> topology, size_t len)</h3>
<p>Allocate some memory. This is equivalent to malloc(), except that it tries to allocate page-aligned memory from the OS.</p>

<p><b>Returns</b></p>
<p>a pointer to the allocated area, or NULL on error.</p>
<p><b>Note</b></p>
<p>The allocated memory should be freed with <b>hwloc_free()</b>.</p> <h3>void * hwloc_alloc_membind (<b>hwloc_topology_t</b> topology, size_t len, <b>hwloc_const_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> policy, int flags)</h3>
<p>Allocate some memory on NUMA memory nodes specified by set.</p>
<p><b>Returns</b></p>
<p>a pointer to the allocated area.</p>
<p>NULL with errno set to ENOSYS if the action is not supported and <b>HWLOC_MEMBIND_STRICT</b> is given.</p>

<p>NULL with errno set to EXDEV if the binding cannot be enforced and <b>HWLOC_MEMBIND_STRICT</b> is given.</p>

<p>NULL with errno set to ENOMEM if the memory allocation failed even before trying to bind.</p> <p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p><b>Note</b></p>
<p>The allocated memory should be freed with <b>hwloc_free()</b>.</p> <h3>void * hwloc_alloc_membind_policy (<b>hwloc_topology_t</b> topology, size_t len, <b>hwloc_const_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> policy, int flags) [inline]</h3>
<p>Allocate some memory on NUMA memory nodes specified by set. First, try to allocate properly with <b>hwloc_alloc_membind()</b>. On failure, the current process or thread memory binding policy is changed with <b>hwloc_set_membind()</b> before allocating memory. Thus this function works in more cases, at the expense of changing the current state (possibly affecting future allocations that would not specify any policy).</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p><b>Returns</b></p>
<p>a pointer to the allocated area, or NULL on error.</p> <h3>int hwloc_free (<b>hwloc_topology_t</b> topology, void * addr, size_t len)</h3>
<p>Free memory that was previously allocated by <b>hwloc_alloc()</b> or <b>hwloc_alloc_membind()</b>.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_get_area_membind (<b>hwloc_topology_t</b> topology, const void * addr, size_t len, <b>hwloc_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> * policy, int flags)</h3>
<p>Query the CPUs near the physical NUMA node(s) and binding policy of the memory identified by (addr, len ). The bitmap set (previously allocated by the caller) is filled with the memory area binding.</p>

<p>This function has two output parameters: set and policy. The values returned in these parameters depend on both the flags passed in and the memory binding policies and nodesets of the pages in the address range.</p>

<p>If <b>HWLOC_MEMBIND_STRICT</b> is specified, the target pages are first checked to see if they all have the same memory binding policy and nodeset. If they do not, -1 is returned and errno is set to EXDEV. If they are identical across all pages, the set and policy are returned in set and policy, respectively.</p>

<p>If <b>HWLOC_MEMBIND_STRICT</b> is not specified, the union of all NUMA node(s) containing pages in the address range is calculated. If all pages in the target have the same policy, it is returned in policy. Otherwise, policy is set to <b>HWLOC_MEMBIND_MIXED</b>.</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p>If any other flags are specified, -1 is returned and errno is set to EINVAL.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if len is 0.</p> <h3>int hwloc_get_area_memlocation (<b>hwloc_topology_t</b> topology, const void * addr, size_t len, <b>hwloc_bitmap_t</b> set, int flags)</h3>
<p>Get the NUMA nodes where memory identified by (addr, len ) is physically allocated. The bitmap set (previously allocated by the caller) is filled according to the NUMA nodes where the memory area pages are physically allocated. If no page is actually allocated yet, set may be empty.</p>

<p>If pages spread to multiple nodes, it is not specified whether they spread equitably, or whether most of them are on a single node, etc.</p>

<p>The operating system may move memory pages from one processor to another at any time according to their binding, so this function may return something that is already outdated.</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified in flags, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p>If len is 0, set is emptied.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_get_membind (<b>hwloc_topology_t</b> topology, <b>hwloc_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> * policy, int flags)</h3>
<p>Query the default memory binding policy and physical locality of the current process or thread. The bitmap set (previously allocated by the caller) is filled with the process or thread memory binding.</p>

<p>This function has two output parameters: set and policy. The values returned in these parameters depend on both the flags passed in and the current memory binding policies and nodesets in the queried target.</p>

<p>Passing the <b>HWLOC_MEMBIND_PROCESS</b> flag specifies that the query target is the current policies and nodesets for all the threads in the current process. Passing <b>HWLOC_MEMBIND_THREAD</b> specifies that the query target is the current policy and nodeset for only the thread invoking this function.</p>

<p>If neither of these flags are passed (which is the most portable method), the process is assumed to be single threaded. This allows hwloc to use either process-based OS functions or thread-based OS functions, depending on which are available.</p>

<p><b>HWLOC_MEMBIND_STRICT</b> is only meaningful when <b>HWLOC_MEMBIND_PROCESS</b> is also specified. In this case, hwloc will check the default memory policies and nodesets for all threads in the process. If they are not identical, -1 is returned and errno is set to EXDEV. If they are identical, the values are returned in set and policy.</p>

<p>Otherwise, if <b>HWLOC_MEMBIND_PROCESS</b> is specified (and <b>HWLOC_MEMBIND_STRICT</b> is <i>not</i> specified), the default set from each thread is logically OR'ed together. If all threads' default policies are the same, policy is set to that policy. If they are different, policy is set to <b>HWLOC_MEMBIND_MIXED</b>.</p>

<p>In the <b>HWLOC_MEMBIND_THREAD</b> case (or when neither <b>HWLOC_MEMBIND_PROCESS</b> or <b>HWLOC_MEMBIND_THREAD</b> is specified), there is only one set and policy; they are returned in set and policy, respectively.</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p>If any other flags are specified, -1 is returned and errno is set to EINVAL.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_get_proc_membind (<b>hwloc_topology_t</b> topology, hwloc_pid_t pid, <b>hwloc_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> * policy, int flags)</h3>
<p>Query the default memory binding policy and physical locality of the specified process. The bitmap set (previously allocated by the caller) is filled with the process memory binding.</p>

<p>This function has two output parameters: set and policy. The values returned in these parameters depend on both the flags passed in and the current memory binding policies and nodesets in the queried target.</p>

<p>Passing the <b>HWLOC_MEMBIND_PROCESS</b> flag specifies that the query target is the current policies and nodesets for all the threads in the specified process. If <b>HWLOC_MEMBIND_PROCESS</b> is not specified (which is the most portable method), the process is assumed to be single threaded. This allows hwloc to use either process-based OS functions or thread-based OS functions, depending on which are available.</p>

<p>Note that it does not make sense to pass <b>HWLOC_MEMBIND_THREAD</b> to this function.</p>

<p>If <b>HWLOC_MEMBIND_STRICT</b> is specified, hwloc will check the default memory policies and nodesets for all threads in the specified process. If they are not identical, -1 is returned and errno is set to EXDEV. If they are identical, the values are returned in set and policy.</p>

<p>Otherwise, set is set to the logical OR of all threads' default set. If all threads' default policies are the same, policy is set to that policy. If they are different, policy is set to <b>HWLOC_MEMBIND_MIXED</b>.</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p>If any other flags are specified, -1 is returned and errno is set to EINVAL.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>hwloc_pid_t is pid_t on Unix platforms, and HANDLE on native Windows platforms.</p> <h3>int hwloc_set_area_membind (<b>hwloc_topology_t</b> topology, const void * addr, size_t len, <b>hwloc_const_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> policy, int flags)</h3>
<p>Bind the already-allocated memory identified by (addr, len) to the NUMA node(s) specified by set. If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p><b>Returns</b></p>
<p>0 on success or if len is 0.</p>
<p>-1 with errno set to ENOSYS if the action is not supported.</p>

<p>-1 with errno set to EXDEV if the binding cannot be enforced.</p> <h3>int hwloc_set_membind (<b>hwloc_topology_t</b> topology, <b>hwloc_const_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> policy, int flags)</h3>
<p>Set the default memory binding policy of the current process or thread to prefer the NUMA node(s) specified by set. If neither <b>HWLOC_MEMBIND_PROCESS</b> nor <b>HWLOC_MEMBIND_THREAD</b> is specified, the current process is assumed to be single-threaded. This is the most portable form as it permits hwloc to use either process-based OS functions or thread-based OS functions, depending on which are available.</p>

<p>If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOSYS if the action is not supported.</p>

<p>-1 with errno set to EXDEV if the binding cannot be enforced.</p> <h3>int hwloc_set_proc_membind (<b>hwloc_topology_t</b> topology, hwloc_pid_t pid, <b>hwloc_const_bitmap_t</b> set, <b>hwloc_membind_policy_t</b> policy, int flags)</h3>
<p>Set the default memory binding policy of the specified process to prefer the NUMA node(s) specified by set. If <b>HWLOC_MEMBIND_BYNODESET</b> is specified, set is considered a nodeset. Otherwise it's a cpuset.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOSYS if the action is not supported.</p>

<p>-1 with errno set to EXDEV if the binding cannot be enforced.</p> <p><b>Note</b></p>
<p>hwloc_pid_t is pid_t on Unix platforms, and HANDLE on native Windows platforms.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
