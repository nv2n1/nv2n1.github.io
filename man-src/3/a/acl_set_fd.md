---

title: "acl_set_fd(3)"
name: "acl_set_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_set_fd/"
description: "acl_set_fd – set an ACL by file descriptor"
---

<p><code>acl_set_fd</code> – set an ACL by file descriptor</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_set_fd(int
    fd, acl_t acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_set_fd</code>() function associates an access ACL with the file referred to by <var>fd</var>.</p>
<p>The effective user ID of the process must match the owner of the file or the process must have the CAP_FOWNER capability for the request to succeed.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_set_fd</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_set_fd</code>() function returns the value <code>-1</code> and and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> does not point to a valid ACL. <p>The ACL has more entries than the file referred to by <var>fd</var> can obtain.</p> </dd> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>The directory or file system that would contain the new ACL cannot be extended or the file system is out of file allocation resources.</dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The file identified by <var>fd</var> cannot be associated with the ACL because the file system on which the file is located does not support this.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The process does not have appropriate privilege to perform the operation to set the ACL.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>This function requires modification of a file system which is currently read-only.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_delete_def_file/">acl_delete_def_file</a>(3), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a>(3), <a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
