---

title: "acl_from_text(3)"
name: "acl_from_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_from_text/"
description: "acl_from_text – create an ACL from text"
---

<p><code>acl_from_text</code> – create an ACL from text</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
acl_t
  
  acl_from_text(const
    char *buf_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_from_text</code>() function converts the text form of the ACL referred to by <var>buf_p</var> into the internal form of an ACL and returns a pointer to the working storage that contains the ACL. The <code>acl_from_text</code>() function accepts as input the long text form and short text form of an ACL as described in <a href="/docs/linux/man/5-acl/">acl</a>(5).</p>
<p>This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)acl_t</var> returned by <code>acl_from_text</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a pointer to the working storage. On error, a value of <code>(acl_t)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_from_text</code>() function returns a value of <code>(acl_t)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>buf_p</var> cannot be translated into an ACL.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <var>acl_t</var> to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_get_entry/">acl_get_entry</a>(3), <a href="/docs/linux/man/3-acl_to_text/">acl_to_text</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
