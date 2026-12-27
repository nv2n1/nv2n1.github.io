---
title: "memhog(8)"
name: "memhog"
section: "8"
letter: "m"
url: "/docs/linux/man/8-memhog/"
description: "memhog – Allocates memory with policy for testing"
---

<p>memhog – Allocates memory with policy for testing</p> <h2>SYNOPSIS</h2>
<pre><code>memhog [ -r&lt;NUM&gt; ] [ size kmg ] [ policy nodeset ] [ -f&lt;filename&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>memhog</b> mmaps a memory region for a given size and sets the numa policy (if specified). It then updates the memory region for the given number of iterations using memset.</p>
<table> <tr> <td>-r&lt;num&gt;</td> <td>Repeat memset NUM times</td> </tr> <tr> <td>-f&lt;file&gt;</td> <td>Open file for mmap backing</td> </tr> <tr> <td>-H</td> <td>Disable transparent hugepages</td> </tr> <tr> <td>-size</td> <td>Allocation size in bytes, may have case-insensitive order </td> </tr> <tr> <td></td> <td>suffix (G=gigabyte, M=megabyte, K=kilobyte)</td> </tr>
</table>
<p>Supported numa-policies:</p>
<dl> 
<dt><b>interleave</b></dt> 
<dd>Memory will be allocated using round robin on nodes. When memory cannot be allocated on the current interleave, target fall back to other nodes. Multiple nodes may be specified.</dd> 
<dt><b>membind</b></dt> 
<dd>Only allocate memory from nodes. Allocation will fail when there is not enough memory available on these nodes. Multiple nodes may be specified.</dd> 
<dt><b>preferred</b></dt> 
<dd>Preferably allocate memory on node, but if memory cannot be allocated there fall back to other nodes. This option takes only a single node number.</dd> 
<dt><b>default</b></dt> 
<dd>Memory will be allocated on the local node (the node the thread is running on)  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt># Allocate a 1G region, mmap backed by memhog.mmap file, membind to node 0, repeat test 6 times</dt> 
<dd>memhog -r6 1G --membind 0 -fmemhog.mmap</dd> 
<dt># Allocate a 1G region, interleave across nodes 0,1,2,3, repeat test 4 times</dt> 
<dd>memhog -r4 1G --interleave 0-3</dd> 
<dt># Allocate a 1G region, (implicit) default policy, repeat test 8 times</dt> 
<dd>memhog -r8 1G  </dd>
</dl> <h2>AUTHORS</h2>
<p>Andi Kleen (ak@suse.de)</p>
 <h2>LICENSE</h2>
<p>GPL v2</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/3-memset/">memset</a>(3), <a href="/docs/linux/man/8-numactl/">numactl</a>(8), <a href="/docs/linux/man/8-numastat/">numastat</a>(8)</i></p>
