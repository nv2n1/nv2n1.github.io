---

title: "acl_copy_int(3)"
name: "acl_copy_int"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_copy_int/"
description: "acl_copy_int – copy an ACL from external to internal representation"
---

<p><code>acl_copy_int</code> – copy an ACL from external to internal representation</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
acl_t
  
  acl_copy_int(const
    void *buf_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_copy_int</code>() function copies an exportable, contiguous, persistent form of an ACL, pointed to by <var>buf_p</var>, to the internal representation.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)acl_t</var> returned by <code>acl_copy_int</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>Upon success, the <code>acl_copy_int</code>() function returns a pointer that references the ACL in working storage. On error, a value of <code>(acl_t)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_copy_int</code>() function returns a value of <code>(acl_t)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The buffer pointed to by the argument <var>buf_p</var> does not contain a valid external form ACL.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The ACL working storage requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_copy_ext/">acl_copy_ext</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
