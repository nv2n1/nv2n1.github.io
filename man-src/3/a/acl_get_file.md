---

title: "acl_get_file(3)"
name: "acl_get_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_file/"
description: "acl_get_file, acl_get_file_at – get an ACL by filename"
---

<p><code>acl_get_file</code>, <code>acl_get_file_at</code> – get an ACL by filename</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
acl_t
  
  acl_get_file(const char *path_p,
    acl_type_t type);
acl_t
  
  acl_get_file_at(int dirfd,
    const char *path_p, int
    at_flags, acl_type_t type);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_file</code>() function retrieves the access ACL associated with a file or directory, or the default ACL associated with a directory. The pathname for the file or directory is given in the argument <var>path_p</var>. If <var>path_p</var> is a symbolic link, <code>acl_get_file</code>() returns information about the file or directory the link refers to.</p>
<p>The ACL is placed into working storage and <code>acl_get_file</code>() returns a pointer to that storage.</p>
<p>In order to read an ACL from an object, a process must have read access to the object's attributes.</p>
<p>The value of the argument <var>type</var> is used to indicate whether the access ACL or the default ACL associated with <var>path_p</var> is returned. If <var>type</var> is <code>ACL_TYPE_ACCESS</code>, the access ACL of <var>path_p</var> is returned. If <var>type</var> is <code>ACL_TYPE_DEFAULT</code>, the default ACL of <var>path_p</var> is returned. If <var>type</var> is <code>ACL_TYPE_DEFAULT</code> and no default ACL is associated with the directory <var>path_p</var>, then an ACL containing zero ACL entries is returned. If <var>type</var> specifies a type of ACL that cannot be associated with <var>path_p</var>, then the function fails.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)acl_t</var> returned by <code>acl_get_file</code>() as an argument.</p> <h3><code>acl_get_file_at</code>()</h3>
<p>The <code>acl_get_file_at</code>() function operates in exactly the same way as <code>acl_get_file</code>(), except for the differences described here.</p>
<p>If the pathname given in <var>path_p</var> is relative, then it is interpreted relative to the directory referred to by the file descriptor <var>dirfd</var> (rather than relative to the current working directory of the calling process, as is done by <code>acl_get_file</code>()).</p>
<p>If <var>path_p</var> is relative and <var>dirfd</var> is the special value <code>AT_FDCWD</code>, then <var>path_p</var> is interpreted relative to the current working directory of the calling process (like <code>acl_get_file</code>()).</p>
<p>If <var>path_p</var> is absolute, then <var>dirfd</var> is ignored.</p>
<p>The <var>at_flags</var> argument can either be 0, or include one or more of the following flags ORed:</p>
<dl> 
<dt><code>AT_EMPTY_PATH</code></dt> 
<dd>If <var>path_p</var> is an empty string, operate on the file referred to by <var>dirfd</var> (which may have been obtained using the <a href="/docs/linux/man/2-open/">open</a>(2) <code>O_PATH</code> flag). In this case, <var>dirfd</var> can refer to any type of file, not just a directory, and the behavior of <code>acl_get_file_at</code>() is similar to that of <code>acl_get_fd</code>().</dd> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path_p</var> refers to a symbolic link, do not dereference it: instead, fail the operation and set the global variable <var>errno</var> to <code>ENOTSUP</code>. This indicates that the symbolic link cannot have ACLs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the <code>acl_get_file</code>() and <code>acl_get_file_at</code>() functions return a pointer to the working storage. On error, a value of <code>(acl_t)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_file</code>() and <code>acl_get_file_at</code>() functions return a value of <code>(acl_t)NULL</code> and set <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix or the object exists and the process does not have appropriate access rights. <p>Argument <var>type</var> specifies a type of ACL that cannot be associated with <var>path_p</var>.</p> </dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>path_p</var> is relative but the argument <var>dirfd</var> is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>type</var> is not <code>ACL_TYPE_ACCESS</code> or <code>ACL_TYPE_DEFAULT</code>. <p>An invalid flag was specified in the <var>at_flags</var> argument.</p> </dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The length of the argument <var>path_p</var> is too long.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named object does not exist or the argument <var>path_p</var> points to an empty string.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The ACL working storage requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory. <p>The argument <var>path_p</var> is relative and the argument <var>dirfd</var> is a file descriptor referring to a file other than a directory.</p> </dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The argument <var>at_flags</var> includes the flag <code>AT_SYMLINK_NOFOLLOW</code> and <var>path_p</var> is a symbolic link. <p>The file system on which the file identified by <var>path_p</var> is located does not support ACLs, or ACLs are disabled.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p>
<p>Function <code>acl_get_file_at</code>() is a Linux specific extension.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a>(3), <a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
