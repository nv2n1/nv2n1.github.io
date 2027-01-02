---
title: "free_huge_pages(3)"
name: "free_huge_pages"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_huge_pages/"
description: "get_huge_pages, free_huge_pages – Allocate and free hugepages"
---

<p>get_huge_pages, free_huge_pages – Allocate and free hugepages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
void *get_huge_pages(size_t len, ghp_t flags);
void free_huge_pages(void *ptr);</code></pre><h2>DESCRIPTION</h2>
<p><b>get_huge_pages()</b> allocates a memory region <b>len</b> bytes in size backed by hugepages. Hugepages may be of benefit to applications that use large amounts of address space and suffer a performance hit due to TLB misses. Wall-clock time or oprofile can be used to determine if there is a performance benefit from using hugepages or not.</p>
<p>The <b>len</b> parameter must be hugepage-aligned. In the current implementation, only the default hugepage size may be allocated via this function. Use <b>gethugepagesize</b> to discover what the alignment should be.</p>
<p>The <b>flags</b> argument changes the behaviour of the function. Flags may be or'd together.</p>

<dl> 
<dt><b>GHP_DEFAULT</b></dt> 
<dd> <p>Allocate a region of memory of the requested length backed by hugepages of the default hugepage size. Return NULL if sufficient pages are not available</p>  </dd>
</dl>
<p><b>free_huge_pages()</b> frees a region of memory allocated by <b>get_huge_pages()</b>. The behaviour of the function if another pointer is used, valid or otherwise, is undefined.</p>
 <h2>RETURN VALUE</h2>
<p>On success, a pointer is returned to the allocated memory. On error, NULL is returned. errno will be set based on what the failure of mmap() was due to.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-oprofile/">oprofile</a>(1)</i> , <i>gethugepagesize(3)</i> , <i>get_hugepage_region(3)</i> , <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p> <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
