---

title: "acl_equiv_mode(3)"
name: "acl_equiv_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_equiv_mode/"
description: "acl_equiv_mode – check for an equivalent ACL"
---

<p><code>acl_equiv_mode</code> – check for an equivalent ACL</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_equiv_mode(acl_t
    acl, mode_t
    *mode_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_equiv_mode</code>() function checks if the ACL pointed to by the argument <var>acl</var> contains only the required ACL entries of tag types ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER, and contains no permissions other that ACL_READ, ACL_WRITE or ACL_EXECUTE. If the ACL has this form, it can can be fully represented with the traditional file permission bits, and is considered equivalent with the traditional file permission bits.</p>
<p>If <var>acl</var> is an equivalent ACL and the pointer <var>mode_p</var> is not <code>NULL</code>, the value pointed to by <var>mode_p</var> is set to the value that defines the same owner, group and other permissions as contained in the ACL.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns the value <code>0</code> if <var>acl</var> is an equivalent ACL, and the value <code>1</code> if <var>acl</var> is not an equivalent ACL. On error, the value <code>-1</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_equiv_mode</code>() function returns the value <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_from_mode/">acl_from_mode</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
