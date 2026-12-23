---
title: "proc_meminfo(5)"
name: "proc_meminfo"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_meminfo/"
description: "/proc/meminfo – memory usage"
---

<p>/proc/meminfo – memory usage</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/meminfo</i></dt> 
<dd>This file reports statistics about memory usage on the system. It is used by <b><a href="/docs/linux/man/1-free/">free</a></b>(1) to report the amount of free and used memory (both physical and swap) on the system as well as the shared memory and buffers used by the kernel. Each line of the file consists of a parameter name, followed by a colon, the value of the parameter, and an option unit of measurement (e.g., &quot;kB&quot;). The list below describes the parameter names and the format specifier required to read the field value. Except as noted below, all of the fields have been present since at least Linux 2.6.0. Some fields are displayed only if the kernel was configured with various options; those dependencies are noted in the list.</dd>
</dl> <dl> 
<dt><i>MemTotal</i> %lu</dt> 
<dd>Total usable RAM (i.e., physical RAM minus a few reserved bits and the kernel binary code).</dd> 
<dt><i>MemFree</i> %lu</dt> 
<dd>The sum of <i>LowFree</i>+<i>HighFree</i>.</dd> 
<dt><i>MemAvailable</i> %lu (since Linux 3.14)</dt> 
<dd>An estimate of how much memory is available for starting new applications, without swapping.</dd> 
<dt><i>Buffers</i> %lu</dt> 
<dd>Relatively temporary storage for raw disk blocks that shouldn't get tremendously large (20 MB or so).</dd> 
<dt><i>Cached</i> %lu</dt> 
<dd>In-memory cache for files read from the disk (the page cache). Doesn't include <i>SwapCached</i>.</dd> 
<dt><i>SwapCached</i> %lu</dt> 
<dd>Memory that once was swapped out, is swapped back in but still also is in the swap file. (If memory pressure is high, these pages don't need to be swapped out again because they are already in the swap file. This saves I/O.)</dd> 
<dt><i>Active</i> %lu</dt> 
<dd>Memory that has been used more recently and usually not reclaimed unless absolutely necessary.</dd> 
<dt><i>Inactive</i> %lu</dt> 
<dd>Memory which has been less recently used. It is more eligible to be reclaimed for other purposes.</dd> 
<dt><i>Active(anon)</i> %lu (since Linux 2.6.28)</dt> 
<dd>[To be documented.]</dd> 
<dt><i>Inactive(anon)</i> %lu (since Linux 2.6.28)</dt> 
<dd>[To be documented.]</dd> 
<dt><i>Active(file)</i> %lu (since Linux 2.6.28)</dt> 
<dd>[To be documented.]</dd> 
<dt><i>Inactive(file)</i> %lu (since Linux 2.6.28)</dt> 
<dd>[To be documented.]</dd> 
<dt><i>Unevictable</i> %lu (since Linux 2.6.28)</dt> 
<dd>(From Linux 2.6.28 to Linux 2.6.30, <b>CONFIG_UNEVICTABLE_LRU</b> was required.) [To be documented.]</dd> 
<dt><i>Mlocked</i> %lu (since Linux 2.6.28)</dt> 
<dd>(From Linux 2.6.28 to Linux 2.6.30, <b>CONFIG_UNEVICTABLE_LRU</b> was required.) [To be documented.]</dd> 
<dt><i>HighTotal</i> %lu</dt> 
<dd>(Starting with Linux 2.6.19, <b>CONFIG_HIGHMEM</b> is required.) Total amount of highmem. Highmem is all memory above ~860 MB of physical memory. Highmem areas are for use by user-space programs, or for the page cache. The kernel must use tricks to access this memory, making it slower to access than lowmem.</dd> 
<dt><i>HighFree</i> %lu</dt> 
<dd>(Starting with Linux 2.6.19, <b>CONFIG_HIGHMEM</b> is required.) Amount of free highmem.</dd> 
<dt><i>LowTotal</i> %lu</dt> 
<dd>(Starting with Linux 2.6.19, <b>CONFIG_HIGHMEM</b> is required.) Total amount of lowmem. Lowmem is memory which can be used for everything that highmem can be used for, but it is also available for the kernel's use for its own data structures. Among many other things, it is where everything from <i>Slab</i> is allocated. Bad things happen when you're out of lowmem.</dd> 
<dt><i>LowFree</i> %lu</dt> 
<dd>(Starting with Linux 2.6.19, <b>CONFIG_HIGHMEM</b> is required.) Amount of free lowmem.</dd> 
<dt><i>MmapCopy</i> %lu (since Linux 2.6.29)</dt> 
<dd>(<b>CONFIG_MMU</b> is required.) [To be documented.]</dd> 
<dt><i>SwapTotal</i> %lu</dt> 
<dd>Total amount of swap space available.</dd> 
<dt><i>SwapFree</i> %lu</dt> 
<dd>Amount of swap space that is currently unused.</dd> 
<dt><i>Dirty</i> %lu</dt> 
<dd>Memory which is waiting to get written back to the disk.</dd> 
<dt><i>Writeback</i> %lu</dt> 
<dd>Memory which is actively being written back to the disk.</dd> 
<dt><i>AnonPages</i> %lu (since Linux 2.6.18)</dt> 
<dd>Non-file backed pages mapped into user-space page tables.</dd> 
<dt><i>Mapped</i> %lu</dt> 
<dd>Files which have been mapped into memory (with <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)), such as libraries.</dd> 
<dt><i>Shmem</i> %lu (since Linux 2.6.32)</dt> 
<dd>Amount of memory consumed in <b>tmpfs</b>(5) filesystems, System V, and POSIX shared memory, as well as shared anonymous mappings (<i>MAP_SHARED|MAP_ANONYMOUS</i>).</dd> 
<dt><i>KReclaimable</i> %lu (since Linux 4.20)</dt> 
<dd>Kernel allocations that the kernel will attempt to reclaim under memory pressure. Includes <i>SReclaimable</i> (below), and other direct allocations with a shrinker.</dd> 
<dt><i>Slab</i> %lu</dt> 
<dd>In-kernel data structures cache. (See <b><a href="/docs/linux/man/5-slabinfo/">slabinfo</a></b>(5).)</dd> 
<dt><i>SReclaimable</i> %lu (since Linux 2.6.19)</dt> 
<dd>Part of <i>Slab</i>, that might be reclaimed, such as caches.</dd> 
<dt><i>SUnreclaim</i> %lu (since Linux 2.6.19)</dt> 
<dd>Part of <i>Slab</i>, that cannot be reclaimed on memory pressure.</dd> 
<dt><i>KernelStack</i> %lu (since Linux 2.6.32)</dt> 
<dd>Amount of memory allocated to kernel stacks.</dd> 
<dt><i>PageTables</i> %lu (since Linux 2.6.18)</dt> 
<dd>Amount of memory dedicated to the lowest level of page tables.</dd> 
<dt><i>Quicklists</i> %lu (since Linux 2.6.27)</dt> 
<dd>(<b>CONFIG_QUICKLIST</b> is required.) [To be documented.]</dd> 
<dt><i>NFS_Unstable</i> %lu (since Linux 2.6.18)</dt> 
<dd>NFS pages sent to the server, but not yet committed to stable storage.</dd> 
<dt><i>Bounce</i> %lu (since Linux 2.6.18)</dt> 
<dd>Memory used for block device &quot;bounce buffers&quot;.</dd> 
<dt><i>WritebackTmp</i> %lu (since Linux 2.6.26)</dt> 
<dd>Memory used by FUSE for temporary writeback buffers.</dd> 
<dt><i>CommitLimit</i> %lu (since Linux 2.6.10)</dt> 
<dd>This is the total amount of memory currently available to be allocated on the system, expressed in kilobytes. This limit is adhered to only if strict overcommit accounting is enabled (mode 2 in <i>/proc/sys/vm/overcommit_memory</i>). The limit is calculated according to the formula described under <i>/proc/sys/vm/overcommit_memory</i>. For further details, see the kernel source file <i>Documentation/vm/overcommit-accounting.rst</i>.</dd> 
<dt><i>Committed_AS</i> %lu</dt> 
<dd>The amount of memory presently allocated on the system. The committed memory is a sum of all of the memory which has been allocated by processes, even if it has not been &quot;used&quot; by them as of yet. A process which allocates 1 GB of memory (using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or similar), but touches only 300 MB of that memory will show up as using only 300 MB of memory even if it has the address space allocated for the entire 1 GB.</dd>
<dd>This 1 GB is memory which has been &quot;committed&quot; to by the VM and can be used at any time by the allocating application. With strict overcommit enabled on the system (mode 2 in <i>/proc/sys/vm/overcommit_memory</i>), allocations which would exceed the <i>CommitLimit</i> will not be permitted. This is useful if one needs to guarantee that processes will not fail due to lack of memory once that memory has been successfully allocated.</dd></dl>
<dl> 
<dt><i>VmallocTotal</i> %lu</dt> 
<dd>Total size of vmalloc memory area.</dd> 
<dt><i>VmallocUsed</i> %lu</dt> 
<dd>Amount of vmalloc area which is used. Since Linux 4.4, this field is no longer calculated, and is hard coded as 0. See <i>/proc/vmallocinfo</i>.</dd> 
<dt><i>VmallocChunk</i> %lu</dt> 
<dd>Largest contiguous block of vmalloc area which is free. Since Linux 4.4, this field is no longer calculated and is hard coded as 0. See <i>/proc/vmallocinfo</i>.</dd> 
<dt><i>HardwareCorrupted</i> %lu (since Linux 2.6.32)</dt> 
<dd>(<b>CONFIG_MEMORY_FAILURE</b> is required.) [To be documented.]</dd> 
<dt><i>LazyFree</i> %lu (since Linux 4.12)</dt> 
<dd>Shows the amount of memory marked by <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) <b>MADV_FREE</b>.</dd> 
<dt><i>AnonHugePages</i> %lu (since Linux 2.6.38)</dt> 
<dd>(<b>CONFIG_TRANSPARENT_HUGEPAGE</b> is required.) Non-file backed huge pages mapped into user-space page tables.</dd> 
<dt><i>ShmemHugePages</i> %lu (since Linux 4.8)</dt> 
<dd>(<b>CONFIG_TRANSPARENT_HUGEPAGE</b> is required.) Memory used by shared memory (shmem) and <b>tmpfs</b>(5) allocated with huge pages.</dd> 
<dt><i>ShmemPmdMapped</i> %lu (since Linux 4.8)</dt> 
<dd>(<b>CONFIG_TRANSPARENT_HUGEPAGE</b> is required.) Shared memory mapped into user space with huge pages.</dd> 
<dt><i>CmaTotal</i> %lu (since Linux 3.1)</dt> 
<dd>Total CMA (Contiguous Memory Allocator) pages. (<b>CONFIG_CMA</b> is required.)</dd> 
<dt><i>CmaFree</i> %lu (since Linux 3.1)</dt> 
<dd>Free CMA (Contiguous Memory Allocator) pages. (<b>CONFIG_CMA</b> is required.)</dd> 
<dt><i>HugePages_Total</i> %lu</dt> 
<dd>(<b>CONFIG_HUGETLB_PAGE</b> is required.) The size of the pool of huge pages.</dd> 
<dt><i>HugePages_Free</i> %lu</dt> 
<dd>(<b>CONFIG_HUGETLB_PAGE</b> is required.) The number of huge pages in the pool that are not yet allocated.</dd> 
<dt><i>HugePages_Rsvd</i> %lu (since Linux 2.6.17)</dt> 
<dd>(<b>CONFIG_HUGETLB_PAGE</b> is required.) This is the number of huge pages for which a commitment to allocate from the pool has been made, but no allocation has yet been made. These reserved huge pages guarantee that an application will be able to allocate a huge page from the pool of huge pages at fault time.</dd> 
<dt><i>HugePages_Surp</i> %lu (since Linux 2.6.24)</dt> 
<dd>(<b>CONFIG_HUGETLB_PAGE</b> is required.) This is the number of huge pages in the pool above the value in <i>/proc/sys/vm/nr_hugepages</i>. The maximum number of surplus huge pages is controlled by <i>/proc/sys/vm/nr_overcommit_hugepages</i>.</dd> 
<dt><i>Hugepagesize</i> %lu</dt> 
<dd>(<b>CONFIG_HUGETLB_PAGE</b> is required.) The size of huge pages.</dd> 
<dt><i>DirectMap4k</i> %lu (since Linux 2.6.27)</dt> 
<dd>Number of bytes of RAM linearly mapped by kernel in 4 kB pages. (x86.)</dd> 
<dt><i>DirectMap4M</i> %lu (since Linux 2.6.27)</dt> 
<dd>Number of bytes of RAM linearly mapped by kernel in 4 MB pages. (x86 with <b>CONFIG_X86_64</b> or <b>CONFIG_X86_PAE</b> enabled.)</dd> 
<dt><i>DirectMap2M</i> %lu (since Linux 2.6.27)</dt> 
<dd>Number of bytes of RAM linearly mapped by kernel in 2 MB pages. (x86 with neither <b>CONFIG_X86_64</b> nor <b>CONFIG_X86_PAE</b> enabled.)</dd> 
<dt><i>DirectMap1G</i> %lu (since Linux 2.6.27)</dt> 
<dd>(x86 with <b>CONFIG_X86_64</b> and <b>CONFIG_X86_DIRECT_GBPAGES</b> enabled.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
