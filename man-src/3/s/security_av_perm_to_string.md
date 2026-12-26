---
title: "security_av_perm_to_string(3)"
name: "security_av_perm_to_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-security_av_perm_to_string/"
description: "security_class_to_string, security_av_perm_to_string, string_to_security_class, string_to_av_perm, security_av_string, mode_to_security_class – convert between SELinux class and permission values and string names. print_access_vector – display an access vector in human-readable form."
---

<p>security_class_to_string, security_av_perm_to_string, string_to_security_class, string_to_av_perm, security_av_string, mode_to_security_class – convert between SELinux class and permission values and string names. print_access_vector - display an access vector in human-readable form.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
const char *security_class_to_string(security_class_t
    tclass);
const char *security_av_perm_to_string(security_class_t
    tclass, access_vector_t av);
int security_av_string(security_class_t tclass,
    access_vector_t av, char **result);
security_class_t string_to_security_class(const char
    *name);
security_class_t mode_to_security_class(mode_t
    mode);
access_vector_t string_to_av_perm(security_class_t
    tclass, const char *name);
void print_access_vector(security_class_t tclass,
    access_vector_t av);</code></pre><h2>DESCRIPTION</h2>
<p><b>security_class_to_string</b>() returns a string name for class <i>tclass</i>, or NULL if the class is invalid. The returned string must not be modified or freed.</p>
<p><b>security_av_perm_to_string</b>() returns a string name for the access vector bit <i>av</i> of class <i>tclass</i>, or NULL if either argument is invalid. The returned string must not be modified or freed.</p>
<p><b>security_av_string</b>() computes a full access vector string representation using <i>tclass</i> and <i>av</i>, which may have multiple bits set. The string is returned in the memory pointed to by <i>result</i>, and should be freed by the caller using <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p><b>string_to_security_class</b>() returns the class value corresponding to the string name <i>name</i>, or zero if no such class exists.</p>
<p><b>mode_to_security_class</b>() returns the class value corresponding to the specified <i>mode</i>, or zero if no such class exists.</p>
<p><b>string_to_av_perm</b>() returns the access vector bit corresponding to the string name <i>name</i> and security class <i>tclass</i>, or zero if no such value exists.</p>
<p><b>print_access_vector</b>() displays an access vector in human-readable form on the standard output stream.</p> <h2>RETURN VALUE</h2>
<p><b>security_av_string</b>() returns zero on success or -1 on error with <i>errno</i> set appropriately. <b>print_access_vector</b>() does not return a value. All other functions return zero or NULL on error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>A class or access vector argument is not recognized by the currently loaded policy.  </dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-getcon/">getcon</a></b>(3), <b><a href="/docs/linux/man/3-getfilecon/">getfilecon</a></b>(3) <b><a href="/docs/linux/man/3-stat/">stat</a></b>(3)</p>
