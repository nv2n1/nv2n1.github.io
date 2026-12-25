---

title: "acl_size(3)"
name: "acl_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_size/"
description: "acl_size – get the size of the external representation of an ACL"
---

<p><code>acl_size</code> – get the size of the external representation of an ACL</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
ssize_t
  
  acl_size(acl_t
    acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_size</code>() function return the size, in bytes, of the buffer required to hold the exportable, contiguous, persistent form of the ACL pointed to by the argument <var>acl</var>, when converted by <code>acl_copy_ext</code>().</p>
<p>Any existing ACL entry descriptors that refer to entries in <var>acl</var> continue to refer to the same entries. Any existing ACL pointers that refer to the ACL referred to by <var>acl</var> continue to refer to the ACL. The order of ACL entries within <var>acl</var> remains unchanged.</p> <h2>RETURN VALUE</h2>
<p>On success, the <code>acl_size</code>() function returns the size in bytes of the contiguous, persistent form of the ACL. On error, a value of <code>(ssize_t)-1</code> is returned and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_size</code>() function returns a value of <code>(ssize_t)-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_copy_ext/">acl_copy_ext</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
