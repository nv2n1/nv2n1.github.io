---
title: "PAGEMAP_SCAN(2)"
name: "pagemap_scan"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pagemap_scan/"
description: "PAGEMAP_SCAN – get and/or clear page flags"
---

<p>PAGEMAP_SCAN – get and/or clear page flags</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fs.h&gt;  /* Definition of PAGE* and PM_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int pagemap_fd, PAGEMAP_SCAN, struct pm_scan_arg *arg);
#include &lt;linux/fs.h&gt;

struct pm_scan_arg {
    __u64  size;
    __u64  flags;
    __u64  start;
    __u64  end;
    __u64  walk_end;
    __u64  vec;
    __u64  vec_len;
    __u64  max_pages;
    __u64  category_inverted;
    __u64  category_mask;
    __u64  category_anyof_mask;
    __u64  return_mask;
};
struct page_region {
    __u64  start;
    __u64  end;
    __u64  categories;
};</code></pre><h2>DESCRIPTION</h2>
<p>This <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) is used to get and optionally clear some specific flags from page table entries. The information is returned with <b>PAGE_SIZE</b> granularity.</p>
<p>To start tracking the written state (flag) of a page or range of memory, the <b>UFFD_FEATURE_WP_ASYNC</b> must be enabled by <b>UFFDIO_API</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) on <b>userfaultfd</b> and memory range must be registered with <b>UFFDIO_REGISTER</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) in <b>UFFDIO_REGISTER_MODE_WP</b> mode.</p> <h3>Supported page flags</h3>
<p>The following page table entry flags are supported:</p>
<dl> 
<dt><b>PAGE_IS_WPALLOWED</b></dt> 
<dd>The page has asynchronous write-protection enabled.</dd> 
<dt><b>PAGE_IS_WRITTEN</b></dt> 
<dd>The page has been written to from the time it was write protected.</dd> 
<dt><b>PAGE_IS_FILE</b></dt> 
<dd>The page is file backed.</dd> 
<dt><b>PAGE_IS_PRESENT</b></dt> 
<dd>The page is present in the memory.</dd> 
<dt><b>PAGE_IS_SWAPPED</b></dt> 
<dd>The page is swapped.</dd> 
<dt><b>PAGE_IS_PFNZERO</b></dt> 
<dd>The page has zero PFN.</dd> 
<dt><b>PAGE_IS_HUGE</b></dt> 
<dd>The page is THP or Hugetlb backed.</dd>
</dl> <h3>Supported operations</h3>
<p>The get operation is always performed if the output buffer is specified. The other operations are as following:</p>
<dl> 
<dt><b>PM_SCAN_WP_MATCHING</b></dt> 
<dd>Write protect the matched pages.</dd> 
<dt><b>PM_SCAN_CHECK_WPASYNC</b></dt> 
<dd>Abort the scan when a page is found which doesn't have the Userfaultfd Asynchronous Write protection enabled.</dd>
</dl> <h3>The <i>struct</i> <i>pm_scan_arg</i> argument</h3>
<dl> 
<dt><b>size</b></dt> 
<dd>This field should be set to the size of the structure in bytes, as in <i>sizeof(struct pm_scan_arg)</i>.</dd> 
<dt><b>flags</b></dt> 
<dd>The operations to be performed are specified in it.</dd> 
<dt><b>start</b></dt> 
<dd>The starting address of the scan is specified in it.</dd> 
<dt><b>end</b></dt> 
<dd>The ending address of the scan is specified in it.</dd> 
<dt><b>walk_end</b></dt> 
<dd>The kernel returns the scan's ending address in it. The <i>walk_end</i> equal to <i>end</i> means that scan has completed on the entire range.</dd> 
<dt><b>vec</b></dt> 
<dd>The address of <i>page_region</i> array for output.</dd> 
<dt><b>vec_len</b></dt> 
<dd>The length of the <i>page_region</i> struct array.</dd> 
<dt><b>max_pages</b></dt> 
<dd>It is the optional limit for the number of output pages required.</dd> 
<dt><b>category_inverted</b></dt> 
<dd><b>PAGE_IS_</b><i>*</i> categories which values match if 0 instead of 1.</dd> 
<dt><b>category_mask</b></dt> 
<dd>Skip pages for which any <b>PAGE_IS_</b><i>*</i> category doesn't match.</dd> 
<dt><b>category_anyof_mask</b></dt> 
<dd>Skip pages for which no <b>PAGE_IS_</b><i>*</i> category matches.</dd> 
<dt><b>return_mask</b></dt> 
<dd><b>PAGE_IS_</b><i>*</i> categories that are to be reported in <i>page_region</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid arguments i.e., invalid <i>size</i> of the argument, invalid <i>flags</i>, invalid <i>categories</i>, the <i>start</i> address isn't aligned with <b>PAGE_SIZE</b>, or <i>vec_len</i> is specified when <i>vec</i> is NULL.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Invalid <i>arg</i> pointer, invalid <i>vec</i> pointer, or invalid address range specified by <i>start</i> and <i>end</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>No memory is available.</dd> 
<dt><b>EINTR</b></dt> 
<dd>Fatal signal is pending.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.7.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
