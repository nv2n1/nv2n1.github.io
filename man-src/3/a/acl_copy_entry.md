---

title: "acl_copy_entry(3)"
name: "acl_copy_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_copy_entry/"
description: "acl_copy_entry – copy an ACL entry"
---

<p><code>acl_copy_entry</code> – copy an ACL entry</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_copy_entry(acl_entry_t
    dest_d, acl_entry_t
    src_d);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_copy_entry</code>() function copies the contents of the ACL entry indicated by the <var>src_d</var> descriptor to the existing ACL entry indicated by the <var>dest_d</var> descriptor. The <var>src_d</var> and <var>dest_d</var> descriptors may refer to entries in different ACLs.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_copy_entry</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_copy_entry</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>src_d</var> or <var>dest_d</var> is not a valid descriptor for an ACL entry. <p>The arguments <var>src_d</var> and <var>dest_d</var> reference the same ACL entry.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
