---

title: "dlerror(3)"
name: "dlerror"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dlerror/"
description: "dlerror – obtain error diagnostic for functions in the dlopen API"
---

<p>dlerror – obtain error diagnostic for functions in the dlopen API</p> <h2>LIBRARY</h2>
<p>Dynamic linking library (<i>libdl</i>, <i>-ldl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dlfcn.h&gt;
char *dlerror(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dlerror</b>() function returns a human-readable, null-terminated string describing the most recent error that occurred from a call to one of the functions in the dlopen API since the last call to <b>dlerror</b>(). The returned string does <i>not</i> include a trailing newline.</p>
<p><b>dlerror</b>() returns NULL if no errors have occurred since initialization or since it was last called.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dlerror ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0. POSIX.1-2001.</p>
<p>SunOS.</p> <h2>NOTES</h2>
<p>The message returned by <b>dlerror</b>() may reside in a statically allocated buffer that is overwritten by subsequent <b>dlerror</b>() calls.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dladdr/">dladdr</a></b>(3), <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3)</p>
