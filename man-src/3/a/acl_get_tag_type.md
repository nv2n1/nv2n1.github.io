---

title: "acl_get_tag_type(3)"
name: "acl_get_tag_type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_tag_type/"
description: "acl_get_tag_type – get the tag type of an ACL entry"
---

<p><code>acl_get_tag_type</code> – get the tag type of an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_get_tag_type(acl_entry_t
    entry_d, acl_tag_t
    *tag_type_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_tag_type</code>() function assigns to the value pointed to by <var>tag_type_p</var> the tag type for the ACL entry indicated by the argument <var>entry_d</var>.</p>
<p>The argument <var>entry_d</var> and any other ACL entry descriptors that refer to entries in the same ACL continue to refer to those entries. The order of all existing entries in the ACL remain unchanged.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_get_tag_type</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_tag_type</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>entry_d</var> is not a valid descriptor for an ACL entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_get_permset/">acl_get_permset</a>(3), <a href="/docs/linux/man/3-acl_get_qualifier/">acl_get_qualifier</a>(3), <a href="/docs/linux/man/3-acl_set_permset/">acl_set_permset</a>(3), <a href="/docs/linux/man/3-acl_set_qualifier/">acl_set_qualifier</a>(3), <a href="/docs/linux/man/3-acl_set_tag_type/">acl_set_tag_type</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
