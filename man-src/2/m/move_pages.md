---

title: "move_pages(2)"
name: "move_pages"
section: "2"
letter: "m"
url: "/docs/linux/man/2-move_pages/"
description: "move_pages – move individual pages of a process to another node"
---

<p>move_pages – move individual pages of a process to another node</p> <h2>LIBRARY</h2>
<p>NUMA (Non-Uniform Memory Access) policy library (<i>libnuma</i>, <i>-lnuma</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;numaif.h&gt;
long move_pages(int pid, unsigned long count, void *pages[count],
                const int nodes[count], int status[count],
                int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>move_pages</b>() moves the specified <i>pages</i> of the process <i>pid</i> to the memory nodes specified by <i>nodes</i>. The result of the move is reflected in <i>status</i>. The <i>flags</i> indicate constraints on the pages to be moved.</p>
<p><i>pid</i> is the ID of the process in which pages are to be moved. If <i>pid</i> is 0, then <b>move_pages</b>() moves pages of the calling process.</p>
<p>To move pages in another process requires the following privileges:</p>
<dl> 
<dt>•</dt> 
<dd>Up to and including Linux 4.12: the caller must be privileged (<b>CAP_SYS_NICE</b>) or the real or effective user ID of the calling process must match the real or saved-set user ID of the target process.</dd> 
<dt>•</dt> 
<dd>The older rules allowed the caller to discover various virtual address choices made by the kernel that could lead to the defeat of address-space-layout randomization for a process owned by the same UID as the caller, the rules were changed starting with Linux 4.13. Since Linux 4.13, permission is governed by a ptrace access mode <b>PTRACE_MODE_READ_REALCREDS</b> check with respect to the target process; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd>
</dl>
<p><i>count</i> is the number of pages to move. It defines the size of the three arrays <i>pages</i>, <i>nodes</i>, and <i>status</i>.</p>
<p><i>pages</i> is an array of pointers to the pages that should be moved. These are pointers that should be aligned to page boundaries. Addresses are specified as seen by the process specified by <i>pid</i>.</p>
<p><i>nodes</i> is an array of integers that specify the desired location for each page. Each element in the array is a node number. <i>nodes</i> can also be NULL, in which case <b>move_pages</b>() does not move any pages but instead will return the node where each page currently resides, in the <i>status</i> array. Obtaining the status of each page may be necessary to determine pages that need to be moved.</p>
<p><i>status</i> is an array of integers that return the status of each page. The array contains valid values only if <b>move_pages</b>() did not return an error. Preinitialization of the array to a value which cannot represent a real numa node or valid error of status array could help to identify pages that have been migrated.</p>
<p><i>flags</i> specify what types of pages to move. <b>MPOL_MF_MOVE</b> means that only pages that are in exclusive use by the process are to be moved. <b>MPOL_MF_MOVE_ALL</b> means that pages shared between multiple processes can also be moved. The process must be privileged (<b>CAP_SYS_NICE</b>) to use <b>MPOL_MF_MOVE_ALL</b>.</p> <h3>Page states in the status array</h3>
<p>The following values can be returned in each element of the <i>status</i> array.</p>
<dl> 
<dt><b>0..MAX_NUMNODES</b></dt> 
<dd>Identifies the node on which the page resides.</dd> 
<dt><b>-EACCES</b></dt> 
<dd>The page is mapped by multiple processes and can be moved only if <b>MPOL_MF_MOVE_ALL</b> is specified.</dd> 
<dt><b>-EBUSY</b></dt> 
<dd>The page is currently busy and cannot be moved. Try again later. This occurs if a page is undergoing I/O or another kernel subsystem is holding a reference to the page.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>This is a zero page or the memory area is not mapped by the process.</dd> 
<dt><b>-EIO</b></dt> 
<dd>Unable to write back a page. The page has to be written back in order to move it since the page is dirty and the filesystem does not provide a migration function that would allow the move of dirty pages.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>A dirty page cannot be moved. The filesystem does not provide a migration function and has no ability to write back pages.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd>The page is not present.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Unable to allocate memory on target node.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success <b>move_pages</b>() returns zero. On error, it returns -1, and sets <i>errno</i> to indicate the error. If positive value is returned, it is the number of nonmigrated pages.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>Positive value</b></dt> 
<dd>The number of nonmigrated pages if they were the result of nonfatal reasons (since Linux 4.17).</dd> 
<dt><b>E2BIG</b></dt> 
<dd>Too many pages to move. Since Linux 2.6.29, the kernel no longer generates this error.</dd> 
<dt><b>EACCES</b></dt> 
<dd>One of the target nodes is not allowed by the current cpuset.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Parameter array could not be accessed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Flags other than <b>MPOL_MF_MOVE</b> and <b>MPOL_MF_MOVE_ALL</b> was specified or an attempt was made to migrate pages of a kernel thread.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>One of the target nodes is not online.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller specified <b>MPOL_MF_MOVE_ALL</b> without sufficient privileges (<b>CAP_SYS_NICE</b>). Or, the caller attempted to move pages of a process belonging to another user but did not have privilege to do so (<b>CAP_SYS_NICE</b>).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>Process does not exist.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.18.</p> <h2>NOTES</h2>
<p>For information on library support, see <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7).</p>
<p>Use <b><a href="/docs/linux/man/2-get_mempolicy/">get_mempolicy</a></b>(2) with the <b>MPOL_F_MEMS_ALLOWED</b> flag to obtain the set of nodes that are allowed by the current cpuset. Note that this information is subject to change at any time by manual or automatic reconfiguration of the cpuset.</p>
<p>Use of this function may result in pages whose location (node) violates the memory policy established for the specified addresses (See <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2)) and/or the specified process (See <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2)). That is, memory policy does not constrain the destination nodes used by <b>move_pages</b>().</p>
<p>The <i>&lt;numaif.h&gt;</i> header is not included with glibc, but requires installing <i>libnuma-devel</i> or a similar package.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-get_mempolicy/">get_mempolicy</a></b>(2), <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2), <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2), <b><a href="/docs/linux/man/3-numa/">numa</a></b>(3), <b><a href="/docs/linux/man/5-numa_maps/">numa_maps</a></b>(5), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-numa/">numa</a></b>(7), <b><a href="/docs/linux/man/8-migratepages/">migratepages</a></b>(8), <b><a href="/docs/linux/man/8-numastat/">numastat</a></b>(8)</p>
