---

title: "acl_clear_perms(3)"
name: "acl_clear_perms"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_clear_perms/"
description: "acl_clear_perms – clear all permissions from an ACL permission set"
---

<p><code>acl_clear_perms</code> – clear all permissions from an ACL permission set</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_clear_perms(acl_permset_t
    permset_d);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_clear_perms</code>() function clears all permissions from the permission set referred to by the argument <var>permset_d</var>.</p>
<p>Any existing descriptors that refer to <var>permset_d</var> shall continue to refer to that permission set.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_clear_perms</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_clear_perms</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>permset_d</var> is not a valid descriptor for a permission set within an ACL entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_add_perm/">acl_add_perm</a>(3), <a href="/docs/linux/man/3-acl_delete_perm/">acl_delete_perm</a>(3), <a href="/docs/linux/man/3-acl_get_perm/">acl_get_perm</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
