---
title: "nng_strfree(3)"
name: "nng_strfree"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_strfree/"
description: "nng_strfree – free memory"
---

<p>nng_strfree – free memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_strfree(char *str);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_strfree() function deallocates the string <i>str</i>. This is equivalent to using nng_free() with the length of <i>str</i> plus one (for the NUL terminating byte) as the size.</p>

<p><br/>
<b>Important</b></p><p>This should only be used with strings that were allocated <br/> by nng_strdup() or nng_alloc(). In all cases, the allocation size of the string must be the same as strlen(<i>str</i>) + 1<i>.</i></p>
 
<p><br/>
<b>Important</b></p><p>Consequently, if the a string created with <br/> nng_strdup() is modified to be shorter, then it is incorrect to call this function. (The nng_free() function can be used instead in that case, using the length of the original string plus one for the size.)</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_alloc(3), nng_free(3), nng_strdup(3), nng(7)</p>
