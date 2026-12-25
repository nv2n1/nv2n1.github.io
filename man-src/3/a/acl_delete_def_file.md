---

title: "acl_delete_def_file(3)"
name: "acl_delete_def_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_delete_def_file/"
description: "acl_delete_def_file, acl_delete_def_file_at – delete a default ACL by filename"
---

<p><code>acl_delete_def_file</code>, <code>acl_delete_def_file_at</code> – delete a default ACL by filename</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_delete_def_file(const char
    *path_p);
int
  
  acl_delete_def_file_at(int
    dirfd, const char *path_p, int
    at_flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_delete_def_file</code>() function deletes a default ACL from the directory whose pathname is given in <var>path_p</var>. If <var>path_p</var> is a symbolic link, <code>acl_delete_def_file</code>() operates on the directory the link refers to.</p>
<p>The effective user ID of the process must match the owner of the file or directory or the process must have the CAP_FOWNER capability for the request to succeed.</p>
<p>If the argument <var>path_p</var> is not a directory, then the function fails. It is no error if the directory whose pathname is pointed to by the argument <var>path_p</var> does not have a default ACL.</p> <h3><code>acl_delete_def_file_at</code>()</h3>
<p>The <code>acl_delete_def_file_at</code>() function operates in exactly the same way as <code>acl_delete_def_file</code>(), except for the differences described here.</p>
<p>If the pathname given in <var>path_p</var> is relative, then it is interpreted relative to the directory referred to by the file descriptor <var>dirfd</var> (rather than relative to the current working directory of the calling process, as is done by <code>acl_delete_def_file</code>()).</p>
<p>If <var>path_p</var> is relative and <var>dirfd</var> is the special value <code>AT_FDCWD</code>, then <var>path_p</var> is interpreted relative to the current working directory of the calling process (like <code>acl_delete_def_file</code>()).</p>
<p>If <var>path_p</var> is absolute, then <var>dirfd</var> is ignored.</p>
<p>The <var>at_flags</var> argument can either be 0, or include one or more of the following flags ORed:</p>
<dl> 
<dt><code>AT_EMPTY_PATH</code></dt> 
<dd>If <var>path_p</var> is an empty string, operate on the file referred to by <var>dirfd</var> (which may have been obtained using the <a href="/docs/linux/man/2-open/">open</a>(2) <code>O_PATH</code> flag). In this case, <var>dirfd</var> can refer to any type of file, not just a directory.</dd> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path_p</var> refers to a symbolic link, do not dereference it: instead, fail the operation and set the global variable <var>errno</var> to <code>ENOTSUP</code>. This indicates that the symbolic link cannot have ACLs.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <code>acl_delete_def_file</code>() and <code>acl_delete_def_file_at</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_delete_def_file</code>() and <code>acl_delete_def_file_at</code>() functions return the value <code>-1</code> and set <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>path_p</var> is relative but the argument <var>dirfd</var> is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The file referred to by <var>path_p</var> is not a directory. <p>An invalid flag was specified in the <var>at_flags</var> argument.</p> </dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory. <p>The argument <var>path_p</var> is relative and the argument <var>dirfd</var> is a file descriptor referring to a file other than a directory.</p> </dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The argument <var>at_flags</var> includes the flag <code>AT_SYMLINK_NOFOLLOW</code> and <var>path_p</var> is a symbolic link. <p>The file system on which the file identified by <var>path_p</var> is located does not support ACLs, or ACLs are disabled.</p> </dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have appropriate privilege to perform the operation to delete the default ACL.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>This function requires modification of a file system which is currently read-only.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p>
<p>Function <code>acl_delete_def_file_at</code>() is a Linux specific extension.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
