---

title: "ldap_memrealloc(3)"
name: "ldap_memrealloc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_memrealloc/"
description: "ldap_memfree, ldap_memvfree, ldap_memalloc, ldap_memcalloc, ldap_memrealloc, ldap_strdup – LDAP memory allocation routines"
---

<p>ldap_memfree, ldap_memvfree, ldap_memalloc, ldap_memcalloc, ldap_memrealloc, ldap_strdup – LDAP memory allocation routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
void ldap_memfree(void *p);
void ldap_memvfree(void **v);
void *ldap_memalloc(ber_len_t s);
void *ldap_memcalloc(ber_len_t n, ber_len_t
    s);
void *ldap_memrealloc(void *p, ber_len_t
    s);
char *ldap_strdup(LDAP_CONST char *p);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to allocate/deallocate memory used/returned by the LDAP library. <b>ldap_memalloc</b>(), <b>ldap_memcalloc</b>(), <b>ldap_memrealloc</b>(), and <b>ldap_memfree</b>() are used exactly like the standard <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), and <b><a href="/docs/linux/man/3-free/">free</a></b>(3) routines, respectively. The <b>ldap_memvfree</b>() routine is used to free a dynamically allocated array of pointers to arbitrary dynamically allocated objects. The <b>ldap_strdup</b>() routine is used exactly like the standard <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3) routine.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
