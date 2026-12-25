---

title: "acl_to_any_text(3)"
name: "acl_to_any_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acl_to_any_text/"
description: "acl_to_any_text – convert an ACL to text"
---

<p><code>acl_to_any_text</code> – convert an ACL to text</p> <h2>LIBRARY</h2>
<p>Linux Access Control Lists library (libacl, -lacl).</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/types.h&gt;
  
  #include &lt;acl/libacl.h&gt;
char *
  
  acl_to_any_text(acl_t acl,
    const char *prefix, char
    separator, int options);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acl_to_any_text</code>() function translates the ACL pointed to by the argument <var>acl</var> into a <code>NULL</code> terminated character string. This character string is composed of the ACL entries contained in <var>acl</var>, in the entry text format described on <a href="/docs/linux/man/5-acl/">acl</a>(5). Entries are separated from each other by the <var>separator</var> character. If the argument <var>prefix</var> is not <code>(const char *)NULL</code>, each entry is prefixed by this character string.</p>
<p>If the argument <var>options</var> is <code>0</code>, ACL entries are converted using the entry tag type keywords <code>user</code>, <code>group</code>, <code>mask</code>, and <code>other</code>. User IDs and group IDs of ACL entries that contain such qualifiers are converted to their corresponding names; if an identifier has no corresponding name, a decimal number string is produced. The ACL text representation contains no additional comments. A bitwise combinations of the following <var>options</var> can be used to modify the result:</p>
<dl> 
<dt>TEXT_ABBREVIATE</dt> 
<dd>Instead of the full tag type keywords, single letter abbreviations are used. The abbreviation for <code>user</code> is <code>u</code>, the abbreviation for <code>group</code> is <code>g</code>, the abbreviation for <code>mask</code> is <code>m</code>, and the abbreviation for <code>other</code> is <code>o</code>.</dd> 
<dt>TEXT_NUMERIC_IDS</dt> 
<dd>User IDs and group IDs are included as decimal numbers instead of names.</dd> 
<dt>TEXT_SOME_EFFECTIVE</dt> 
<dd>A comment containing the effective permissions of the ACL entry is included after ACL entries that contain permissions which are ineffective because they are masked by an ACL_MASK entry. The ACL entry and the comment are separated by a tab character.</dd> 
<dt>TEXT_ALL_EFFECTIVE</dt> 
<dd>A comment containing the effective permissions of the ACL entry is included after all ACL entries that are affected by an ACL_MASK entry. The comment is included even if the permissions contained in the ACL entry equal the effective permissions. The ACL entry and the comment are separated by a tab character.</dd> 
<dt>TEXT_SMART_INDENT</dt> 
<dd>This option is used in combination with the TEXT_SOME_EFFECTIVE or TEXT_ALL_EFFECTIVE option. The number of tab characters inserted between the ACL entry and the comment is increased so that the comment is aligned to the fourth tab stop position. A tab width of 8 characters is assumed.</dd>
</dl>
<p>The ACL referred to by <var>acl</var> is not changed.</p>
<p>This function allocates any memory necessary to contain the string and returns a pointer to the string. The caller should free any releasable memory, when the new string is no longer required, by calling <code>acl_free</code>() with the <var>(void*)char</var> returned by <code>acl_to_any_text</code>() as an argument.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a pointer to the text representation of the ACL. On error, a value of <code>(char *)NULL</code> is returned, and <var>errno</var> is set appropriately.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>acl_to_any_text</code>() function returns a value of <code>(char *)NULL</code> and sets <var>errno</var> to the corresponding value:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The argument <var>acl</var> is not a valid pointer to an ACL. <p>The ACL referenced by <var>acl</var> contains one or more improperly formed ACL entries, or for some other reason cannot be translated into the text form of an ACL.</p> </dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The character string to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.</dd>
</dl> <h2>STANDARDS</h2>
<p>This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 (“POSIX.1e”, abandoned).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-acl_from_text/">acl_from_text</a>(3), <a href="/docs/linux/man/3-acl_to_text/">acl_to_text</a>(3), <a href="/docs/linux/man/3-acl_free/">acl_free</a>(3), <a href="/docs/linux/man/5-acl/">acl</a>(5)</p> <h2>AUTHOR</h2>
<p>Written by Andreas Gruenbacher ⟨andreas.gruenbacher@gmail.com⟩.</p>
