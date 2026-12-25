---

title: "acl_error(3)"
name: "acl_error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_error/"
description: "acl_error – convert an ACL error code to a text message"
---

<p><code>acl_error</code> – convert an ACL error code to a text message</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
const char *
  
  acl_error(int
    code);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_error</code>() function converts an ACL error code such as returned by the <code>acl_check</code>() function to a text message describing the error condition. In the “POSIX” locale, <code>acl_check</code>() returns the following descriptions for the error codes.</p>
<dl> 
<dt>ACL_MULTI_ERROR</dt> 
<dd>“Multiple entries”</dd> 
<dt>ACL_DUPLICATE_ERROR</dt> 
<dd>“Duplicate entries”</dd> 
<dt>ACL_MISS_ERROR</dt> 
<dd>“Missing or wrong entry”</dd> 
<dt>ACL_ENTRY_ERROR</dt> 
<dd>“Invalid entry type”</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <code>acl_error</code>() function returns a text message if the error code is recognized, and a value of <code>(const char *)NULL</code> otherwise.</p> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_check/">acl_check</a>(3), <a href="/docs/linux/man/3-acl_valid/">acl_valid</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
