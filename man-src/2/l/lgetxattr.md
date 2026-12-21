---

title: "lgetxattr(2)"
name: "lgetxattr"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lgetxattr/"
description: "getxattr, lgetxattr, fgetxattr – retrieve an extended attribute value"
---

<p>getxattr, lgetxattr, fgetxattr – retrieve an extended attribute value</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/xattr.h&gt;
ssize_t getxattr(size_t size;
                 const char *path, const char *name,
                 void value[size], size_t size);
ssize_t lgetxattr(size_t size;
                 const char *path, const char *name,
                 void value[size], size_t size);
ssize_t fgetxattr(size_t size;
                 int fd, const char *name,
                 void value[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Extended attributes are <i>name</i>:<i>value</i> pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) data). A complete overview of extended attributes concepts can be found in <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7).</p>
<p><b>getxattr</b>() retrieves the value of the extended attribute identified by <i>name</i> and associated with the given <i>path</i> in the filesystem. The attribute value is placed in the buffer pointed to by <i>value</i>; <i>size</i> specifies the size of that buffer. The return value of the call is the number of bytes placed in <i>value</i>.</p>
<p><b>lgetxattr</b>() is identical to <b>getxattr</b>(), except in the case of a symbolic link, where the link itself is interrogated, not the file that it refers to.</p>
<p><b>fgetxattr</b>() is identical to <b>getxattr</b>(), only the open file referred to by <i>fd</i> (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) is interrogated in place of <i>path</i>.</p>
<p>An extended attribute <i>name</i> is a null-terminated string. The name includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode. The value of an extended attribute is a chunk of arbitrary textual or binary data that was assigned using <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2).</p>
<p>If <i>size</i> is specified as zero, these calls return the current size of the named extended attribute (and leave <i>value</i> unchanged). This can be used to determine the size of the buffer that should be supplied in a subsequent call. (But, bear in mind that there is a possibility that the attribute value may change between the two calls, so that it is still necessary to check the return status from the second call.)</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return a nonnegative value which is the size (in bytes) of the extended attribute value. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The size of the attribute value is larger than the maximum size allowed; the attribute cannot be retrieved. This can happen on filesystems that support very large attribute values such as NFSv4, for example.</dd> 
<dt><b>ENODATA</b></dt> 
<dd>The named attribute does not exist, or the process has no access to this attribute.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Extended attributes are not supported by the filesystem, or are disabled.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The <i>size</i> of the <i>value</i> buffer is too small to hold the result.</dd>
</dl>
<p>In addition, the errors documented in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) can also occur.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4, glibc 2.3.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-removexattr/">removexattr</a></b>(2), <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
