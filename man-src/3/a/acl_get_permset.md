---

title: "acl_get_permset(3)"
name: "acl_get_permset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_permset/"
description: "acl_get_permset – retrieve the permission set from an ACL entry"
---

<p><code>acl_get_permset</code> – retrieve the permission set from an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_get_permset(acl_entry_t
    entry_d, acl_permset_t
    *permset_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_permset</code>() function returns in <var>permset_p</var> a descriptor to the permission set in the ACL entry indicated by <var>entry_d</var>. Subsequent operations using the returned permission set descriptor operate on the permission set within the ACL entry.</p>
<p>Any ACL entry descriptors that refer to the entry referred to by <var>entry_d</var> shall continue to refer to those entries.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_get_permset</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_permset</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>entry_d</var> is not a valid descriptor for an ACL entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_add_perm/">acl_add_perm</a>(3), <a href="/docs/linux/man/3-acl_clear_perms/">acl_clear_perms</a>(3), <a href="/docs/linux/man/3-acl_delete_perm/">acl_delete_perm</a>(3), <a href="/docs/linux/man/3-acl_get_perm/">acl_get_perm</a>(3), <a href="/docs/linux/man/3-acl_get_qualifier/">acl_get_qualifier</a>(3), <a href="/docs/linux/man/3-acl_get_tag_type/">acl_get_tag_type</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/3-acl_set_qualifier/">acl_set_qualifier</a>(3), <a href="/docs/linux/man/3-acl_set_tag_type/">acl_set_tag_type</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
