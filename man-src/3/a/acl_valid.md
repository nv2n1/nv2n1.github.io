---

title: "acl_valid(3)"
name: "acl_valid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_valid/"
description: "acl_valid – validate an ACL"
---

<p><code>acl_valid</code> – validate an ACL</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
int
  
  acl_valid(acl_t
    acl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_valid</code>() function checks the ACL referred to by the argument <var>acl</var> for validity.</p>
<p>The three required entries ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER must exist exactly once in the ACL. If the ACL contains any ACL_USER or ACL_GROUP entries, then an ACL_MASK entry is also required. The ACL may contain at most one ACL_MASK entry.</p>
<p>The user identifiers must be unique among all entries of type ACL_USER. The group identifiers must be unique among all entries of type ACL_GROUP.</p> <h2>RETURN VALUE</h2>
<p>The <code>acl_valid</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_valid</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL. <p>The argument <var>acl</var> does not point to a valid ACL.</p> <p>One or more of the required ACL entries is not present in <var>acl</var>.</p> <p>The ACL contains entries that are not unique.</p> </dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_check/">acl_check</a>(3), <a href="/docs/linux/man/3-acl_set_file/">acl_set_file</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
