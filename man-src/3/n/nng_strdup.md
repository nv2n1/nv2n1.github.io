---
title: "nng_strdup(3)"
name: "nng_strdup"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_strdup/"
description: "nng_strdup – duplicate string"
---

<p>nng_strdup – duplicate string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
char *nng_strdup(const char *src);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_strdup() duplicates the string <i>src</i> and returns it.</p>
<p>This is logically equivalent to using nng_alloc() to allocate a region of memory of strlen(s) + 1 bytes, and then using strcpy() to copy the string into the destination before returning it.</p>
<p>The returned string should be deallocated with nng_strfree(), or may be deallocated using the nng_free() using the length of the returned string plus one (for the NUL terminating byte).</p>

<p><br/>
<b>Important</b></p><p>Do not use the system free() or similar functions to deallocate <br/> the string, since those may use a different memory arena!</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the new string on success, and NULL on failure.</p> <h2>ERRORS</h2>
<p>No errors are returned, but a NULL return value should be treated the same as NNG_ENOMEM.</p> <h2>SEE ALSO</h2>
<p>nng_alloc(3), nng_free(3), nng(7)</p>
