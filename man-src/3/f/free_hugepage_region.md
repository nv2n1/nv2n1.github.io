---
title: "free_hugepage_region(3)"
name: "free_hugepage_region"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_hugepage_region/"
description: "get_hugepage_region, free_hugepage_region – Allocate and free regions of memory that use hugepages where possible"
---

<p>get_hugepage_region, free_hugepage_region – Allocate and free regions of memory that use hugepages where possible</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
void *get_hugepage_region(size_t len, ghr_t flags);
void free_hugepage_region(void *ptr);</code></pre><h2>DESCRIPTION</h2>
<p><b>get_hugepage_region()</b> allocates a memory region <b>len</b> bytes in size backed by hugepages. Hugepages may be of benefit to applications that use large amounts of address space and suffer a performance hit due to TLB misses. Wall-clock time or oprofile can be used to determine if there is a performance benefit from using hugepages or not.</p>
<p>Unlike <b>get_huge_pages()</b>, <b>len</b> does not have to be hugepage-aligned although memory may be wasted due to alignment. The caller may also specify that base pages be used in the event there are no hugepages available.</p>
<p>The <b>flags</b> argument changes the behaviour of the function. Flags may be or'd together.</p>

<dl> 
<dt><b>GHR_FALLBACK</b></dt> 
<dd>Use base pages if there are an insufficient number of huge pages.  </dd> 
<dt><b>GHR_STRICT</b></dt> 
<dd>Use hugepages or return NULL.  </dd> 
<dt><b>GHR_COLOR</b></dt> 
<dd>When specified, bytes that would be wasted due to alignment are used to color the buffer by offsetting it by a random cacheline within the hugepage. This avoids a performance problem whereby multiple buffers use the same cache lines at the same offsets. If it is not important that the start of the buffer be page-aligned, specify this flag.  </dd> 
<dt><b>GHR_DEFAULT</b></dt> 
<dd>The library chooses a sensible combination of flags for allocating a region of memory. The current default is: 	GHR_FALLBACK | GHR_COLOR  </dd>
</dl>
<p><b>free_hugepage_region()</b> frees a region of memory allocated by <b>get_hugepage_region()</b>. The behaviour of the function if another pointer is used, valid or otherwise, is undefined.</p>
 <h2>RETURN VALUE</h2>
<p>On success, a pointer is returned for to the allocated memory. On error, NULL is returned. errno will be set based on what the failure of mmap() was due to.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-oprofile/">oprofile</a>(1)</i> , <i>gethugepagesize(3)</i> , <i>get_huge_pages(3)</i> , <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p> <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
