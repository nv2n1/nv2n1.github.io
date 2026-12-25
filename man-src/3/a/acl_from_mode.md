---

title: "acl_from_mode(3)"
name: "acl_from_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_from_mode/"
description: "acl_from_mode – create an ACL from file permission bits"
---

<p><code>acl_from_mode</code> – create an ACL from file permission bits</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
acl_t
  
  acl_from_mode(mode_t
    mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_from_mode</code>() function creates a minimal ACL that contains the three entries with tag types ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER, with permissions corresponding to the owner, group, and other permission bits of its argument <var>mode</var>.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a pointer to the working storage. On error, a value of <code>(acl_t)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_from_mode</code>() function returns a value of <code>(acl_t)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The ACL working storage requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_equiv_mode/">acl_equiv_mode</a>(3), <a href="/docs/linux/man/3-acl_get_file/">acl_get_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
