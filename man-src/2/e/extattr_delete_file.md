---
title: "extattr_delete_file(2)"
name: "extattr_delete_file"
section: "2"
letter: "e"
url: "/docs/linux/man/2-extattr_delete_file/"
description: "extattr_delete_file – system calls to manipulate VFS extended attributes"
---

<p><code>extattr_get_fd</code>, <code>extattr_set_fd</code>, <code>extattr_delete_fd</code>, <code>extattr_list_fd</code>, <code>extattr_get_file</code>, <code>extattr_set_file</code>, <code>extattr_delete_file</code>, <code>extattr_list_file</code>, <code>extattr_get_link</code>, <code>extattr_set_link</code>, <code>extattr_delete_link</code>, <code>extattr_list_link</code> – system calls to manipulate VFS extended attributes</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/extattr.h&gt;
ssize_t
extattr_get_fd(int fd, int attrnamespace, const char *attrname, void *data, size_t nbytes);
ssize_t
extattr_set_fd(int fd, int attrnamespace, const char *attrname, const void *data, size_t nbytes);
int
extattr_delete_fd(int fd, int attrnamespace, const char *attrname);
ssize_t
extattr_list_fd(int fd, int attrnamespace, void *data, size_t nbytes);
ssize_t
extattr_get_file(const char *path, int attrnamespace, const char *attrname, void *data, size_t nbytes);
ssize_t
extattr_set_file(const char *path, int attrnamespace, const char *attrname, const void *data, size_t nbytes);
int
extattr_delete_file(const char *path, int attrnamespace, const char *attrname);
ssize_t
extattr_list_file(const char *path, int attrnamespace, void *data, size_t nbytes);
ssize_t
extattr_get_link(const char *path, int attrnamespace, const char *attrname, void *data, size_t nbytes);
ssize_t
extattr_set_link(const char *path, int attrnamespace, const char *attrname, const void *data, size_t nbytes);
int
extattr_delete_link(const char *path, int attrnamespace, const char *attrname);
ssize_t
extattr_list_link(const char *path, int attrnamespace, void *data, size_t nbytes);</code></pre><h2>DESCRIPTION</h2>
<p>Named extended attributes are meta-data associated with vnodes representing files and directories. They exist as &quot;<code>name=value</code>&quot; pairs within a set of namespaces.</p>
<p>The <code>extattr_get_file</code>() system call retrieves the value of the specified extended attribute into a buffer pointed to by <var>data</var> of size <var>nbytes</var>. The <code>extattr_set_file</code>() system call sets the value of the specified extended attribute to the data described by <var>data</var>. The <code>extattr_delete_file</code>() system call deletes the extended attribute specified. The <code>extattr_list_file</code>() returns a list of attributes present in the requested namespace. Each list entry consists of a single byte containing the length of the attribute name, followed by the attribute name. The attribute name is not terminated by ASCII 0 (nul). The <code>extattr_get_file</code>(), and <code>extattr_list_file</code>() calls consume the <var>data</var> and <var>nbytes</var> arguments in the style of <a href="/docs/linux/man/2-read/">read</a>(2); <code>extattr_set_file</code>() consumes these arguments in the style of <a href="/docs/linux/man/2-write/">write</a>(2).</p>
<p>If <var>data</var> is <code>NULL</code> in a call to <code>extattr_get_file</code>() and <code>extattr_list_file</code>() then the size of defined extended attribute data will be returned, rather than the quantity read, permitting applications to test the size of the data without performing a read. The <code>extattr_delete_link</code>(), <code>extattr_get_link</code>(), and <code>extattr_set_link</code>() system calls behave in the same way as their _file counterparts, except that they do not follow symlinks.</p>
<p>The <code>extattr_get_fd</code>(), <code>extattr_set_fd</code>(), <code>extattr_delete_fd</code>(), and <code>extattr_list_fd</code>(), calls are identical to their &quot;<code>_file</code>&quot; counterparts except for the first argument. The &quot;<code>_fd</code>&quot; functions take a file descriptor, while the &quot;<code>_file</code>&quot; functions take a path. Both arguments describe a file associated with the extended attribute that should be manipulated.</p>
<p>The following arguments are common to all the system calls described here:</p>
<dl> 
<dt><var>attrnamespace</var></dt> 
<dd>the namespace in which the extended attribute resides; see extattr(9)</dd> 
<dt><var>attrname</var></dt> 
<dd>the name of the extended attribute</dd>
</dl>
<p>Named extended attribute semantics vary by file system implementing the call. Not all operations may be supported for a particular attribute. Additionally, the format of the data in <var>data</var> is attribute-specific.</p>
<p>For more information on named extended attributes, please see extattr(9).</p> <h2>CAVEAT</h2>
<p>This interface is under active development, and as such is subject to change as applications are adapted to use it. Developers are discouraged from relying on its stability.</p> <h2>RETURN VALUES</h2>
<p>If successful, the <code>extattr_get_file</code>(), <code>extattr_set_file</code>(), and <code>extattr_list_file</code>() calls return the number of bytes that were read or written from the <var>data</var>, respectively, or if <var>data</var> was <code>NULL</code>, then <code>extattr_get_file</code>() and <code>extattr_list_file</code>() return the number of bytes available to read. If any of the calls are unsuccessful, the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p> <br/> The <code>extattr_delete_file</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following errors may be returned by the system calls themselves. Additionally, the file system implementing the call may return any other errors it desires.</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>attrnamespace</var> and <var>attrname</var> arguments, or the memory range defined by <var>data</var> and <var>nbytes</var> point outside the process's allocated address space.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The attribute name was longer than <code>EXTATTR_MAXNAMELEN</code>.</dd>
</dl>
<p>The <code>extattr_get_fd</code>(), <code>extattr_set_fd</code>(), <code>extattr_delete_fd</code>(), and <code>extattr_list_fd</code>() system calls may also fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The file descriptor referenced by <var>fd</var> was invalid.</dd>
</dl>
<p>Additionally, the <code>extattr_get_file</code>(), <code>extattr_set_file</code>(), and <code>extattr_delete_file</code>() calls may also fail due to the following errors:</p>
<dl> 
<dt>[<code>ENOATTR</code>]</dt> 
<dd>The requested attribute was not defined for this file.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>A component of the path name that must exist does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd>
</dl> <h2>SEE ALSO</h2>
<p>extattr(3), getextattr(8), setextattr(8), extattr(9), VOP_GETEXTATTR(9), VOP_SETEXTATTR(9)</p> <h2>HISTORY</h2>
<p>Extended attribute support was developed as part of the TrustedBSD Project, and introduced in FreeBSD 5.0. It was developed to support security extensions requiring additional labels to be associated with each file or directory.</p> <h2>BUGS</h2>
<p>In earlier versions of this API, passing an empty string for the attribute name to <code>extattr_get_fd</code>(), <code>extattr_get_file</code>(), or <code>extattr_get_link</code>() would return the list of attributes defined for the target object. This interface has been deprecated in preference to using the explicit list API, and should not be used.</p>
