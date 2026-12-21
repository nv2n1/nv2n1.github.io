---
title: "shm_overview(7)"
name: "shm_overview"
section: "7"
letter: "s"
url: "/docs/linux/man/7-shm_overview/"
description: "shm_overview – overview of POSIX shared memory"
---

<p>shm_overview – overview of POSIX shared memory</p> <h2>DESCRIPTION</h2>
<p>The POSIX shared memory API allows processes to communicate information by sharing a region of memory.</p>
<p>The interfaces employed in the API are:</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3)</dt> 
<dd>Create and open a new object, or open an existing object. This is analogous to <b><a href="/docs/linux/man/2-open/">open</a></b>(2). The call returns a file descriptor for use by the other interfaces listed below.</dd> 
<dt><b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2)</dt> 
<dd>Set the size of the shared memory object. (A newly created shared memory object has a length of zero.)</dd> 
<dt><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)</dt> 
<dd>Map the shared memory object into the virtual address space of the calling process.</dd> 
<dt><b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2)</dt> 
<dd>Unmap the shared memory object from the virtual address space of the calling process.</dd> 
<dt><b><a href="/docs/linux/man/3-shm_unlink/">shm_unlink</a></b>(3)</dt> 
<dd>Remove a shared memory object name.</dd> 
<dt><b><a href="/docs/linux/man/2-close/">close</a></b>(2)</dt> 
<dd>Close the file descriptor allocated by <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3) when it is no longer needed.</dd> 
<dt><b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2)</dt> 
<dd>Obtain a <i>stat</i> structure that describes the shared memory object. Among the information returned by this call are the object's size (<i>st_size</i>), permissions (<i>st_mode</i>), owner (<i>st_uid</i>), and group (<i>st_gid</i>).</dd> 
<dt><b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2)</dt> 
<dd>To change the ownership of a shared memory object.</dd> 
<dt><b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2)</dt> 
<dd>To change the permissions of a shared memory object.</dd>
</dl> <h3>Versions</h3>
<p>POSIX shared memory is supported since Linux 2.4 and glibc 2.2.</p> <h3>Persistence</h3>
<p>POSIX shared memory objects have kernel persistence: a shared memory object will exist until the system is shut down, or until all processes have unmapped the object and it has been deleted with <b><a href="/docs/linux/man/3-shm_unlink/">shm_unlink</a></b>(3)</p> <h3>Linking</h3>
<p>Programs using the POSIX shared memory API must be compiled with <i>cc -lrt</i> to link against the real-time library, <i>librt</i>.</p> <h3>Accessing shared memory objects via the filesystem</h3>
<p>On Linux, shared memory objects are created in a (<b>tmpfs</b>(5)) virtual filesystem, normally mounted under <i>/dev/shm</i>. Since Linux 2.6.19, Linux supports the use of access control lists (ACLs) to control the permissions of objects in the virtual filesystem.</p> <h2>NOTES</h2>
<p>Typically, processes must synchronize their access to a shared memory object, using, for example, POSIX semaphores.</p>
<p>System V shared memory (<b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2), etc.) is an older shared memory API. POSIX shared memory provides a simpler, and better designed interface; on the other hand POSIX shared memory is somewhat less widely available (especially on older systems) than System V shared memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fchmod/">fchmod</a></b>(2), <b><a href="/docs/linux/man/2-fchown/">fchown</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2), <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/2-shmop/">shmop</a></b>(2), <b><a href="/docs/linux/man/3-shm_open/">shm_open</a></b>(3), <b><a href="/docs/linux/man/3-shm_unlink/">shm_unlink</a></b>(3), <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7)</p>
