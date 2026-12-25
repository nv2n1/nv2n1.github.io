---

title: "acl_delete_perm(3)"
name: "acl_delete_perm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_delete_perm/"
description: "acl_delete_perm – delete a permission from an ACL permission set"
---

<p><code>acl_delete_perm</code> – delete a permission from an ACL permission set</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_delete_perm(acl_permset_t
    permset_d, acl_perm_t
    perm);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_delete_perm</code>() function deletes the permission contained in the argument <var>perm</var> (one of ACL_READ, ACL_WRITE, ACL_EXECUTE) from the permission set referred to by the argument <var>permset_d</var>. An attempt to delete a permission that is not contained in the permission set is not considered an error.</p>
<p>Any existing descriptors that refer to <var>permset_d</var> continue to refer to that permission set.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_delete_perm</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_delete_perm</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>permset_d</var> is not a valid descriptor for a permission set within an ACL entry. <p>The argument <var>perm</var> does not contain a valid <var>acl_perm_t</var> value.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p>
<p>In the Linux implementation, <var>perm</var> is a bitwise set of permissions that <code>acl_delete_perm</code>() will all remove at once. This use is not portable.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_add_perm/">acl_add_perm</a>(3), <a href="/docs/linux/man/3-acl_clear_perms/">acl_clear_perms</a>(3), <a href="/docs/linux/man/3-acl_get_perm/">acl_get_perm</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
