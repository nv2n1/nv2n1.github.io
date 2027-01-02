---
title: "hugetlbfs_find_path_for_size(3)"
name: "hugetlbfs_find_path_for_size"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hugetlbfs_find_path_for_size/"
description: "hugetlbfs_find_path, hugetlbfs_find_path_for_size – Locate an appropriate hugetlbfs mount point"
---

<p>hugetlbfs_find_path, hugetlbfs_find_path_for_size – Locate an appropriate hugetlbfs mount point</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
const char *hugetlbfs_find_path(void);
const char *hugetlbfs_find_path_for_size(long page_size);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a pathname for a mounted hugetlbfs filesystem for the appropriate huge page size. For hugetlbfs_find_path, the default huge page size is used (see gethugepagesize(3)). For hugetlbfs_find_path_for_size, a valid huge page size must be specified (see gethugepagesizes(3)).</p>
 <h2>RETURN VALUE</h2>
<p>On success, a non-NULL value is returned. On failure, NULL is returned.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7),</i> <i>gethugepagesize(3),</i> <i>gethugepagesizes(3)</i></p>
 <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
