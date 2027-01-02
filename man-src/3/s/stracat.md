---
title: "stracat(3)"
name: "stracat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stracat/"
description: "stracat – concatenate many strings into an allocated memory block"
---

<p>stracat – concatenate many strings into an allocated memory block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *stracat(const char *s, ...);</code></pre><h2>DESCRIPTION</h2>
<p><i>stracat</i> will allocate a block of memory with malloc and concatenate all arguments strings into this block. The user is supposed to free the returned block. The end of the argument list is signalled by a null pointer.</p> <h2>RETURN VALUE</h2>
<p><i>stracat</i> returns a pointer to the allocated block, or NULL if it could not be allocated.</p> <h2>EXAMPLE</h2>
<p>To concatenate &quot;hello, &quot; and &quot;world&quot;, one might say the following.</p>

<pre>p = stracat(&quot;hello, &quot;, &quot;world&quot;, (char *)NULL);
if (p != NULL)
	puts(p);

Please note that it is necessary to case NULL as in the example above,
since there is no information about the type of the argument available
in the prototype, and since an unadorned NULL might not be of the 
correct type.  (See any good C reference book or the comp.lang.c FAQ for
more information.)</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strcat/">strcat</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
