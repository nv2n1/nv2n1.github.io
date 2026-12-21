---

title: "set_mempolicy(2)"
name: "set_mempolicy"
section: "2"
letter: "s"
url: "/docs/linux/man/2-set_mempolicy/"
description: "set_mempolicy – set default NUMA memory policy for a thread and its children"
---

<p>set_mempolicy – set default NUMA memory policy for a thread and its children</p> <h2>LIBRARY</h2>
<p>NUMA (Non-Uniform Memory Access) policy library (<i>libnuma</i>, <i>-lnuma</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;numaif.h&gt;
long set_mempolicy(int mode, const unsigned long *nodemask,
                   unsigned long maxnode);</code></pre><h2>DESCRIPTION</h2>
<p><b>set_mempolicy</b>() sets the NUMA memory policy of the calling thread, which consists of a policy mode and zero or more nodes, to the values specified by the <i>mode</i>, <i>nodemask</i>, and <i>maxnode</i> arguments.</p>
<p>A NUMA machine has different memory controllers with different distances to specific CPUs. The memory policy defines from which node memory is allocated for the thread.</p>
<p>This system call defines the default policy for the thread. The thread policy governs allocation of pages in the process's address space outside of memory ranges controlled by a more specific policy set by <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2). The thread default policy also controls allocation of any pages for memory-mapped files mapped using the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) call with the <b>MAP_PRIVATE</b> flag and that are only read (loaded) from by the thread and of memory-mapped files mapped using the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) call with the <b>MAP_SHARED</b> flag, regardless of the access type. The policy is applied only when a new page is allocated for the thread. For anonymous memory this is when the page is first touched by the thread.</p>
<p>The <i>mode</i> argument must specify one of <b>MPOL_DEFAULT</b>, <b>MPOL_BIND</b>, <b>MPOL_INTERLEAVE</b>, <b>MPOL_WEIGHTED_INTERLEAVE</b>, <b>MPOL_PREFERRED</b>, <b>MPOL_PREFERRED_MANY</b>, or <b>MPOL_LOCAL</b> (which are described in detail below). All modes except <b>MPOL_DEFAULT</b> require the caller to specify the node or nodes to which the mode applies, via the <i>nodemask</i> argument.</p>
<p>The <i>mode</i> argument may also include an optional <i>mode flag</i>. The supported <i>mode flags</i> are:</p>
<dl> 
<dt><b>MPOL_F_NUMA_BALANCING</b> (since Linux 5.12)</dt> 
<dd>When <i>mode</i> is <b>MPOL_BIND</b>, enable the kernel NUMA balancing for the task if it is supported by the kernel. If the flag isn't supported by the kernel, or is used with <i>mode</i> other than <b>MPOL_BIND</b>, -1 is returned and <i>errno</i> is set to <b>EINVAL</b>.</dd> 
<dt><b>MPOL_F_RELATIVE_NODES</b> (since Linux 2.6.26)</dt> 
<dd>A nonempty <i>nodemask</i> specifies node IDs that are relative to the set of node IDs allowed by the process's current cpuset.</dd> 
<dt><b>MPOL_F_STATIC_NODES</b> (since Linux 2.6.26)</dt> 
<dd>A nonempty <i>nodemask</i> specifies physical node IDs. Linux will not remap the <i>nodemask</i> when the process moves to a different cpuset context, nor when the set of nodes allowed by the process's current cpuset context changes.</dd>
</dl>
<p><i>nodemask</i> points to a bit mask of node IDs that contains up to <i>maxnode</i> bits. The bit mask size is rounded to the next multiple of <i>sizeof(unsigned long)</i>, but the kernel will use bits only up to <i>maxnode</i>. A NULL value of <i>nodemask</i> or a <i>maxnode</i> value of zero specifies the empty set of nodes. If the value of <i>maxnode</i> is zero, the <i>nodemask</i> argument is ignored.</p>
<p>Where a <i>nodemask</i> is required, it must contain at least one node that is on-line, allowed by the process's current cpuset context, (unless the <b>MPOL_F_STATIC_NODES</b> mode flag is specified), and contains memory. If the <b>MPOL_F_STATIC_NODES</b> is set in <i>mode</i> and a required <i>nodemask</i> contains no nodes that are allowed by the process's current cpuset context, the memory policy reverts to <i>local allocation</i>. This effectively overrides the specified policy until the process's cpuset context includes one or more of the nodes specified by <i>nodemask</i>.</p>
<p>The <i>mode</i> argument must include one of the following values:</p>
<dl> 
<dt><b>MPOL_DEFAULT</b></dt> 
<dd>This mode specifies that any nondefault thread memory policy be removed, so that the memory policy &quot;falls back&quot; to the system default policy. The system default policy is &quot;local allocation&quot;—that is, allocate memory on the node of the CPU that triggered the allocation. <i>nodemask</i> must be specified as NULL. If the &quot;local node&quot; contains no free memory, the system will attempt to allocate memory from a &quot;near by&quot; node.</dd> 
<dt><b>MPOL_BIND</b></dt> 
<dd>This mode defines a strict policy that restricts memory allocation to the nodes specified in <i>nodemask</i>. If <i>nodemask</i> specifies more than one node, page allocations will come from the node with the lowest numeric node ID first, until that node contains no free memory. Allocations will then come from the node with the next highest node ID specified in <i>nodemask</i> and so forth, until none of the specified nodes contain free memory. Pages will not be allocated from any node not specified in the <i>nodemask</i>.</dd> 
<dt><b>MPOL_INTERLEAVE</b></dt> 
<dd>This mode interleaves page allocations across the nodes specified in <i>nodemask</i> in numeric node ID order. This optimizes for bandwidth instead of latency by spreading out pages and memory accesses to those pages across multiple nodes. However, accesses to a single page will still be limited to the memory bandwidth of a single node.</dd> 
<dt><b>MPOL_WEIGHTED_INTERLEAVE</b> (since Linux 6.9)</dt> 
<dd>This mode interleaves page allocations across the nodes specified in <i>nodemask</i> according to the weights in <i>/sys/kernel/mm/mempolicy/weighted_interleave</i>. For example, if bits 0, 2, and 5 are set in <i>nodemask</i>, and the contents of <i>/sys/kernel/mm/mempolicy/weighted_interleave/node0</i>, <i>/sys/</i>...<i>/node2</i>, and <i>/sys/</i>...<i>/node5</i> are 4, 7, and 9, respectively, then pages in this region will be allocated on nodes 0, 2, and 5 in a 4:7:9 ratio.</dd> 
<dt><b>MPOL_PREFERRED</b></dt> 
<dd>This mode sets the preferred node for allocation. The kernel will try to allocate pages from this node first and fall back to &quot;near by&quot; nodes if the preferred node is low on free memory. If <i>nodemask</i> specifies more than one node ID, the first node in the mask will be selected as the preferred node. If the <i>nodemask</i> and <i>maxnode</i> arguments specify the empty set, then the policy specifies &quot;local allocation&quot; (like the system default policy discussed above).</dd> 
<dt><b>MPOL_PREFERRED_MANY</b> (since Linux 5.15)</dt> 
<dd>This mode specifies a preference for nodes from which the kernel will try to allocate from. This differs from <b>MPOL_PREFERRED</b> in that it accepts a set of nodes versus a single node. This policy is intended to benefit page allocations where specific memory types (i.e., non-volatile, high-bandwidth, or accelerator memory) are of greater importance than node location.</dd> 
<dt><b>MPOL_LOCAL</b> (since Linux 3.8)</dt> 
<dd>This mode specifies &quot;local allocation&quot;; the memory is allocated on the node of the CPU that triggered the allocation (the &quot;local node&quot;). The <i>nodemask</i> and <i>maxnode</i> arguments must specify the empty set. If the &quot;local node&quot; is low on free memory, the kernel will try to allocate memory from other nodes. The kernel will allocate memory from the &quot;local node&quot; whenever memory for this node is available. If the &quot;local node&quot; is not allowed by the process's current cpuset context, the kernel will try to allocate memory from other nodes. The kernel will allocate memory from the &quot;local node&quot; whenever it becomes allowed by the process's current cpuset context.</dd>
</dl>
<p>The thread memory policy is preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), and is inherited by child threads created using <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) or <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>set_mempolicy</b>() returns 0; on error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Part of all of the memory range specified by <i>nodemask</i> and <i>maxnode</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mode</i> is invalid. Or, <i>mode</i> is <b>MPOL_DEFAULT</b> and <i>nodemask</i> is nonempty, or <i>mode</i> is <b>MPOL_BIND</b> or <b>MPOL_INTERLEAVE</b> and <i>nodemask</i> is empty. Or, <i>maxnode</i> specifies more than a page worth of bits. Or, <i>nodemask</i> specifies one or more node IDs that are greater than the maximum supported node ID. Or, none of the node IDs specified by <i>nodemask</i> are on-line and allowed by the process's current cpuset context, or none of the specified nodes contain memory. Or, the <i>mode</i> argument specified both <b>MPOL_F_STATIC_NODES</b> and <b>MPOL_F_RELATIVE_NODES</b>. Or, the <b>MPOL_F_NUMA_BALANCING</b> isn't supported by the kernel, or is used with <i>mode</i> other than <b>MPOL_BIND</b>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.7.</p> <h2>NOTES</h2>
<p>Memory policy is not remembered if the page is swapped out. When such a page is paged back in, it will use the policy of the thread or memory range that is in effect at the time the page is allocated.</p>
<p>For information on library support, see <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-get_mempolicy/">get_mempolicy</a></b>(2), <b><a href="/docs/linux/man/2-getcpu/">getcpu</a></b>(2), <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-numa/">numa</a></b>(3), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7), <b><a href="/docs/linux/man/8-numactl/">numactl</a></b>(8)</p>
