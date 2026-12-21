---

title: "fremovexattr(2)"
name: "fremovexattr"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fremovexattr/"
description: "removexattr, lremovexattr, fremovexattr – remove an extended attribute"
---

<p>removexattr, lremovexattr, fremovexattr – remove an extended attribute</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/xattr.h&gt;
int removexattr(const char *path, const char *name);
int lremovexattr(const char *path, const char *name);
int fremovexattr(int fd, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Extended attributes are <i>name</i>:<i>value</i> pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) data). A complete overview of extended attributes concepts can be found in <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7).</p>
<p><b>removexattr</b>() removes the extended attribute identified by <i>name</i> and associated with the given <i>path</i> in the filesystem.</p>
<p><b>lremovexattr</b>() is identical to <b>removexattr</b>(), except in the case of a symbolic link, where the extended attribute is removed from the link itself, not the file that it refers to.</p>
<p><b>fremovexattr</b>() is identical to <b>removexattr</b>(), only the extended attribute is removed from the open file referred to by <i>fd</i> (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) in place of <i>path</i>.</p>
<p>An extended attribute name is a null-terminated string. The <i>name</i> includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENODATA</b></dt> 
<dd>The named attribute does not exist.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Extended attributes are not supported by the filesystem, or are disabled.</dd>
</dl>
<p>In addition, the errors documented in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) can also occur.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4, glibc 2.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2), <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
