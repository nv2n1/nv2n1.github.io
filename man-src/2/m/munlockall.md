---

title: "munlockall(2)"
name: "munlockall"
section: "2"
letter: "m"
url: "/docs/linux/man/2-munlockall/"
description: "mlock, mlock2, munlock, mlockall, munlockall – lock and unlock memory"
---

<p>mlock, mlock2, munlock, mlockall, munlockall – lock and unlock memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int mlock(size_t size;
          const void addr[size], size_t size);
int mlock2(size_t size;
          const void addr[size], size_t size, unsigned int flags);
int munlock(size_t size;
          const void addr[size], size_t size);
int mlockall(int flags);
int munlockall(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>mlock</b>(), <b>mlock2</b>(), and <b>mlockall</b>() lock part or all of the calling process's virtual address space into RAM, preventing that memory from being paged to the swap area.</p>
<p><b>munlock</b>() and <b>munlockall</b>() perform the converse operation, unlocking part or all of the calling process's virtual address space, so that pages in the specified virtual address range can be swapped out again if required by the kernel memory manager.</p>
<p>Memory locking and unlocking are performed in units of whole pages.</p> <h3>mlock(), mlock2(), and munlock()</h3>
<p><b>mlock</b>() locks pages in the address range starting at <i>addr</i> and continuing for <i>size</i> bytes. All pages that contain a part of the specified address range are guaranteed to be resident in RAM when the call returns successfully; the pages are guaranteed to stay in RAM until later unlocked.</p>
<p><b>mlock2</b>() also locks pages in the specified range starting at <i>addr</i> and continuing for <i>size</i> bytes. However, the state of the pages contained in that range after the call returns successfully will depend on the value in the <i>flags</i> argument.</p>
<p>The <i>flags</i> argument can be either 0 or the following constant:</p>
<dl> 
<dt><b>MLOCK_ONFAULT</b></dt> 
<dd>Lock pages that are currently resident and mark the entire range so that the remaining nonresident pages are locked when they are populated by a page fault.</dd>
</dl>
<p>If <i>flags</i> is 0, <b>mlock2</b>() behaves exactly the same as <b>mlock</b>().</p>
<p><b>munlock</b>() unlocks pages in the address range starting at <i>addr</i> and continuing for <i>size</i> bytes. After this call, all pages that contain a part of the specified memory range can be moved to external swap space again by the kernel.</p> <h3>mlockall() and munlockall()</h3>
<p><b>mlockall</b>() locks all pages mapped into the address space of the calling process. This includes the pages of the code, data, and stack segment, as well as shared libraries, user space kernel data, shared memory, and memory-mapped files. All mapped pages are guaranteed to be resident in RAM when the call returns successfully; the pages are guaranteed to stay in RAM until later unlocked.</p>
<p>The <i>flags</i> argument is constructed as the bitwise OR of one or more of the following constants:</p>
<dl> 
<dt><b>MCL_CURRENT</b></dt> 
<dd>Lock all pages which are currently mapped into the address space of the process.</dd> 
<dt><b>MCL_FUTURE</b></dt> 
<dd>Lock all pages which will become mapped into the address space of the process in the future. These could be, for instance, new pages required by a growing heap and stack as well as new memory-mapped files or shared memory regions.</dd> 
<dt><b>MCL_ONFAULT</b> (since Linux 4.4)</dt> 
<dd>Used together with <b>MCL_CURRENT</b>, <b>MCL_FUTURE</b>, or both. Mark all current (with <b>MCL_CURRENT</b>) or future (with <b>MCL_FUTURE</b>) mappings to lock pages when they are faulted in. When used with <b>MCL_CURRENT</b>, all present pages are locked, but <b>mlockall</b>() will not fault in non-present pages. When used with <b>MCL_FUTURE</b>, all future mappings will be marked to lock pages when they are faulted in, but they will not be populated by the lock when the mapping is created. <b>MCL_ONFAULT</b> must be used with either <b>MCL_CURRENT</b> or <b>MCL_FUTURE</b> or both.</dd>
</dl>
<p>If <b>MCL_FUTURE</b> has been specified, then a later system call (e.g., <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)), may fail if it would cause the number of locked bytes to exceed the permitted maximum (see below). In the same circumstances, stack growth may likewise fail: the kernel will deny stack expansion and deliver a <b>SIGSEGV</b> signal to the process.</p>
<p><b>munlockall</b>() unlocks all pages mapped into the address space of the calling process.</p> <h2>RETURN VALUE</h2>
<p>On success, these system calls return 0. On error, -1 is returned, <i>errno</i> is set to indicate the error, and no changes are made to any locks in the address space of the process.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>(<b>mlock</b>(), <b>mlock2</b>(), and <b>munlock</b>()) Some or all of the specified address range could not be locked.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>mlock</b>(), <b>mlock2</b>(), and <b>munlock</b>()) The result of the addition <i>addr</i>+<i>size</i> was less than <i>addr</i> (e.g., the addition may have resulted in an overflow).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>mlock2</b>()) Unknown <i>flags</i> were specified.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>mlockall</b>()) Unknown <i>flags</i> were specified or <b>MCL_ONFAULT</b> was specified without either <b>MCL_FUTURE</b> or <b>MCL_CURRENT</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(Not on Linux) <i>addr</i> was not a multiple of the page size.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(<b>mlock</b>(), <b>mlock2</b>(), and <b>munlock</b>()) Some of the specified address range does not correspond to mapped pages in the address space of the process.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(<b>mlock</b>(), <b>mlock2</b>(), and <b>munlock</b>()) Locking or unlocking a region would result in the total number of mappings with distinct attributes (e.g., locked versus unlocked) exceeding the allowed maximum. (For example, unlocking a range in the middle of a currently locked mapping would result in three mappings: two locked mappings at each end and an unlocked mapping in the middle.)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(Linux 2.6.9 and later) the caller had a nonzero <b>RLIMIT_MEMLOCK</b> soft resource limit, but tried to lock more memory than the limit permitted. This limit is not enforced if the process is privileged (<b>CAP_IPC_LOCK</b>).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(Linux 2.4 and earlier) the calling process tried to lock more than half of RAM.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller is not privileged, but needs privilege (<b>CAP_IPC_LOCK</b>) to perform the requested operation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>(<b>munlockall</b>()) (Linux 2.6.8 and earlier) The caller was not privileged (<b>CAP_IPC_LOCK</b>).</dd>
</dl> <h2>VERSIONS</h2> <h3>Linux</h3>
<p>Under Linux, <b>mlock</b>(), <b>mlock2</b>(), and <b>munlock</b>() automatically round <i>addr</i> down to the nearest page boundary. However, the POSIX.1 specification of <b>mlock</b>() and <b>munlock</b>() allows an implementation to require that <i>addr</i> is page aligned, so portable applications should ensure this.</p>
<p>The <i>VmLck</i> field of the Linux-specific <i>/proc/</i>pid<i>/status</i> file shows how many kilobytes of memory the process with ID <i>PID</i> has locked using <b>mlock</b>(), <b>mlock2</b>(), <b>mlockall</b>(), and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) <b>MAP_LOCKED</b>.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>mlock</b>()</dt> 
 
