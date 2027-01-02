---
title: "gethugepagesizes(3)"
name: "gethugepagesizes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gethugepagesizes/"
description: "gethugepagesizes – Get the system supported huge page sizes"
---

<p>gethugepagesizes – Get the system supported huge page sizes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hugetlbfs.h&gt;
int gethugepagesizes(long pagesizes[], int n_elem);</code></pre><h2>DESCRIPTION</h2>
<p>The gethugepagesizes() function returns either the number of system supported huge page sizes or the sizes themselves. If <b>pagesizes</b> is NULL and <b>n_elem</b> is 0, then the number of huge pages the system supports is returned. Otherwise, <b>pagesizes</b> is filled with at most <b>n_elem</b> page sizes.</p>
 <h2>RETURN VALUE</h2>
<p>On success, either the number of huge page sizes supported by the system or the number of huge page sizes stored in pagesizes is returned. On failure, -1 is returned and errno is set appropriately.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><b>n_elem</b> is less than zero or <b>n_elem</b> is greater than zero and <b>pagesizes</b> is NULL.</dd>
</dl>
<p>Also see <a href="/docs/linux/man/3-opendir/">opendir</a>(3) for other possible values for errno. This error occurs when the sysfs directory exists but cannot be opened.</p>
 <h2>NOTES</h2>
<p>This call will return all huge page sizes as reported by the kernel. Not all of these sizes may be usable by the programmer since mount points may not be available for all sizes. To test whether a size will be usable by <b>libhugetlbfs</b>, hugetlbfs_find_path_for_size() can be called on a specific size to see if a mount point is configured.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-oprofile/">oprofile</a>(1),</i> <i><a href="/docs/linux/man/3-opendir/">opendir</a>(3),</i> <i>hugetlbfs_find_path_for_size(3),</i> <i><a href="/docs/linux/man/7-libhugetlbfs/">libhugetlbfs</a>(7)</i></p>
 <h2>AUTHORS</h2>
<p>libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.</p>
