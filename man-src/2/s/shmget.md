---

title: "shmget(2)"
name: "shmget"
section: "2"
letter: "s"
url: "/docs/linux/man/2-shmget/"
description: "shmget – allocates a System V shared memory segment"
---

<p>shmget – allocates a System V shared memory segment</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/shm.h&gt;
int shmget(key_t key, size_t size, int shmflg);</code></pre><h2>DESCRIPTION</h2>
<p><b>shmget</b>() returns the identifier of the System V shared memory segment associated with the value of the argument <i>key</i>. It may be used either to obtain the identifier of a previously created shared memory segment (when <i>shmflg</i> is zero and <i>key</i> does not have the value <b>IPC_PRIVATE</b>), or to create a new set.</p>
<p>A new shared memory segment, with size equal to the value of <i>size</i> rounded up to a multiple of <b>PAGE_SIZE</b>, is created if <i>key</i> has the value <b>IPC_PRIVATE</b> or <i>key</i> isn't <b>IPC_PRIVATE</b>, no shared memory segment corresponding to <i>key</i> exists, and <b>IPC_CREAT</b> is specified in <i>shmflg</i>.</p>
<p>If <i>shmflg</i> specifies both <b>IPC_CREAT</b> and <b>IPC_EXCL</b> and a shared memory segment already exists for <i>key</i>, then <b>shmget</b>() fails with <i>errno</i> set to <b>EEXIST</b>. (This is analogous to the effect of the combination <b>O_CREAT | O_EXCL</b> for <b><a href="/docs/linux/man/2-open/">open</a></b>(2).)</p>
<p>The value <i>shmflg</i> is composed of:</p>
<dl> 
<dt><b>IPC_CREAT</b></dt> 
<dd>Create a new segment. If this flag is not used, then <b>shmget</b>() will find the segment associated with <i>key</i> and check to see if the user has permission to access the segment.</dd> 
<dt><b>IPC_EXCL</b></dt> 
<dd>This flag is used with <b>IPC_CREAT</b> to ensure that this call creates the segment. If the segment already exists, the call fails.</dd> 
<dt><b>SHM_HUGETLB</b> (since Linux 2.6)</dt> 
<dd>Allocate the segment using &quot;huge&quot; pages. See the Linux kernel source file <i>Documentation/admin-guide/mm/hugetlbpage.rst</i> for further information.</dd> 
<dt><b>SHM_HUGE_2MB</b></dt> 
 
<dt><b>SHM_HUGE_1GB</b> (since Linux 3.8)</dt> 
<dd>Used in conjunction with <b>SHM_HUGETLB</b> to select alternative hugetlb page sizes (respectively, 2 MB and 1 GB) on systems that support multiple hugetlb page sizes.</dd>
<dd>More generally, the desired huge page size can be configured by encoding the base-2 logarithm of the desired page size in the six bits at the offset <b>SHM_HUGE_SHIFT</b>. Thus, the above two constants are defined as:</dd> 
 
<dd><pre>#define SHM_HUGE_2MB    (21 &lt;&lt; SHM_HUGE_SHIFT)
#define SHM_HUGE_1GB    (30 &lt;&lt; SHM_HUGE_SHIFT)
    </pre> </dd> 
 
