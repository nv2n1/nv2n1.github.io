---

title: "acl_get_qualifier(3)"
name: "acl_get_qualifier"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_qualifier/"
description: "acl_get_qualifier – retrieve the qualifier from an ACL entry"
---

<p><code>acl_get_qualifier</code> – retrieve the qualifier from an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
void *
  
  acl_get_qualifier(acl_entry_t
    entry_d);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_qualifier</code>() function retrieves the qualifier from the ACL entry indicated by the argument <var>entry_d</var> into working storage and returns a pointer to that storage.</p>
<p>If the value of the tag type in the ACL entry referred to by <var>entry_d</var> is ACL_USER, then the value returned by <code>acl_get_qualifier</code>() is a pointer to type <var>uid_t</var>. If the value of the tag type in the ACL entry referred to by <var>entry_d</var> is ACL_GROUP, then the value returned by <code>acl_get_qualifier</code>() is a pointer to type <var>gid_t</var>. If the tag type in the ACL entry referred to by <var>entry_d</var> is a tag type for which a qualifier is not supported, <code>acl_get_qualifier</code>() returns a value of <code>(void *)NULL</code> and the function fails. Subsequent operations using the returned pointer operate on an independent copy of the qualifier in working storage, and will not change the qualifier of the ACL entry.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new qualifier is no longer required, by calling <code>acl_free</code>() with the <var>void *</var> value returned by <code>acl_get_qualifier</code>() as an argument.</p>
<p>The argument <var>entry_d</var> and any other ACL entry descriptors that refer to entries within the ACL containing the entry referred to by <var>entry_d</var> continue to refer to those entries. The order of all existing entries in the ACL containing the entry referred to by <var>entry_d</var> remains unchanged.</p> <h2>RETURN VALUE</h2>
<p>On success, the function returns a pointer to the tag qualifier that was retrieved into ACL working storage. On error, a value of <code>(void *)NULL</code> is returned and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_qualifier</code>() function returns <code>(void *)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>entry_d</var> is not a valid descriptor for an ACL entry. <p>The value of the tag type in the ACL entry referenced by the argument <var>entry_d</var> is neither ACL_USER nor ACL_GROUP.</p> </dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The value to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_get_tag_type/">acl_get_tag_type</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/3-acl_set_qualifier/">acl_set_qualifier</a>(3), <a href="/docs/linux/man/3-acl_set_tag_type/">acl_set_tag_type</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
