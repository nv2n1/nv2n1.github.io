---

title: "swapoff(2)"
name: "swapoff"
section: "2"
letter: "s"
url: "/docs/linux/man/2-swapoff/"
description: "swapon, swapoff – start/stop swapping to file/device"
---

<p>swapon, swapoff – start/stop swapping to file/device</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/swap.h&gt;
int swapon(const char *path, int swapflags);
int swapoff(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>swapon</b>() sets the swap area to the file or block device specified by <i>path</i>. <b>swapoff</b>() stops swapping to the file or block device specified by <i>path</i>.</p>
<p>If the <b>SWAP_FLAG_PREFER</b> flag is specified in the <b>swapon</b>() <i>swapflags</i> argument, the new swap area will have a higher priority than default. The priority is encoded within <i>swapflags</i> as:</p>

<pre><i>(prio &lt;&lt; SWAP_FLAG_PRIO_SHIFT) &amp; SWAP_FLAG_PRIO_MASK</i>
</pre><p>If the <b>SWAP_FLAG_DISCARD</b> flag is specified in the <b>swapon</b>() <i>swapflags</i> argument, freed swap pages will be discarded before they are reused, if the swap device supports the discard or trim operation. (This may improve performance on some Solid State Devices, but often it does not.) See also NOTES.</p>
<p>These functions may be used only by a privileged process (one having the <b>CAP_SYS_ADMIN</b> capability).</p> <h3>Priority</h3>
<p>Each swap area has a priority, either high or low. The default priority is low. Within the low-priority areas, newer areas are even lower priority than older areas.</p>
<p>All priorities set with <i>swapflags</i> are high-priority, higher than default. They may have any nonnegative value chosen by the caller. Higher numbers mean higher priority.</p>
<p>Swap pages are allocated from areas in priority order, highest priority first. For areas with different priorities, a higher-priority area is exhausted before using a lower-priority area. If two or more areas have the same priority, and it is the highest priority available, pages are allocated on a round-robin basis between them.</p>
<p>As of Linux 1.3.6, the kernel usually follows these rules, but there are exceptions.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>(for <b>swapon</b>()) The specified <i>path</i> is already being used as a swap area.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The file <i>path</i> exists, but refers neither to a regular file nor to a block device;</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>swapon</b>()) The indicated path does not contain a valid swap signature or resides on an in-memory filesystem such as <b>tmpfs</b>(5).</dd> 
<dt><b>EINVAL</b> (since Linux 3.4)</dt> 
<dd>(<b>swapon</b>()) An invalid flag value was specified in <i>swapflags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>swapoff</b>()) <i>path</i> is not currently a swap area.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The file <i>path</i> does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system has insufficient memory to start swapping.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SYS_ADMIN</b> capability. Alternatively, the maximum number of swap files are already in use; see NOTES below.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>The <i>swapflags</i> argument was introduced in Linux 1.3.2.</p> <h2>NOTES</h2>
<p>The partition or path must be prepared with <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8).</p>
<p>There is an upper limit on the number of swap files that may be used, defined by the kernel constant <b>MAX_SWAPFILES</b>. Before Linux 2.4.10, <b>MAX_SWAPFILES</b> has the value 8; since Linux 2.4.10, it has the value 32. Since Linux 2.6.18, the limit is decreased by 2 (thus 30), since Linux 5.19, the limit is decreased by 3 (thus: 29) if the kernel is built with the <b>CONFIG_MIGRATION</b> option (which reserves two swap table entries for the page migration features of <b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2) and <b><a href="/docs/linux/man/2-migrate_pages/">migrate_pages</a></b>(2)). Since Linux 2.6.32, the limit is further decreased by 1 if the kernel is built with the <b>CONFIG_MEMORY_FAILURE</b> option. Since Linux 5.14, the limit is further decreased by 4 if the kernel is built with the <b>CONFIG_DEVICE_PRIVATE</b> option. Since Linux 5.19, the limit is further decreased by 1 if the kernel is built with the <b>CONFIG_PTE_MARKER</b> option.</p>
<p>Discard of swap pages was introduced in Linux 2.6.29, then made conditional on the <b>SWAP_FLAG_DISCARD</b> flag in Linux 2.6.36, which still discards the entire swap area when <b>swapon</b>() is called, even if that flag bit is not set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8), <b><a href="/docs/linux/man/8-swapoff/">swapoff</a></b>(8), <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8)</p>
