---

title: "acl_cmp(3)"
name: "acl_cmp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_cmp/"
description: "acl_cmp – compare two ACLs"
---

<p><code>acl_cmp</code> – compare two ACLs</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_cmp(acl_t
    acl1, acl_t
  acl2);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_cmp</code>() function compares the ACLs pointed to by the arguments <var>acl1</var> and <var>acl2</var> for equality. The two ACLs are considered equal if for each entry in <var>acl1</var> there is an entry in <var>acl2</var> with matching tag type, qualifier, and permissions, and vice versa.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <code>acl_cmp</code>() function returns <code>0</code> if the two ACLs <var>acl1</var> and <var>acl2</var> are equal, and <code>1</code> if they differ. Otherwise, the value <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_cmp</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl1</var> is not a valid pointer to an ACL. <p>The argument <var>acl2</var> is not a valid pointer to an ACL.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
