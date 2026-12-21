---

title: "get_mempolicy(2)"
name: "get_mempolicy"
section: "2"
letter: "g"
url: "/docs/linux/man/2-get_mempolicy/"
description: "get_mempolicy – retrieve NUMA memory policy for a thread"
---

<p>get_mempolicy – retrieve NUMA memory policy for a thread</p> <h2>LIBRARY</h2>
<p>NUMA (Non-Uniform Memory Access) policy library (<i>libnuma</i>, <i>-lnuma</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;numaif.h&gt;
long get_mempolicy(unsigned long maxnode;
                   int *mode,
                   unsigned long nodemask[(maxnode + ULONG_WIDTH - 1)
                                          / ULONG_WIDTH],
                   unsigned long maxnode, void *addr,
                   unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>get_mempolicy</b>() retrieves the NUMA policy of the calling thread or of a memory address, depending on the setting of <i>flags</i>.</p>
<p>A NUMA machine has different memory controllers with different distances to specific CPUs. The memory policy defines from which node memory is allocated for the thread.</p>
<p>If <i>flags</i> is specified as 0, then information about the calling thread's default policy (as set by <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2)) is returned, in the buffers pointed to by <i>mode</i> and <i>nodemask</i>. The value returned in these arguments may be used to restore the thread's policy to its state at the time of the call to <b>get_mempolicy</b>() using <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2). When <i>flags</i> is 0, <i>addr</i> must be specified as NULL.</p>
<p>If <i>flags</i> specifies <b>MPOL_F_MEMS_ALLOWED</b> (available since Linux 2.6.24), the <i>mode</i> argument is ignored and the set of nodes (memories) that the thread is allowed to specify in subsequent calls to <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2) or <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2) (in the absence of any <i>mode flags</i>) is returned in <i>nodemask</i>. It is not permitted to combine <b>MPOL_F_MEMS_ALLOWED</b> with either <b>MPOL_F_ADDR</b> or <b>MPOL_F_NODE</b>.</p>
<p>If <i>flags</i> specifies <b>MPOL_F_ADDR</b>, then information is returned about the policy governing the memory address given in <i>addr</i>. This policy may be different from the thread's default policy if <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2) or one of the helper functions described in <b><a href="/docs/linux/man/3-numa/">numa</a></b>(3) has been used to establish a policy for the memory range containing <i>addr</i>.</p>
<p>If the <i>mode</i> argument is not NULL, then <b>get_mempolicy</b>() will store the policy mode and any optional <i>mode flags</i> of the requested NUMA policy in the location pointed to by this argument. If <i>nodemask</i> is not NULL, then the nodemask associated with the policy will be stored in the location pointed to by this argument. <i>maxnode</i> specifies the number of node IDs that can be stored into <i>nodemask</i>—that is, the maximum node ID plus one. The value specified by <i>maxnode</i> is always rounded to a multiple of <i>sizeof(unsigned long)*8</i>.</p>
<p>If <i>flags</i> specifies both <b>MPOL_F_NODE</b> and <b>MPOL_F_ADDR</b>, <b>get_mempolicy</b>() will return the node ID of the node on which the address <i>addr</i> is allocated into the location pointed to by <i>mode</i>. If no page has yet been allocated for the specified address, <b>get_mempolicy</b>() will allocate a page as if the thread had performed a read (load) access to that address, and return the ID of the node where that page was allocated.</p>
<p>If <i>flags</i> specifies <b>MPOL_F_NODE</b>, but not <b>MPOL_F_ADDR</b>, and the thread's current policy is <b>MPOL_INTERLEAVE</b> or <b>MPOL_WEIGHTED_INTERLEAVE</b>, then <b>get_mempolicy</b>() will return in the location pointed to by a non-NULL <i>mode</i> argument, the node ID of the next node that will be used for interleaving of internal kernel pages allocated on behalf of the thread. These allocations include pages for memory-mapped files in process memory ranges mapped using the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) call with the <b>MAP_PRIVATE</b> flag for read accesses, and in memory ranges mapped with the <b>MAP_SHARED</b> flag for all accesses.</p>
<p>Other flag values are reserved.</p>
<p>For an overview of the possible policies see <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>get_mempolicy</b>() returns 0; on error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Part of all of the memory range specified by <i>nodemask</i> and <i>maxnode</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>maxnode</i> is less than the number of node IDs supported by the system. Or <i>flags</i> specified values other than <b>MPOL_F_NODE</b> or <b>MPOL_F_ADDR</b>; or <i>flags</i> specified <b>MPOL_F_ADDR</b> and <i>addr</i> is NULL, or <i>flags</i> did not specify <b>MPOL_F_ADDR</b> and <i>addr</i> is not NULL. Or, <i>flags</i> specified <b>MPOL_F_NODE</b> but not <b>MPOL_F_ADDR</b> and the current thread policy is neither <b>MPOL_INTERLEAVE</b> nor <b>MPOL_WEIGHTED_INTERLEAVE</b>. Or, <i>flags</i> specified <b>MPOL_F_MEMS_ALLOWED</b> with either <b>MPOL_F_ADDR</b> or <b>MPOL_F_NODE</b>. (And there are other <b>EINVAL</b> cases.)</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.7.</p> <h2>NOTES</h2>
<p>For information on library support, see <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getcpu/">getcpu</a></b>(2), <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2), <b><a href="/docs/linux/man/3-numa/">numa</a></b>(3), <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7), <b><a href="/docs/linux/man/8-numactl/">numactl</a></b>(8)</p>
