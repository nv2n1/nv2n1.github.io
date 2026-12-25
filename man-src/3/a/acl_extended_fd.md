---

title: "acl_extended_fd(3)"
name: "acl_extended_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_extended_fd/"
description: "acl_extended_fd – test for information in the ACL by file descriptor"
---

<p><code>acl_extended_fd</code> – test for information in the ACL by file descriptor</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_extended_fd(int
    fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_extended_fd</code>() function returns <code>1</code> if the file identified by the argument <var>fd</var> is associated with an extended access ACL. The function returns <code>0</code> if the file does not have an extended access ACL.</p>
<p>An extended ACL is an ACL that contains entries other than the three required entries of tag types ACL_USER_OBJ, ACL_GROUP_OBJ and ACL_OTHER. If the result of the <code>acl_extended_fd</code>() function for a file object is <code>0</code>, then the ACL defines no discretionary access rights other than those already defined by the traditional file permission bits.</p>
<p>Access to the file object may be further restricted by other mechanisms, such as Mandatory Access Control schemes. The <a href="/docs/linux/man/2-access/">access</a>(2) system call can be used to check whether a given type of access to a file object would be granted.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <code>acl_extended_fd</code>() function returns <code>1</code> if the file object identified by <var>fd</var> has an extended access ACL, and <code>0</code> if the file object identified by <var>fd</var> does not have an extended access ACL. Otherwise, the value <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_extended_fd</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor.</dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The file system on which the file identified by <var>fd</var> is located does not support ACLs, or ACLs are disabled.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-access/">access</a>(2), <a href="/docs/linux/man/3-acl_get_fd/">acl_get_fd</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
