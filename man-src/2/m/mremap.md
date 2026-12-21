---

title: "mremap(2)"
name: "mremap"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mremap/"
description: "mremap – remap a virtual memory address"
---

<p>mremap – remap a virtual memory address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;sys/mman.h&gt;
void *mremap(size_t old_size;
             void old_address[old_size], size_t old_size,
             size_t new_size, int flags, ...  /* void *new_address */);</code></pre><h2>DESCRIPTION</h2>
<p><b>mremap</b>() expands (or shrinks) an existing memory mapping, potentially moving it at the same time (controlled by the <i>flags</i> argument and the available virtual address space).</p>
<p>Mappings can also simply be moved (without any resizing) by specifying equal <i>old_size</i> and <i>new_size</i> and using the <b>MREMAP_FIXED</b> flag (see below). Since Linux 6.17, while <i>old_address</i> must be mapped, <i>old_size</i> may span multiple mappings including unmapped areas between them when performing a simple move. The <b>MREMAP_DONTUNMAP</b> flag may also be specified.</p>
<p>Similarly, if the operation performs a shrink, that is, if <i>old_size</i> is greater than <i>new_size</i>, then <i>old_size</i> may also span multiple mappings, which do not have to be adjacent to one another. If this shrink is performed in-place, that is, neither <b>MREMAP_FIXED</b>, nor <b>MREMAP_DONTUNMAP</b> are specified, <i>new_size</i> may also span multiple VMAs. However, if the range is moved, then <i>new_size</i> must span only a single mapping.</p>
<p>If the operation is neither a <b>MREMAP_FIXED</b> move nor a shrink, then <i>old_size</i> must span only a single mapping.</p>
<p><i>old_address</i> is the old address of the first virtual memory block that you want to expand, shrink, and/or move. Note that <i>old_address</i> has to be page aligned. <i>old_size</i> is the size of the range containing virtual memory blocks to be manipulated. <i>new_size</i> is the requested size of the virtual memory blocks after the resize. An optional fifth argument, <i>new_address</i>, may be provided; see the description of <b>MREMAP_FIXED</b> below.</p>
<p>If the value of <i>old_size</i> is zero, and <i>old_address</i> refers to a shareable mapping (see the description of <b>MAP_SHARED</b> in <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)), then <b>mremap</b>() will create a new mapping of the same pages. <i>new_size</i> will be the size of the new mapping and the location of the new mapping may be specified with <i>new_address</i>; see the description of <b>MREMAP_FIXED</b> below. If a new mapping is requested via this method, then the <b>MREMAP_MAYMOVE</b> flag must also be specified.</p>
<p>The <i>flags</i> bit-mask argument may be 0, or include the following flags:</p>
<dl> 
<dt><b>MREMAP_MAYMOVE</b></dt> 
<dd>By default, if there is not sufficient space to expand a mapping at its current location, then <b>mremap</b>() fails. If this flag is specified, then the kernel is permitted to relocate the mapping to a new virtual address, if necessary. If the mapping is relocated, then absolute pointers into the old mapping location become invalid (offsets relative to the starting address of the mapping should be employed).</dd> 
<dt><b>MREMAP_FIXED</b> (since Linux 2.3.31)</dt> 
<dd>This flag serves a similar purpose to the <b>MAP_FIXED</b> flag of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). If this flag is specified, then <b>mremap</b>() accepts a fifth argument, <i>void *new_address</i>, which specifies a page-aligned address to which the mapping must be moved. Any previous mapping at the address range specified by <i>new_address</i> and <i>new_size</i> is unmapped.</dd>
<dd>If <b>MREMAP_FIXED</b> is specified, then <b>MREMAP_MAYMOVE</b> must also be specified.</dd> 
 
<dd>Since Linux 6.17, if <i>old_size</i> is equal to <i>new_size</i> and <b>MREMAP_FIXED</b> is specified, then <i>old_size</i> may span beyond the mapping in which <i>old_address</i> resides. In this case, gaps between mappings in the original range are maintained in the new range. The whole operation is performed atomically unless an error arises, in which case the operation may be partially completed, that is, some mappings may be moved and others not.</dd> 
 
<dd>Moving multiple mappings is not permitted if any of those mappings have either been registered with <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2), or map drivers that specify their own custom address mapping logic.</dd></dl>
<dl> 
<dt><b>MREMAP_DONTUNMAP</b> (since Linux 5.7)</dt> 
<dd>This flag, which must be used in conjunction with <b>MREMAP_MAYMOVE</b>, remaps mappings to a new address but does not unmap them from their original address.</dd>
<dd>The <b>MREMAP_DONTUNMAP</b> flag can be used only with mappings that are not <b>VM_DONTEXPAND</b> or <b>VM_PFNMAP</b>. Before Linux 5.13, the <b>MREMAP_DONTUNMAP</b> flag could be used only with private anonymous mappings (see the description of <b>MAP_PRIVATE</b> and <b>MAP_ANONYMOUS</b> in <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)).</dd> 
 
<dd>After completion, any access to the range specified by <i>old_address</i> and <i>old_size</i> will result in a page fault. The page fault will be handled by a <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2) handler if the address is in a range previously registered with <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2). Otherwise, the kernel allocates a zero-filled page to handle the fault.</dd> 
 
