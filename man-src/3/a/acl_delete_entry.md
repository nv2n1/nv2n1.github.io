---

title: "acl_delete_entry(3)"
name: "acl_delete_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_delete_entry/"
description: "acl_delete_entry – delete an ACL entry"
---

<p><code>acl_delete_entry</code> – delete an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_delete_entry(acl_t
    acl, acl_entry_t
    entry_d);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_delete_entry</code>() function removes the ACL entry indicated by the <var>entry_d</var> descriptor from the ACL pointed to by <var>acl</var>. Any existing ACL entry descriptors that refer to entries in <var>acl</var> other than that referred to by <var>entry_d</var> continue to refer to the same entries. The argument <var>entry_d</var> and any other ACL entry descriptors that refer to the same ACL entry are undefined after this function completes. Any existing ACL pointers that refer to the ACL referred to by <var>acl</var> continue to refer to the ACL.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_delete_entry</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_delete_entry</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl_p</var> is not a valid pointer to an ACL. <p>The argument <var>entry_d</var> is not a valid pointer to an ACL entry.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_copy_entry/">acl_copy_entry</a>(3), <a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
