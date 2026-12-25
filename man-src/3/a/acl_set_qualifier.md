---

title: "acl_set_qualifier(3)"
name: "acl_set_qualifier"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_set_qualifier/"
description: "acl_set_qualifier – set the qualifier of an ACL entry"
---

<p><code>acl_set_qualifier</code> – set the qualifier of an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_set_qualifier(acl_entry_t
    entry_d, const void
    *qualifier_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_set_qualifier</code>() function sets the qualifier of the ACL entry indicated by the argument <var>entry_d</var> to the value referred to by the argument <var>qualifier_p</var>. If the value of the tag type in the ACL entry referred to by <var>entry_d</var> is ACL_USER, then the value referred to by <var>qualifier_p</var> shall be of type <var>uid_t</var>. If the value of the tag type in the ACL entry referred to by <var>entry_d</var> is ACL_GROUP, then the value referred to by <var>qualifier_p</var> shall be of type <var>gid_t</var>. If the value of the tag type in the ACL entry referred to by <var>entry_d</var> is a tag type for which a qualifier is not supported, <code>acl_set_qualifier</code>() returns an error.</p>
<p>Any ACL entry descriptors that refer to the entry referred to by <var>entry_d</var> continue to refer to that entry. This function may cause memory to be allocated. The caller should free any releasable memory, when the ACL is no longer required, by calling <code>acl_free</code>() with a pointer to the ACL as argument.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_set_qualifier</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_set_qualifier</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>entry_d</var> is not a valid descriptor for an ACL entry. <p>The value of the tag type in the ACL entry referenced by the argument <var>entry_d</var> is neither ACL_USER nor ACL_GROUP.</p> <p>The value pointed to by the argument <var>qualifier_p</var> is not valid.</p> </dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <code>acl_set_qualifier</code>() function is unable to allocate the memory required for the ACL qualifier.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_get_qualifier/">acl_get_qualifier</a>(3), <a href="/docs/linux/man/3-acl_get_tag_type/">acl_get_tag_type</a>(3), acl_set_entry(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/3-acl_set_tag_type/">acl_set_tag_type</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
