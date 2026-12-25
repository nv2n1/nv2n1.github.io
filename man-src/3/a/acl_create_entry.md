---

title: "acl_create_entry(3)"
name: "acl_create_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_create_entry/"
description: "acl_create_entry – create a new ACL entry"
---

<p><code>acl_create_entry</code> – create a new ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_create_entry(acl_t
    *acl_p, acl_entry_t
    *entry_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_create_entry</code>() function creates a new ACL entry in the ACL pointed to by the contents of the pointer argument <var>acl_p</var>. On success, the function returns a descriptor for the new ACL entry via <var>entry_p</var>.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with <var>(void*)*acl_p</var> as an argument. If the ACL working storage cannot be increased in the current location, then the working storage for the ACL pointed to by <var>acl_p</var> may be relocated and the previous working storage is released. A pointer to the new working storage is returned via <var>acl_p</var>.</p>
<p>The components of the new ACL entry are initialized in the following ways: the ACL tag type component contains ACL_UNDEFINED_TAG, the qualifier component contains ACL_UNDEFINED_ID, and the set of permissions has no permissions enabled. Any existing ACL entry descriptors that refer to entries in the ACL continue to refer to those entries.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_create_entry</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_create_entry</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl_p</var> is not a valid pointer to an ACL.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The ACL working storage requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_init/">acl_init</a>(3), <a href="/docs/linux/man/3-acl_delete_entry/">acl_delete_entry</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
