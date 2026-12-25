---

title: "acl_init(3)"
name: "acl_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_init/"
description: "acl_init – initialize ACL working storage"
---

<p><code>acl_init</code> – initialize ACL working storage</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
acl_t
  
  acl_init(int
    count);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_init</code>() function allocates and initializes the working storage for an ACL of at least <var>count</var> ACL entries. The ACL created initially contains no ACL entries. A pointer to the working storage is returned.</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)acl_t</var> returned by <code>acl_init</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a pointer to the working storage. On error, a value of <code>(acl_t)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_init</code>() function returns a value of <code>(acl_t)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of count is less than zero.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <var>acl_t</var> to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
