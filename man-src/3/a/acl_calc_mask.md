---

title: "acl_calc_mask(3)"
name: "acl_calc_mask"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_calc_mask/"
description: "acl_calc_mask – calculate the file group class mask"
---

<p><code>acl_calc_mask</code> – calculate the file group class mask</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_calc_mask(acl_t
    *acl_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_calc_mask</code>() function calculates and sets the permissions associated with the ACL_MASK ACL entry of the ACL referred to by <var>acl_p</var>. The value of the new permissions is the union of the permissions granted by all entries of tag type ACL_GROUP, ACL_GROUP_OBJ, or ACL_USER. If the ACL referred to by <var>acl_p</var> already contains an ACL_MASK entry, its permissions are overwritten; if it does not contain an ACL_MASK entry, one is added.</p>
<p>If the ACL referred to by <var>acl_p</var> does not contain enough space for the new ACL entry, then additional working storage may be allocated. If the working storage cannot be increased in the current location, then it may be relocated and the previous working storage is released and a pointer to the new working storage is returned via <var>acl_p</var>.</p>
<p>The order of existing entries in the ACL is undefined after this function.</p>
<p>Any existing ACL entry descriptors that refer to entries in the ACL continue to refer to those entries. Any existing ACL pointers that refer to the ACL referred to by <var>acl_p</var> continue to refer to the ACL.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_calc_mask</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_calc_mask</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <code>acl_calc_mask</code>() function is unable to allocate the memory required for an ACL_MASK ACL entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_check/">acl_check</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
