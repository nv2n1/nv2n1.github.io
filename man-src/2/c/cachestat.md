---
title: "cachestat(2)"
name: "cachestat"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cachestat/"
description: "cachestat – query the page cache statistics of a file"
---

<p>cachestat – query the page cache statistics of a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int cachestat(unsigned int fd, struct cachestat_range *cstat_range,
              struct cachestat *cstat, unsigned int flags);
struct cachestat_range {
    __u64 off;
    __u64 len;
};
struct cachestat {
    __u64 nr_cache;
    __u64 nr_dirty;
    __u64 nr_writeback;
    __u64 nr_evicted;
    __u64 nr_recently_evicted;
};</code></pre><h2>DESCRIPTION</h2>
<p><b>cachestat()</b> queries the number of cached pages, dirty pages, pages marked for writeback, evicted pages, and recently evicted pages in the byte range specified by <i>.off</i> and <i>.len</i> in the <b>cachestat_range</b> structure.</p>
<p>An evicted page is one that was previously in the page cache but has since been evicted. A page is considered recently evicted if its reentry into the cache would indicate active usage under memory pressure.</p>
<p>The results are returned in a <b>cachestat</b> structure, pointed to by the <i>cstat</i> argument.</p>
<p>The <i>.off</i> and <i>.len</i> fields must be non-negative. If <i>.len &gt; 0</i>, the queried range is [<i>.off</i>, <i>.off+.len</i>]. If <i>len == 0</i>, the range is from <i>.off</i> to the end of the file.</p>
<p>The <i>flags</i> argument is reserved for future use and must be set to <b>0</b>.</p>
<p>Currently, <b>hugetlbfs</b> files are not supported.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>cachestat()</b> returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>cstat</i> or <i>cstat_range</i> point to an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>flags</i> value.</dd> 
<dt><b>EBADF</b></dt> 
<dd>Invalid file descriptor.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The file descriptor refers to a <b>hugetlbfs</b> file, which is unsupported.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 6.5.</p> <h2>CAVEATS</h2>
<p>Note that the status of a page may change after <b>cachestat()</b> retrieves it but before the values are returned to the application; thus, the values may be slightly outdated.</p>