<dd>The <b>MREMAP_DONTUNMAP</b> flag may be used to atomically move a mapping while leaving the source mapped. See NOTES for some possible applications of <b>MREMAP_DONTUNMAP</b>.</dd></dl>
<p>If the memory segments specified by <i>old_address</i> and <i>old_size</i> are locked (using <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2) or similar), then this lock is maintained when the segments are resized and/or relocated. As a consequence, the amount of memory locked by the process may change.</p> <h2>RETURN VALUE</h2>
<p>On success <b>mremap</b>() returns a pointer to the new virtual memory area. On error, the value <b>MAP_FAILED</b> (that is, <i>(void *) -1</i>) is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The caller tried to expand a memory segment that is locked, but this was not possible without exceeding the <b>RLIMIT_MEMLOCK</b> resource limit.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Some address in the range <i>old_address</i> to <i>old_address</i>+<i>old_size</i> is an invalid virtual memory address for this process. You can also get <b>EFAULT</b> even if there exist mappings that cover the whole address space requested, but those mappings are of different types, and the <b>mremap</b>() operation being performed does not support this.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was given. Possible causes are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>old_address</i> was not page aligned;</dd> 
<dt>•</dt> 
<dd>a value other than <b>MREMAP_MAYMOVE</b> or <b>MREMAP_FIXED</b> or <b>MREMAP_DONTUNMAP</b> was specified in <i>flags</i>;</dd> 
<dt>•</dt> 
<dd><i>new_size</i> was zero;</dd> 
<dt>•</dt> 
<dd><i>new_size</i> or <i>new_address</i> was invalid;</dd> 
<dt>•</dt> 
<dd>the new address range specified by <i>new_address</i> and <i>new_size</i> overlapped the old address range specified by <i>old_address</i> and <i>old_size</i>;</dd> 
<dt>•</dt> 
<dd><b>MREMAP_FIXED</b> or <b>MREMAP_DONTUNMAP</b> was specified without also specifying <b>MREMAP_MAYMOVE</b>;</dd> 
<dt>•</dt> 
<dd><b>MREMAP_DONTUNMAP</b> was specified, but one or more pages in the range specified by <i>old_address</i> and <i>old_size</i> were not private anonymous;</dd> 
<dt>•</dt> 
<dd><b>MREMAP_DONTUNMAP</b> was specified and <i>old_size</i> was not equal to <i>new_size</i>;</dd> 
<dt>•</dt> 
<dd><i>old_size</i> was zero and <i>old_address</i> does not refer to a shareable mapping (but see BUGS);</dd> 
<dt>•</dt> 
<dd><i>old_size</i> was zero and the <b>MREMAP_MAYMOVE</b> flag was not specified.</dd>
</dl> <dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough memory was available to complete the operation. Possible causes are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The memory area cannot be expanded at the current virtual address, and the <b>MREMAP_MAYMOVE</b> flag is not set in <i>flags</i>. Or, there is not enough (virtual) memory available.</dd> 
<dt>•</dt> 
<dd><b>MREMAP_DONTUNMAP</b> was used causing a new mapping to be created that would exceed the (virtual) memory available. Or, it would exceed the maximum number of allowed mappings.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Prior to glibc 2.4, glibc did not expose the definition of <b>MREMAP_FIXED</b>, and the prototype for <b>mremap</b>() did not allow for the <i>new_address</i> argument.</p> <h2>NOTES</h2>
<p><b>mremap</b>() changes the mapping between virtual addresses and memory pages. This can be used to implement a very efficient <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3).</p>
<p>In Linux, memory is divided into pages. A process has (one or) several linear virtual memory segments. Each virtual memory segment has one or more mappings to real memory pages (in the page table). Each virtual memory segment has its own protection (access rights), which may cause a segmentation violation (<b>SIGSEGV</b>) if the memory is accessed incorrectly (e.g., writing to a read-only segment). Accessing virtual memory outside of the segments will also cause a segmentation violation.</p>
<p>If <b>mremap</b>() is used to move or expand an area locked with <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2) or equivalent, the <b>mremap</b>() call will make a best effort to populate the new area but will not fail with <b>ENOMEM</b> if the area cannot be populated.</p> <h3>MREMAP_DONTUNMAP use cases</h3>
<p>Possible applications for <b>MREMAP_DONTUNMAP</b> include:</p>
<dl> 
<dt>•</dt> 
<dd>Non-cooperative <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2): an application can yank out a virtual address range using <b>MREMAP_DONTUNMAP</b> and then employ a <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2) handler to handle the page faults that subsequently occur as other threads in the process touch pages in the yanked range.</dd> 
<dt>•</dt> 
<dd>Garbage collection: <b>MREMAP_DONTUNMAP</b> can be used in conjunction with <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2) to implement garbage collection algorithms (e.g., in a Java virtual machine). Such an implementation can be cheaper (and simpler) than conventional garbage collection techniques that involve marking pages with protection <b>PROT_NONE</b> in conjunction with the use of a <b>SIGSEGV</b> handler to catch accesses to those pages.</dd>
</dl> <h2>BUGS</h2>
<p>Before Linux 4.14, if <i>old_size</i> was zero and the mapping referred to by <i>old_address</i> was a private mapping (see the description of <b>MAP_PRIVATE</b> in <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)), <b>mremap</b>() created a new private mapping unrelated to the original mapping. This behavior was unintended and probably unexpected in user-space applications (since the intention of <b>mremap</b>() is to create a new mapping based on the original mapping). Since Linux 4.14, <b>mremap</b>() fails with the error <b>EINVAL</b> in this scenario.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3)</p>
<p>Your favorite text book on operating systems for more information on paged memory (e.g., <i>Modern Operating Systems</i> by Andrew S. Tanenbaum, <i>Inside Linux</i> by Randolph Bentson, <i>The Design of the UNIX Operating System</i> by Maurice J. Bach)</p>
