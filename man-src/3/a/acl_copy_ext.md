---

title: "acl_copy_ext(3)"
name: "acl_copy_ext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_copy_ext/"
description: "acl_copy_ext – copy an ACL from internal to external representation"
---

<p><code>acl_copy_ext</code> – copy an ACL from internal to external representation</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
ssize_t
  
  acl_copy_ext(void
    *buf_p, acl_t acl,
    ssize_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_copy_ext</code>() function copies the ACL pointed to by <var>acl</var> from system-managed space to the user managed space pointed to by <var>buf_p</var>. The <var>size</var> parameter represents the size in bytes of the buffer pointed to by <var>buf_p</var>. The format of the ACL placed in the buffer pointed to by <var>buf_p</var> is a contiguous, persistent data item, the format of which is unspecified. It is the responsibility of the invoker to allocate an area large enough to hold the copied ACL. The size of the exportable, contiguous, persistent form of the ACL may be obtained by invoking the <code>acl_size</code>() function.</p>
<p>Any ACL entry descriptors that refer to an entry in the ACL referenced by <var>acl</var> continue to refer to those entries. Any existing ACL pointers that refer to the ACL referenced by <var>acl</var> continue to refer to the ACL.</p> <h2>RETURN VALUE</h2>
<p>Upon success, this function returns the number of bytes placed in the buffer pointed to by <var>buf_p</var>. On error, a value of <code>(ssize_t)-1</code> is returned and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_copy_ext</code>() function returns a value of <code>(ssize_t)-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>size</var> parameter is zero or negative. <p>The argument <var>acl</var> is not a valid pointer to an ACL.</p> <p>The ACL referenced by <var>acl</var> contains one or more improperly formed ACL entries, or for some other reason cannot be translated into the external form of an ACL.</p> </dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The <var>size</var> parameter is greater than zero but smaller than the length of the contiguous, persistent form of the ACL.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_copy_int/">acl_copy_int</a>(3), <a href="/docs/linux/man/3-acl_size/">acl_size</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