<dd>For some additional details, see the discussion of the similarly named constants in <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</dd></dl>
<dl> 
<dt><b>SHM_NORESERVE</b> (since Linux 2.6.15)</dt> 
<dd>This flag serves the same purpose as the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) <b>MAP_NORESERVE</b> flag. Do not reserve swap space for this segment. When swap space is reserved, one has the guarantee that it is possible to modify the segment. When swap space is not reserved one might get <b>SIGSEGV</b> upon a write if no physical memory is available. See also the discussion of the file <i>/proc/sys/vm/overcommit_memory</i> in <b>proc_sys_vm</b>(5).</dd>
</dl>
<p>In addition to the above flags, the least significant 9 bits of <i>shmflg</i> specify the permissions granted to the owner, group, and others. These bits have the same format, and the same meaning, as the <i>mode</i> argument of <b><a href="/docs/linux/man/2-open/">open</a></b>(2). Presently, execute permissions are not used by the system.</p>
<p>When a new shared memory segment is created, its contents are initialized to zero values, and its associated data structure, <i>shmid_ds</i> (see <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2)), is initialized as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>shm_perm.cuid</i> and <i>shm_perm.uid</i> are set to the effective user ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>shm_perm.cgid</i> and <i>shm_perm.gid</i> are set to the effective group ID of the calling process.</dd> 
<dt>•</dt> 
<dd>The least significant 9 bits of <i>shm_perm.mode</i> are set to the least significant 9 bit of <i>shmflg</i>.</dd> 
<dt>•</dt> 
<dd><i>shm_segsz</i> is set to the value of <i>size</i>.</dd> 
<dt>•</dt> 
<dd><i>shm_lpid</i>, <i>shm_nattch</i>, <i>shm_atime</i>, and <i>shm_dtime</i> are set to 0.</dd> 
<dt>•</dt> 
<dd><i>shm_ctime</i> is set to the current time.</dd>
</dl>
<p>If the shared memory segment already exists, the permissions are verified, and a check is made to see if it is marked for destruction.</p> <h2>RETURN VALUE</h2>
<p>On success, a valid shared memory identifier is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The user does not have permission to access the shared memory segment, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><b>IPC_CREAT</b> and <b>IPC_EXCL</b> were specified in <i>shmflg</i>, but a shared memory segment already exists for <i>key</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A new segment was to be created and <i>size</i> is less than <b>SHMMIN</b> or greater than <b>SHMMAX</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A segment for the given <i>key</i> exists, but <i>size</i> is greater than the size of that segment.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No segment exists for the given <i>key</i>, and <b>IPC_CREAT</b> was not specified.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>No memory could be allocated for segment overhead.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>All possible shared memory IDs have been taken (<b>SHMMNI</b>), or allocating a segment of the requested <i>size</i> would cause the system to exceed the system-wide limit on shared memory (<b>SHMALL</b>).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <b>SHM_HUGETLB</b> flag was specified, but the caller was not privileged (did not have the <b>CAP_IPC_LOCK</b> capability) and is not a member of the <i>hugetlb_shm_group</i> group; see the description of <i>/proc/sys/vm/hugetlb_shm_group</i> in <b>proc_sys_vm</b>(5).</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p>
<p><b>SHM_HUGETLB</b> and <b>SHM_NORESERVE</b> are Linux extensions.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p> <h2>NOTES</h2>
<p><b>IPC_PRIVATE</b> isn't a flag field but a <i>key_t</i> type. If this special value is used for <i>key</i>, the system call ignores all but the least significant 9 bits of <i>shmflg</i> and creates a new shared memory segment.</p> <h3>Shared memory limits</h3>
<p>The following limits on shared memory segment resources affect the <b>shmget</b>() call:</p>
<dl> 
<dt><b>SHMALL</b></dt> 
<dd>System-wide limit on the total amount of shared memory, measured in units of the system page size.</dd>
<dd>On Linux, this limit can be read and modified via <i>/proc/sys/kernel/shmall</i>. Since Linux 3.16, the default value for this limit is:</dd> 
 
<dd><pre>ULONG_MAX - 2^24
    </pre> </dd> 
 
<dd>The effect of this value (which is suitable for both 32-bit and 64-bit systems) is to impose no limitation on allocations. This value, rather than <b>ULONG_MAX</b>, was chosen as the default to prevent some cases where historical applications simply raised the existing limit without first checking its current value. Such applications would cause the value to overflow if the limit was set at <b>ULONG_MAX</b>.</dd> 
 
<dd>From Linux 2.4 up to Linux 3.15, the default value for this limit was:</dd> 
 
<dd><pre>SHMMAX / PAGE_SIZE * (SHMMNI / 16)
    </pre> </dd> 
 
<dd>If <b>SHMMAX</b> and <b>SHMMNI</b> were not modified, then multiplying the result of this formula by the page size (to get a value in bytes) yielded a value of 8 GB as the limit on the total memory used by all shared memory segments.</dd></dl>
<dl> 
<dt><b>SHMMAX</b></dt> 
<dd>Maximum size in bytes for a shared memory segment.</dd>
<dd>On Linux, this limit can be read and modified via <i>/proc/sys/kernel/shmmax</i>. Since Linux 3.16, the default value for this limit is:</dd> 
 
<dd><pre>ULONG_MAX - 2^24
    </pre> </dd> 
 
<dd>The effect of this value (which is suitable for both 32-bit and 64-bit systems) is to impose no limitation on allocations. See the description of <b>SHMALL</b> for a discussion of why this default value (rather than <b>ULONG_MAX</b>) is used.</dd> 
 
<dd>From Linux 2.2 up to Linux 3.15, the default value of this limit was 0x2000000 (32 MiB).</dd> 
 
<dd>Because it is not possible to map just part of a shared memory segment, the amount of virtual memory places another limit on the maximum size of a usable segment: for example, on i386 the largest segments that can be mapped have a size of around 2.8 GB, and on x86-64 the limit is around 127 TB.</dd></dl>
<dl> 
<dt><b>SHMMIN</b></dt> 
<dd>Minimum size in bytes for a shared memory segment: implementation dependent (currently 1 byte, though <b>PAGE_SIZE</b> is the effective minimum size).</dd> 
<dt><b>SHMMNI</b></dt> 
<dd>System-wide limit on the number of shared memory segments. In Linux 2.2, the default value for this limit was 128; since Linux 2.4, the default value is 4096.</dd>
<dd>On Linux, this limit can be read and modified via <i>/proc/sys/kernel/shmmni</i>.</dd></dl>
<p>The implementation has no specific limits for the per-process maximum number of shared memory segments (<b>SHMSEG</b>).</p> <h3>Linux notes</h3>
<p>Until Linux 2.3.30, Linux would return <b>EIDRM</b> for a <b>shmget</b>() on a shared memory segment scheduled for deletion.</p> <h2>BUGS</h2>
<p>The name choice <b>IPC_PRIVATE</b> was perhaps unfortunate, <b>IPC_NEW</b> would more clearly show its function.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
