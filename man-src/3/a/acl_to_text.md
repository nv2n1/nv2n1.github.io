---

title: "acl_to_text(3)"
name: "acl_to_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_to_text/"
description: "acl_to_text – convert an ACL to text"
---

<p><code>acl_to_text</code> – convert an ACL to text</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;sys/acl.h&gt;
char *
  
  acl_to_text(acl_t
    acl, ssize_t
    *len_p);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_to_text</code>() function translates the ACL pointed to by the argument <var>acl</var> into a <code>NULL</code> terminated character string. If the pointer <var>len_p</var> is not <code>NULL</code>, then the function returns the length of the string (not including the <code>NULL</code> terminator) in the location pointed to by <var>len_p</var>. The format of the text string returned by <code>acl_to_text</code>() is the long text form defined in <a href="/docs/linux/man/5-acl/">acl</a>(5). The ACL referred to by <var>acl</var> is not changed.</p>
<p>This function allocates any memory necessary to contain the string and returns a pointer to the string. The caller should free any releasable memory, when the new string is no longer required, by calling <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3) with the <var>(void*)char</var> returned by <code>acl_to_text</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a pointer to the long text form of the ACL. On error, a value of <code>(char *)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_to_text</code>() function returns a value of <code>(char *)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL. <p>The ACL referenced by <var>acl</var> contains one or more improperly formed ACL entries, or for some other reason cannot be translated into a text form of an ACL.</p> </dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The character string to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a>(3), <a href="/docs/linux/man/3-acl_to_any_text/">acl_to_any_text</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Derived from the FreeBSD manual pages written by Robert N M Watson ⟨rwatson@FreeBSD.org⟩, and adapted for Linux by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
