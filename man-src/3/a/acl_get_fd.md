---

title: "acl_get_fd(3)"
name: "acl_get_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_fd/"
description: "acl_get_fd – get an ACL by file descriptor"
---

<p><code>acl_get_fd</code> – get an ACL by file descriptor</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
acl_t
  
  acl_get_fd(int
    fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_fd</code>() function retrieves the access ACL associated with the file referred to by <var>fd</var>. The ACL is placed into working storage and <code>acl_get_fd</code>() returns a pointer to that storage.</p>
<p>In order to read an ACL from an object, a process must have read access to the object's attributes.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)acl_t</var> returned by <code>acl_get_fd</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>On success, this function shall return a pointer to the working storage. On error, a value of <code>(acl_t)NULL</code> shall be returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_fd</code>() function returns a value of <code>(acl_t)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid file descriptor.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The ACL working storage requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The file system on which the file identified by <var>fd</var> is located does not support ACLs, or ACLs are disabled.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_set_fd/">acl_set_fd</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
