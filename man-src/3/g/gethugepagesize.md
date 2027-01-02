---
title: "gethugepagesize(3)"
name: "gethugepagesize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gethugepagesize/"
description: "gethugepagesize – Get the default huge page size"
---

<p>gethugepagesize – Get the default huge page size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
long gethugepagesize(void)</code></pre><h2>DESCRIPTION</h2>
<p>The gethugepagesize() function returns the default huge page size used by libhugetlbfs. This will be either the system default, or a valid value set by the environment variable <b>HUGETLB_DEFAULT_PAGE_SIZE</b>.</p>
<p>If the system does not support any huge page sizes an error is returned.</p>
 <h2>RETURN VALUE</h2>
<p>On success, the default huge page size is returned. On failure, -1 is returned and errno is set appropriately.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The system does not support huge pages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p>
 <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
