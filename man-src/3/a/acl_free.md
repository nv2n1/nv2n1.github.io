---

title: "acl_free(3)"
name: "acl_free"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_free/"
description: "acl_free – release memory allocated to an ACL data object"
---

<p><code>acl_free</code> – release memory allocated to an ACL data object</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_free(void
    *obj_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_free</code>() function frees any releasable memory currently allocated by to the ACL data object identified by <var>obj_p</var>. The argument <var>obj_p</var> may identify an ACL, an ACL entry qualifier, or a pointer to a string allocated by the <code>acl_to_text</code>() function.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_free</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_free</code>() function returns the value <code>-1</code> and and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the argument <var>obj_p</var> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_copy_int/">acl_copy_int</a>(3), <a href="/docs/linux/man/3-acl_create_entry/">acl_create_entry</a>(3), <a href="/docs/linux/man/3-acl_dup/">acl_dup</a>(3), <a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a>(3), acl_get_fd, <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/3-acl_init/">acl_init</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
