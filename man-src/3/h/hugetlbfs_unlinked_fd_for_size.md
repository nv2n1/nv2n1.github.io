---
title: "hugetlbfs_unlinked_fd_for_size(3)"
name: "hugetlbfs_unlinked_fd_for_size"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hugetlbfs_unlinked_fd_for_size/"
description: "hugetlbfs_unlinked_fd, hugetlbfs_unlinked_fd_for_size – Obtain a file descriptor for a new unlinked file in hugetlbfs"
---

<p>hugetlbfs_unlinked_fd, hugetlbfs_unlinked_fd_for_size – Obtain a file descriptor for a new unlinked file in hugetlbfs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
int hugetlbfs_unlinked_fd(void);
int hugetlbfs_unlinked_fd_for_size(long page_size);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return an open file descriptor for a unique, newly-created file in a hugetlbfs filesystem. To avoid leaking hugepages, the file is unlinked automatically before the function returns.</p>
<p>For hugetlbfs_unlinked_fd, the default huge page size is used (see gethugepagesize(3)). For hugetlbfs_unlinked_fd_for_size, a valid huge page size must be specified (see gethugepagesizes(3)).</p>
 <h2>RETURN VALUE</h2>
<p>On success, a valid open file descriptor is returned. On failure, -1 is returned and errno may be set appropriately.</p>
 <h2>SEE ALSO</h2>
<p><i>gethugepagesize(3),</i> <i>gethugepagesizes(3),</i> <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3),</i> <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p>
 <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
