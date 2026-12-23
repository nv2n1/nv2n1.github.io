---
title: "memfd_secret(2)"
name: "memfd_secret"
section: "2"
letter: "m"
url: "/docs/linux/man/2-memfd_secret/"
description: "memfd_secret – create an anonymous RAM-based file to access secret memory regions"
---

<p>memfd_secret – create an anonymous RAM-based file to access secret memory regions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_memfd_secret, unsigned int flags);</code></pre><p>Note: glibc provides no wrapper for memfd_secret(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>memfd_secret</b>() creates an anonymous RAM-based file and returns a file descriptor that refers to it. The file provides a way to create and access memory regions with stronger protection than usual RAM-based files and anonymous memory mappings. Once all open references to the file are closed, it is automatically released. The initial size of the file is set to 0. Following the call, the file size should be set using <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2).</p>
<p>The memory areas backing the file created with <b><a href="/docs/linux/man/2-memfd_secret/">memfd_secret</a></b>(2) are visible only to the processes that have access to the file descriptor. The memory region is removed from the kernel page tables and only the page tables of the processes holding the file descriptor map the corresponding physical memory. (Thus, the pages in the region can't be accessed by the kernel itself, so that, for example, pointers to the region can't be passed to system calls.)</p>
<p>The following values may be bitwise ORed in <i>flags</i> to control the behavior of <b>memfd_secret</b>():</p>
<dl> 
<dt><b>FD_CLOEXEC</b></dt> 
<dd>Set the close-on-exec flag on the new file descriptor, which causes the region to be removed from the process on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2)</dd>
</dl>
<p>As its return value, <b>memfd_secret</b>() returns a new file descriptor that refers to an anonymous file. This file descriptor is opened for both reading and writing (<b>O_RDWR</b>) and <b>O_LARGEFILE</b> is set for the file descriptor.</p>
<p>With respect to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), the usual semantics apply for the file descriptor created by <b>memfd_secret</b>(). A copy of the file descriptor is inherited by the child produced by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and refers to the same file. The file descriptor is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), unless the close-on-exec flag has been set.</p>
<p>The memory region is locked into memory in the same way as with <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), so that it will never be written into swap, and hibernation is inhibited for as long as any <b>memfd_secret</b>() descriptions exist. However the implementation of <b>memfd_secret</b>() will not try to populate the whole range during the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) call that attaches the region into the process's address space; instead, the pages are only actually allocated as they are faulted in. The amount of memory allowed for memory mappings of the file descriptor obeys the same rules as <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2) and cannot exceed <b>RLIMIT_MEMLOCK</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>memfd_secret</b>() returns a new file descriptor. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> included unknown bits.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to create a new anonymous file.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>memfd_secret</b>() is not implemented on this architecture, or has not been enabled on the kernel command-line with <b>secretmem_enable</b>=1.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.14.</p>
<p>Before Linux 6.5, <b>memfd_secret</b>() was disabled by default and only available if the system administrator turned it on using &quot;secretmem.enable=y&quot; kernel parameter.</p> <h2>NOTES</h2>
<p>The <b>memfd_secret</b>() system call is designed to allow a user-space process to create a range of memory that is inaccessible to anybody else - kernel included. There is no 100% guarantee that kernel won't be able to access memory ranges backed by <b>memfd_secret</b>() in any circumstances, but nevertheless, it is much harder to exfiltrate data from these regions.</p>
<p><b>memfd_secret</b>() provides the following protections:</p>
<dl> 
<dt>•</dt> 
<dd>Enhanced protection (in conjunction with all the other in-kernel attack prevention systems) against ROP attacks. Absence of any in-kernel primitive for accessing memory backed by <b>memfd_secret</b>() means that one-gadget ROP attack can't work to perform data exfiltration. The attacker would need to find enough ROP gadgets to reconstruct the missing page table entries, which significantly increases difficulty of the attack, especially when other protections like the kernel stack size limit and address space layout randomization are in place.</dd> 
<dt>•</dt> 
<dd>Prevent cross-process user-space memory exposures. Once a region for a <b>memfd_secret</b>() memory mapping is allocated, the user can't accidentally pass it into the kernel to be transmitted somewhere. The memory pages in this region cannot be accessed via the direct map and they are disallowed in get_user_pages.</dd> 
<dt>•</dt> 
<dd>Harden against exploited kernel flaws. In order to access memory areas backed by <b>memfd_secret</b>(), a kernel-side attack would need to either walk the page tables and create new ones, or spawn a new privileged user-space process to perform secrets exfiltration using <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd>
</dl>
<p>To prevent potential data leaks of memory regions backed by <b>memfd_secret</b>() from a hybernation image, hybernation is prevented when there are active <b>memfd_secret</b>() users.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)</p>
