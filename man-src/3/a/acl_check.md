---

title: "acl_check(3)"
name: "acl_check"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_check/"
description: "acl_check – check an ACL for validity"
---

<p><code>acl_check</code> – check an ACL for validity</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
int
  
  acl_check(acl_t
    acl, int
  *last);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_check</code>() function checks the ACL referred to by the argument <var>acl</var> for validity.</p>
<p>The three required entries ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER must exist exactly once in the ACL. If the ACL contains any ACL_USER or ACL_GROUP entries, then an ACL_MASK entry is also required. The ACL may contain at most one ACL_MASK entry.</p>
<p>The user identifiers must be unique among all entries of type ACL_USER. The group identifiers must be unique among all entries of type ACL_GROUP.</p>
<p>If the ACL referred to by <var>acl</var> is invalid, <code>acl_check</code>() returns a positive error code that indicates which type of error was detected. The following symbolic error codes are defined:</p>
<dl> 
<dt>ACL_MULTI_ERROR</dt> 
<dd>The ACL contains multiple entries that have a tag type that may occur at most once.</dd> 
<dt>ACL_DUPLICATE_ERROR</dt> 
<dd>The ACL contains multiple ACL_USER entries with the same user ID, or multiple ACL_GROUP entries with the same group ID.</dd> 
<dt>ACL_MISS_ERROR</dt> 
<dd>A required entry is missing.</dd> 
<dt>ACL_ENTRY_ERROR</dt> 
<dd>The ACL contains an invalid entry tag type.</dd>
</dl>
<p>The <code>acl_error</code>() function can be used to translate error codes to text messages.</p>
<p>In addition, if the pointer <var>last</var> is not <code>NULL</code>, <code>acl_check</code>() assigns the number of the ACL entry at which the error was detected to the value pointed to by <var>last</var>. Entries are numbered starting with zero, in the order in which they would be returned by the <code>acl_get_entry</code>() function.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <code>acl_check</code>() function returns <code>0</code> if the ACL referred to by <var>acl</var> is valid, and a positive error code if the ACL is invalid. Otherwise, a value of <code>-1</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_check</code>() function returns <code>-1</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
