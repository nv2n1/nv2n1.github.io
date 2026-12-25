---

title: "acl_get_entry(3)"
name: "acl_get_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_get_entry/"
description: "acl_get_entry – get an ACL entry"
---

<p><code>acl_get_entry</code> – get an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_get_entry(acl_t
    acl, int entry_id,
    acl_entry_t
  *entry_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_get_entry</code>() function obtains a descriptor for an ACL entry as specified by <var>entry_id</var> within the ACL indicated by the argument <var>acl</var>. If the value of <var>entry_id</var> is ACL_FIRST_ENTRY, then the function returns in <var>entry_p</var> a descriptor for the first ACL entry within <var>acl</var>. If the value of <var>entry_id</var> is ACL_NEXT_ENTRY, then the function returns in <var>entry_p</var> a descriptor for the next ACL entry within <var>acl</var>.</p>
<p>If a call is made to <code>acl_get_entry</code>() with <var>entry_id</var> set to ACL_NEXT_ENTRY when there has not been either an initial successful call to <code>acl_get_entry</code>(), or a previous successful call to <code>acl_get_entry</code>() following a call to <code>acl_calc_mask</code>(), <code>acl_copy_int</code>(), <code>acl_create_entry</code>(), <code>acl_delete_entry</code>(), <code>acl_dup</code>(), <code>acl_from_text</code>(), <code>acl_get_fd</code>(), <code>acl_get_file</code>(), <code>acl_set_fd</code>(), <code>acl_set_file</code>(), or <code>acl_valid</code>(), then the effect is unspecified.</p>
<p>Calls to <code>acl_get_entry</code>() do not modify any ACL entries. Subsequent operations using the returned ACL entry descriptor operate on the ACL entry within the ACL in working storage. The order of all existing entries in the ACL remains unchanged. Any existing ACL entry descriptors that refer to entries within the ACL continue to refer to those entries. Any existing ACL pointers that refer to the ACL referred to by <var>acl</var> continue to refer to the ACL.</p> <h2>RETURN VALUE</h2>
<p>If the function successfully obtains an ACL entry, the function returns a value of <code>1</code>. If the ACL has no ACL entries, the function returns the value <code>0</code>. If the value of <var>entry_id</var> is ACL_NEXT_ENTRY and the last ACL entry in the ACL has already been returned by a previous call to <code>acl_get_entry</code>(), the function returns the value <code>0</code> until a successful call with an <var>entry_id</var> of ACL_FIRST_ENTRY is made. Otherwise, the value <code>-1</code> is returned and <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_get_entry</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl_p</var> is not a valid pointer to an ACL. <p>The argument <var>entry_id</var> is neither ACL_NEXT_ENTRY nor ACL_FIRST_ENTRY.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_calc_mask/">acl_calc_mask</a>(3), <a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_copy_entry/">acl_copy_entry</a>(3), <a href="/docs/linux/man/3-acl_delete_entry/">acl_delete_entry</a>(3), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
