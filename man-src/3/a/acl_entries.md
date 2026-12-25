---

title: "acl_entries(3)"
name: "acl_entries"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_entries/"
description: "acl_entries – return the number of entries in an ACL"
---

<p><code>acl_entries</code> – return the number of entries in an ACL</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_entries(acl_t
    acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_entries</code>() function returns the number of ACL entries that are contained in the ACL referred to by the argument <var>acl</var>.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_entries</code>() function returns the number of entries in <var>acl</var> if successful; otherwise the value <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_entries</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
