---

title: "acl_set_file(3)"
name: "acl_set_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_set_file/"
description: "acl_set_file, acl_set_file_at – set an ACL by filename"
---

<p><code>acl_set_file</code>, <code>acl_set_file_at</code> – set an ACL by filename</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_set_file(const char *path_p,
    acl_type_t type, acl_t acl);
int
  
  acl_set_file_at(int dirfd,
    const char *path_p, int
    at_flags, acl_type_t type, acl_t
    acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_set_file</code>() function associates an access ACL with a file or directory, or associates a default ACL with a directory. The pathname for the file or directory is given in the argument <var>path_p</var>. If <var>path_p</var> is a symbolic link, <code>acl_set_file</code>() operates on the file or directory the link refers to.</p>
<p>The effective user ID of the process must match the owner of the file or directory or the process must have the CAP_FOWNER capability for the request to succeed.</p>
<p>The value of the argument <var>type</var> is used to indicate whether the access ACL or the default ACL associated with <var>path_p</var> is being set. If the <var>type</var> parameter is <code>ACL_TYPE_ACCESS</code>, the access ACL of <var>path_p</var> shall be set. If the <var>type</var> parameter is <code>ACL_TYPE_DEFAULT</code>, the default ACL of <var>path_p</var> shall be set. If the argument <var>type</var> specifies a type of ACL that cannot be associated with <var>path_p</var>, then the function fails.</p>
<p>The <var>acl</var> parameter must reference a valid ACL according to the rules described on the <a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3) manual page if the <var>type</var> parameter is <code>ACL_TYPE_ACCESS</code>, and must either reference a valid ACL or an ACL with zero ACL entries if the <var>type</var> parameter is <code>ACL_TYPE_DEFAULT</code>. If the <var>acl</var> parameter references an empty ACL, then the <code>acl_set_file</code>() function removes any default ACL associated with the directory referred to by the <var>path_p</var> parameter.</p> <h3><code>acl_set_file_at</code>()</h3>
<p>The <code>acl_set_file_at</code>() function operates in exactly the same way as <code>acl_set_file</code>(), except for the differences described here.</p>
<p>If the pathname given in <var>path_p</var> is relative, then it is interpreted relative to the directory referred to by the file descriptor <var>dirfd</var> (rather than relative to the current working directory of the calling process, as is done by <code>acl_set_file</code>()).</p>
<p>If <var>path_p</var> is relative and <var>dirfd</var> is the special value <code>AT_FDCWD</code>, then <var>path_p</var> is interpreted relative to the current working directory of the calling process (like <code>acl_set_file</code>()).</p>
<p>If <var>path_p</var> is absolute, then <var>dirfd</var> is ignored.</p>
<p>The <var>at_flags</var> argument can either be 0, or include one or more of the following flags ORed:</p>
<dl> 
<dt><code>AT_EMPTY_PATH</code></dt> 
<dd>If <var>path_p</var> is an empty string, operate on the file referred to by <var>dirfd</var> (which may have been obtained using the <a href="/docs/linux/man/2-open/">open</a>(2) <code>O_PATH</code> flag). In this case, <var>dirfd</var> can refer to any type of file, not just a directory, and the behavior of <code>acl_set_file_at</code>() is similar to that of <code>acl_set_fd</code>().</dd> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path_p</var> refers to a symbolic link, do not dereference it: instead, fail the operation and set the global variable <var>errno</var> to <code>ENOTSUP</code>. This indicates that the symbolic link cannot have ACLs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <code>acl_set_file</code>() and <code>acl_set_file_at</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_set_file</code>() and <code>acl_set_file_at</code>() functions return <code>-1</code> and set <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix or the object exists and the process does not have appropriate access rights. <p>Argument <var>type</var> specifies a type of ACL that cannot be associated with <var>path_p</var>.</p> </dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>path_p</var> is relative but the argument <var>dirfd</var> is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> does not point to a valid ACL. <p>The ACL has more entries than the file referred to by <var>path_p</var> can obtain.</p> <p>The <var>type</var> parameter is not <code>ACL_TYPE_ACCESS</code> or <code>ACL_TYPE_DEFAULT</code>.</p> <p>The <var>type</var> parameter is <code>ACL_TYPE_DEFAULT</code>, but the file referred to by <var>path_p</var> is not a directory.</p> <p>An invalid flag was specified in the <var>at_flags</var> argument.</p> </dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The length of the argument <var>path_p</var> is too long.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named object does not exist or the argument <var>path_p</var> points to an empty string.</dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>The directory or file system that would contain the new ACL cannot be extended or the file system is out of file allocation resources.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory. <p>The argument <var>path_p</var> is relative and the argument <var>dirfd</var> is a file descriptor referring to a file other than a directory.</p> </dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The argument <var>at_flags</var> includes the flag <code>AT_SYMLINK_NOFOLLOW</code> and <var>path_p</var> is a symbolic link. <p>The file identified by <var>path_p</var> cannot be associated with the ACL because the file system on which the file is located does not support this.</p> </dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have appropriate privilege to perform the operation to set the ACL.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>This function requires modification of a file system which is currently read-only.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p>
<p>The behavior of <code>acl_set_file</code>() when the <var>acl</var> parameter refers to an empty ACL and the <var>type</var> parameter is <code>ACL_TYPE_DEFAULT</code> is an extension in the Linux implementation, in order that all values returned by <code>acl_get_file</code>() can be passed to <code>acl_set_file</code>(). The POSIX.1e function for removing a default ACL is <code>acl_delete_def_file</code>().</p>
<p>Function <code>acl_get_file_at</code>() is a Linux specific extension.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_delete_def_file/">acl_delete_def_file</a>(3), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a>(3), <a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
