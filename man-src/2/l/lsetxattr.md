---

title: "lsetxattr(2)"
name: "lsetxattr"
section: "2"
letter: "l"
url: "/docs/linux/man/2-lsetxattr/"
description: "setxattr, lsetxattr, fsetxattr – set an extended attribute value"
---

<p>setxattr, lsetxattr, fsetxattr – set an extended attribute value</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/xattr.h&gt;
int setxattr(size_t size;
              const char *path, const char *name,
              const void value[size], size_t size, int flags);
int lsetxattr(size_t size;
              const char *path, const char *name,
              const void value[size], size_t size, int flags);
int fsetxattr(size_t size;
              int fd, const char *name,
              const void value[size], size_t size, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>Extended attributes are <i>name</i>:<i>value</i> pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) data). A complete overview of extended attributes concepts can be found in <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7).</p>
<p><b>setxattr</b>() sets the <i>value</i> of the extended attribute identified by <i>name</i> and associated with the given <i>path</i> in the filesystem. The <i>size</i> argument specifies the size (in bytes) of <i>value</i>; a zero-length value is permitted.</p>
<p><b>lsetxattr</b>() is identical to <b>setxattr</b>(), except in the case of a symbolic link, where the extended attribute is set on the link itself, not the file that it refers to.</p>
<p><b>fsetxattr</b>() is identical to <b>setxattr</b>(), only the extended attribute is set on the open file referred to by <i>fd</i> (as returned by <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) in place of <i>path</i>.</p>
<p>An extended attribute name is a null-terminated string. The <i>name</i> includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode. The <i>value</i> of an extended attribute is a chunk of arbitrary textual or binary data of specified length.</p>
<p>By default (i.e., <i>flags</i> is zero), the extended attribute will be created if it does not exist, or the value will be replaced if the attribute already exists. To modify these semantics, one of the following values can be specified in <i>flags</i>:</p>
<dl> 
<dt><b>XATTR_CREATE</b></dt> 
<dd>Perform a pure create, which fails if the named attribute exists already.</dd> 
<dt><b>XATTR_REPLACE</b></dt> 
<dd>Perform a pure replace operation, which fails if the named attribute does not already exist.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EDQUOT</b></dt> 
<dd>Disk quota limits meant that there is insufficient space remaining to store the extended attribute.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><b>XATTR_CREATE</b> was specified, and the attribute exists already.</dd> 
<dt><b>ENODATA</b></dt> 
<dd><b>XATTR_REPLACE</b> was specified, and the attribute does not exist.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is insufficient space remaining to store the extended attribute.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The namespace prefix of <i>name</i> is not valid.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Extended attributes are not supported by the filesystem, or are disabled,</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file is marked immutable or append-only. (See <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const).)</dd>
</dl>
<p>In addition, the errors documented in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) can also occur.</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The size of <i>name</i> or <i>value</i> exceeds a filesystem-specific limit.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4, glibc 2.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1), <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1), <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2), <b><a href="/docs/linux/man/2-listxattr/">listxattr</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-removexattr/">removexattr</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