<dt><b>munlock</b>()</dt> 
 
<dt><b>mlockall</b>()</dt> 
 
<dt><b>munlockall</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>mlock2</b>()</dt> 
<dd>Linux.</dd>
</dl>
<p>On POSIX systems on which <b>mlock</b>() and <b>munlock</b>() are available, <b>_POSIX_MEMLOCK_RANGE</b> is defined in <i>&lt;unistd.h&gt;</i> and the number of bytes in a page can be determined from the constant <b>PAGESIZE</b> (if defined) in <i>&lt;limits.h&gt;</i> or by calling <i>sysconf(_SC_PAGESIZE)</i>.</p>
<p>On POSIX systems on which <b>mlockall</b>() and <b>munlockall</b>() are available, <b>_POSIX_MEMLOCK</b> is defined in <i>&lt;unistd.h&gt;</i> to a value greater than 0. (See also <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).)</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mlock</b>()</dt> 
 
<dt><b>munlock</b>()</dt> 
 
<dt><b>mlockall</b>()</dt> 
 
<dt><b>munlockall</b>()</dt> 
<dd>SVr4, POSIX.1-1996.</dd> 
<dt><b>mlock2</b>()</dt> 
<dd>Linux 4.4, glibc 2.27.</dd>
</dl> <h2>NOTES</h2>
<p>Memory locking has two main applications: real-time algorithms and high-security data processing. Real-time applications require deterministic timing, and, like scheduling, paging is one major cause of unexpected program execution delays. Real-time applications will usually also switch to a real-time scheduler with <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2). Cryptographic security software often handles critical bytes like passwords or secret keys as data structures. As a result of paging, these secrets could be transferred onto a persistent swap store medium, where they might be accessible to the enemy long after the security software has erased the secrets in RAM and terminated. (But be aware that the suspend mode on laptops and some desktop computers will save a copy of the system's RAM to disk, regardless of memory locks.)</p>
<p>Real-time processes that are using <b>mlockall</b>() to prevent delays on page faults should reserve enough locked stack pages before entering the time-critical section, so that no page fault can be caused by function calls. This can be achieved by calling a function that allocates a sufficiently large automatic variable (an array) and writes to the memory occupied by this array in order to touch these stack pages. This way, enough pages will be mapped for the stack and can be locked into RAM. The dummy writes ensure that not even copy-on-write page faults can occur in the critical section.</p>
<p>Memory locks are not inherited by a child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and are automatically removed (unlocked) during an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) or when the process terminates. The <b>mlockall</b>() <b>MCL_FUTURE</b> and <b>MCL_FUTURE | MCL_ONFAULT</b> settings are not inherited by a child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and are cleared during an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>Note that <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) will prepare the address space for a copy-on-write operation. The consequence is that any write access that follows will cause a page fault that in turn may cause high latencies for a real-time process. Therefore, it is crucial not to invoke <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) after an <b>mlockall</b>() or <b>mlock</b>() operation—not even from a thread which runs at a low priority within a process which also has a thread running at elevated priority.</p>
<p>The memory lock on an address range is automatically removed if the address range is unmapped via <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2).</p>
<p>Memory locks do not stack, that is, pages which have been locked several times by calls to <b>mlock</b>(), <b>mlock2</b>(), or <b>mlockall</b>() will be unlocked by a single call to <b>munlock</b>() for the corresponding range or by <b>munlockall</b>(). Pages which are mapped to several locations or by several processes stay locked into RAM as long as they are locked at least at one location or by at least one process.</p>
<p>If a call to <b>mlockall</b>() which uses the <b>MCL_FUTURE</b> flag is followed by another call that does not specify this flag, the changes made by the <b>MCL_FUTURE</b> call will be lost.</p>
<p>The <b>mlock2</b>() <b>MLOCK_ONFAULT</b> flag and the <b>mlockall</b>() <b>MCL_ONFAULT</b> flag allow efficient memory locking for applications that deal with large mappings where only a (small) portion of pages in the mapping are touched. In such cases, locking all of the pages in a mapping would incur a significant penalty for memory locking.</p> <h3>Limits and permissions</h3>
<p>In Linux 2.6.8 and earlier, a process must be privileged (<b>CAP_IPC_LOCK</b>) in order to lock memory and the <b>RLIMIT_MEMLOCK</b> soft resource limit defines a limit on how much memory the process may lock.</p>
<p>Since Linux 2.6.9, no limits are placed on the amount of memory that a privileged process can lock and the <b>RLIMIT_MEMLOCK</b> soft resource limit instead defines a limit on how much memory an unprivileged process may lock.</p> <h2>BUGS</h2>
<p>In Linux 4.8 and earlier, a bug in the kernel's accounting of locked memory for unprivileged processes (i.e., without <b>CAP_IPC_LOCK</b>) meant that if the region specified by <i>addr</i> and <i>size</i> overlapped an existing lock, then the already locked bytes in the overlapping region were counted twice when checking against the limit. Such double accounting could incorrectly calculate a &quot;total locked memory&quot; value for the process that exceeded the <b>RLIMIT_MEMLOCK</b> limit, with the result that <b>mlock</b>() and <b>mlock2</b>() would fail on requests that should have succeeded. This bug was fixed in Linux 4.9.</p>
<p>In Linux 2.4 series of kernels up to and including Linux 2.4.17, a bug caused the <b>mlockall</b>() <b>MCL_FUTURE</b> flag to be inherited across a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). This was rectified in Linux 2.4.18.</p>
<p>Since Linux 2.6.9, if a privileged process calls <i>mlockall(MCL_FUTURE)</i> and later drops privileges (loses the <b>CAP_IPC_LOCK</b> capability by, for example, setting its effective UID to a nonzero value), then subsequent memory allocations (e.g., <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2)) will fail if the <b>RLIMIT_MEMLOCK</b> resource limit is encountered.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
