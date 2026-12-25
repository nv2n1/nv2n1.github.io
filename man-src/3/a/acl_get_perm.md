---

title: "acl_get_perm(3)"
name: "acl_get_perm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_perm/"
description: "acl_get_perm – test for a permission in an ACL permission set"
---

<p><code>acl_get_perm</code> – test for a permission in an ACL permission set</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_get_perm(acl_permset_t
    permset_d, acl_perm_t
    perm);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_perm</code>() function tests if the permission specified by the argument <var>perm</var> (one of ACL_READ, ACL_WRITE, ACL_EXECUTE) is contained in the ACL permission set pointed to by the argument <var>permset_d</var>.</p>
<p>Any existing descriptors that refer to <var>permset_d</var> continue to refer to that permission set.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <code>acl_get_perm</code>() function returns <code>1</code> if the permission specified by <var>perm</var> is contained in the ACL permission set <var>permset_d</var>, and <code>0</code> if the permission is not contained in the permission set. Otherwise, the value <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_perm</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>permset_d</var> is not a valid descriptor for a permission set within an ACL entry. <p>The argument <var>perm</var> is not a valid <var>acl_perm_t</var> value.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_add_perm/">acl_add_perm</a>(3), <a href="/docs/linux/man/3-acl_clear_perms/">acl_clear_perms</a>(3), <a href="/docs/linux/man/3-acl_delete_perm/">acl_delete_perm</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
