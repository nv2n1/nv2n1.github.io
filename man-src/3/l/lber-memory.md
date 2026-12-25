---

title: "lber-memory(3)"
name: "lber-memory"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lber-memory/"
description: "ber_memalloc, ber_memcalloc, ber_memrealloc, ber_memfree, ber_memvfree – OpenLDAP LBER memory allocators"
---

<p>ber_memalloc, ber_memcalloc, ber_memrealloc, ber_memfree, ber_memvfree – OpenLDAP LBER memory allocators</p> <h2>LIBRARY</h2>
<p>OpenLDAP LBER (liblber, -llber)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lber.h&gt;
void *ber_memalloc(ber_len_t bytes);
void *ber_memcalloc(ber_len_t nelems, ber_len_t
    bytes);
void *ber_memrealloc(void *ptr, ber_len_t
    bytes);
void ber_memfree(void *ptr);
void ber_memvfree(void **vec);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to allocate/deallocate memory used/returned by the Lightweight BER library as required by <b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3) and <b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3). <b>ber_memalloc</b>(), <b>ber_memcalloc</b>(), <b>ber_memrealloc</b>(), and <b>ber_memfree</b>() are used exactly like the standard <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), and <b><a href="/docs/linux/man/3-free/">free</a></b>(3) routines, respectively. The <b>ber_memvfree</b>() routine is used to free a dynamically allocated array of pointers to arbitrary dynamically allocated objects.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lber-decode/">lber-decode</a></b>(3), <b><a href="/docs/linux/man/3-lber-encode/">lber-encode</a></b>(3), <b><a href="/docs/linux/man/3-lber-types/">lber-types</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
