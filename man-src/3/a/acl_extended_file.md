---

title: "acl_extended_file(3)"
name: "acl_extended_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_extended_file/"
description: "acl_extended_file, acl_extended_file_at, acl_extended_file_nofollow – test for information in ACLs by file name"
---

<p><code>acl_extended_file</code>, <code>acl_extended_file_at</code>, <code>acl_extended_file_nofollow</code> – test for information in ACLs by file name</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_extended_file(const char
    *path_p);
int
  
  acl_extended_file_at(int dirfd,
    const char *path_p, int
    at_flags);
int
  
  acl_extended_file_nofollow(const char
    *path_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_extended_file</code>() function returns <code>1</code> if the file or directory whose pathname is given in <var>path_p</var> is associated with an extended access ACL, or if the directory referred to by <var>path_p</var> is associated with a default ACL. The function returns <code>0</code> if the file has neither an extended access ACL nor a default ACL. If <var>path_p</var> is a symbolic link, <code>acl_extended_file</code>() returns information about the file or directory the link refers to.</p>
<p>An extended ACL is an ACL that contains entries other than the three required entries of tag types ACL_USER_OBJ, ACL_GROUP_OBJ and ACL_OTHER. If the result of the <code>acl_extended_file</code>() function for a file object is <code>0</code>, then ACLs define no discretionary access rights other than those already defined by the traditional file permission bits.</p>
<p>Access to the file object may be further restricted by other mechanisms, such as Mandatory Access Control schemes. The <a href="/docs/linux/man/2-access/">access</a>(2) system call can be used to check whether a given type of access to a file object would be granted.</p> <h3><code>acl_extended_file_at</code>()</h3>
<p>The <code>acl_extended_file_at</code>() function operates in exactly the same way as <code>acl_extended_file</code>(), except for the differences described here.</p>
<p>If the pathname given in <var>path_p</var> is relative, then it is interpreted relative to the directory referred to by the file descriptor <var>dirfd</var> (rather than relative to the current working directory of the calling process, as is done by <code>acl_extended_file</code>()).</p>
<p>If <var>path_p</var> is relative and <var>dirfd</var> is the special value <code>AT_FDCWD</code>, then <var>path_p</var> is interpreted relative to the current working directory of the calling process (like <code>acl_extended_file</code>()).</p>
<p>If <var>path_p</var> is absolute, then <var>dirfd</var> is ignored.</p>
<p>The <var>at_flags</var> argument can either be 0, or include one or more of the following flags ORed:</p>
<dl> 
<dt><code>AT_EMPTY_PATH</code></dt> 
<dd>If <var>path_p</var> is an empty string, operate on the file referred to by <var>dirfd</var> (which may have been obtained using the <a href="/docs/linux/man/2-open/">open</a>(2) <code>O_PATH</code> flag). In this case, <var>dirfd</var> can refer to any type of file, not just a directory.</dd> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path_p</var> refers to a symbolic link, do not dereference it: instead, fail the operation and set the global variable <var>errno</var> to <code>ENOTSUP</code>. This indicates that the symbolic link cannot have ACLs.</dd>
</dl> <h3><code>acl_extended_nofollow</code>()</h3>
<p>The <code>acl_extended_file_at</code>() function operates in exactly the same way as <code>acl_extended_file</code>() with a <var>dirfd</var> value of <code>AT_FDCWD</code> and an <var>at_flags</var> value of <code>AT_SYMLINK_NOFOLLOW</code>.</p> <h2>RETURN VALUE</h2>
<p>If successful, these functions return <code>1</code> if the file object referred to by <var>path_p</var> has an extended access ACL or a default ACL, and <code>0</code> if the file object referred to by <var>path_p</var> has neither an extended access ACL nor a default ACL. Otherwise, the value <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, these functions return <code>-1</code> and set <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>path_p</var> is relative but the argument <var>dirfd</var> is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid flag was specified in the <var>at_flags</var> argument.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The length of the argument <var>path_p</var> is too long.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named object does not exist or the argument <var>path_p</var> points to an empty string.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory. <p>The argument <var>path_p</var> is relative and the argument <var>dirfd</var> is a file descriptor referring to a file other than a directory.</p> </dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The argument <var>at_flags</var> includes the flag <code>AT_SYMLINK_NOFOLLOW</code> and <var>path_p</var> is a symbolic link. <p>The file system on which the file identified by <var>path_p</var> is located does not support ACLs, or ACLs are disabled.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-access/">access</a>(2), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
