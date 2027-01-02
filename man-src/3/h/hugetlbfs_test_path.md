---
title: "hugetlbfs_test_path(3)"
name: "hugetlbfs_test_path"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hugetlbfs_test_path/"
description: "hugetlbfs_test_path – Determine whether a mount point is hugetlbfs"
---

<p>hugetlbfs_test_path – Determine whether a mount point is hugetlbfs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
int hugetlbfs_test_path(const char *mount);</code></pre><h2>DESCRIPTION</h2>
<p>The hugetlbfs_test_path() function determines whether a given pathname is in a hugetlbfs filesystem.</p>
 <h2>RETURN VALUE</h2>
<p>On success, 1 is returned for a hugetlbfs filesystem, or 0 for a non-hugetlbfs filesystem. On failure, -1 is returned and errno is set appropriately.</p>
 <h2>ERRORS</h2>
<p>Please see statfs(3) for possible values for errno.</p>

 <h2>SEE ALSO</h2>
<p><i>statfs(3),</i> <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p>
 <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
