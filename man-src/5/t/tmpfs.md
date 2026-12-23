---
title: "tmpfs(5)"
name: "tmpfs"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tmpfs/"
description: "tmpfs – a virtual memory filesystem"
---

<p>tmpfs – a virtual memory filesystem</p> <h2>DESCRIPTION</h2>
<p>The <b>tmpfs</b> facility allows the creation of filesystems whose contents reside in virtual memory. Since the files on such filesystems typically reside in RAM, file access is extremely fast.</p>
<p>The filesystem is automatically created when mounting a filesystem with the type <b>tmpfs</b> via a command such as the following:</p>

<pre>$ sudo mount -t tmpfs -o size=10M tmpfs /mnt/mytmpfs
</pre><p>A <b>tmpfs</b> filesystem has the following properties:</p>
<dl> 
<dt>•</dt> 
<dd>The filesystem can employ swap space when physical memory pressure demands it.</dd> 
<dt>•</dt> 
<dd>The filesystem consumes only as much physical memory and swap space as is required to store the current contents of the filesystem.</dd> 
<dt>•</dt> 
<dd>During a remount operation (<i>mount -o remount</i>), the filesystem size can be changed (without losing the existing contents of the filesystem).</dd>
</dl>
<p>If a <b>tmpfs</b> filesystem is unmounted, its contents are discarded (lost).</p> <h3>Mount options</h3>
<p>The <b>tmpfs</b> filesystem supports the following mount options:</p>
<dl> 
<dt><b>size</b>=<i>bytes</i></dt> 
<dd>Specify an upper limit on the size of the filesystem. The size is given in bytes, and rounded up to entire pages. The limit is removed if the size is <b>0</b>.</dd>
<dd>The size may have a <b>k</b>, <b>m</b>, or <b>g</b> suffix for Ki, Mi, Gi (binary kilo (kibi), binary mega (mebi), and binary giga (gibi)).</dd> 
 
<dd>The size may also have a % suffix to limit this instance to a percentage of physical RAM.</dd> 
 
<dd>The default, when neither <b>size</b> nor <b>nr_blocks</b> is specified, is <i>size=50%</i>.</dd></dl>
<dl> 
<dt><b>nr_blocks</b>=<i>blocks</i></dt> 
<dd>The same as <b>size</b>, but in blocks of <b>PAGE_CACHE_SIZE</b>.</dd>
<dd>Blocks may be specified with <b>k</b>, <b>m</b>, or <b>g</b> suffixes like <b>size</b>, but not a % suffix.</dd></dl>
<dl> 
<dt><b>nr_inodes</b>=<i>inodes</i></dt> 
<dd>The maximum number of inodes for this instance. The default is half of the number of your physical RAM pages, or (on a machine with highmem) the number of lowmem RAM pages, whichever is smaller. The limit is removed if the number is <b>0</b>.</dd>
<dd>Inodes may be specified with <b>k</b>, <b>m</b>, or <b>g</b> suffixes like <b>size</b>, but not a % suffix.</dd></dl>
<dl> 
<dt><b>noswap</b>(since Linux 6.4)</dt> 
<dd>Disables swap. Remounts must respect the original settings. By default swap is enabled.</dd> 
<dt><b>mode</b>=<i>mode</i></dt> 
<dd>Set initial permissions of the root directory.</dd> 
<dt><b>gid</b>=<i>gid</i> (since Linux 2.5.7)</dt> 
<dd>Set the initial group ID of the root directory.</dd> 
<dt><b>uid</b>=<i>uid</i> (since Linux 2.5.7)</dt> 
<dd>Set the initial user ID of the root directory.</dd> 
<dt><b>huge</b>=<i>huge_option</i> (since Linux 4.7.0)</dt> 
<dd>Set the huge table memory allocation policy for all files in this instance (if <b>CONFIG_TRANSPARENT_HUGEPAGE</b> is enabled).</dd>
<dd>The <i>huge_option</i> value is one of the following:</dd></dl> <dl> 
<dt><b>never</b></dt> 
<dd>Do not allocate huge pages. This is the default.</dd> 
<dt><b>always</b></dt> 
<dd>Attempt to allocate huge pages every time a new page is needed.</dd> 
<dt><b>within_size</b></dt> 
<dd>Only allocate huge page if it will be fully within <i>i_size</i>. Also respect <b><a href="/docs/linux/man/2-fadvise/">fadvise</a></b>(2) and <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) hints</dd> 
<dt><b>advise</b></dt> 
<dd>Only allocate huge pages if requested with <b><a href="/docs/linux/man/2-fadvise/">fadvise</a></b>(2) or <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2).</dd> 
<dt><b>deny</b></dt> 
<dd>For use in emergencies, to force the huge option off from all mounts.</dd> 
<dt><b>force</b></dt> 
<dd>Force the huge option on for all mounts; useful for testing.</dd>
</dl> <dl> 
<dt><b>mpol</b>=<i>mpol_option</i> (since Linux 2.6.15)</dt> 
<dd>Set the NUMA memory allocation policy for all files in this instance (if <b>CONFIG_NUMA</b> is enabled).</dd>
<dd>The <i>mpol_option</i> value is one of the following:</dd></dl> <dl> 
<dt><b>default</b></dt> 
<dd>Use the process allocation policy (see <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2)).</dd> 
<dt><b>prefer</b>:<i>node</i></dt> 
<dd>Preferably allocate memory from the given <i>node</i>.</dd> 
<dt><b>bind</b>:<i>nodelist</i></dt> 
<dd>Allocate memory only from nodes in <i>nodelist</i>.</dd> 
<dt><b>interleave</b></dt> 
<dd>Allocate from each node in turn.</dd> 
<dt><b>interleave</b>:<i>nodelist</i></dt> 
<dd>Allocate from each node of <i>in</i> turn.</dd> 
<dt><b>local</b></dt> 
<dd>Preferably allocate memory from the local node.</dd>
<dd>In the above, <i>nodelist</i> is a comma-separated list of decimal numbers and ranges that specify NUMA nodes. A range is a pair of hyphen-separated decimal numbers, the smallest and largest node numbers in the range. For example, <i>mpol=bind:0-3,5,7,9-15</i>.</dd></dl> <h2>VERSIONS</h2>
<p>The <b>tmpfs</b> facility was added in Linux 2.4, as a successor to the older <b>ramfs</b> facility, which did not provide limit checking or allow for the use of swap space.</p> <h2>NOTES</h2>
<p>In order for user-space tools and applications to create <b>tmpfs</b> filesystems, the kernel must be configured with the <b>CONFIG_TMPFS</b> option.</p>
<p>The <b>tmpfs</b> filesystem supports extended attributes (see <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)), but <i>user</i> extended attributes are not permitted.</p>
<p>An internal shared memory filesystem is used for System V shared memory (<b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)) and shared anonymous mappings (<b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) with the <b>MAP_SHARED</b> and <b>MAP_ANONYMOUS</b> flags). This filesystem is available regardless of whether the kernel was configured with the <b>CONFIG_TMPFS</b> option.</p>
<p>A <b>tmpfs</b> filesystem mounted at <i>/dev/shm</i> is used for the implementation of POSIX shared memory (<b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7)) and POSIX semaphores (<b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)).</p>
<p>The amount of memory consumed by all <b>tmpfs</b> filesystems is shown in the <i>Shmem</i> field of <i>/proc/meminfo</i> and in the <i>shared</i> field displayed by <b><a href="/docs/linux/man/1-free/">free</a></b>(1).</p>
<p>The <b>tmpfs</b> facility was formerly called <b>shmfs</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-df/">df</a></b>(1), <b><a href="/docs/linux/man/1-du/">du</a></b>(1), <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2), <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
<p>The kernel source files <i>Documentation/filesystems/tmpfs.rst</i> and <i>Documentation/admin-guide/mm/transhuge.rst</i>.</p>
