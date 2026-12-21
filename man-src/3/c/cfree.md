---

title: "cfree(3)"
name: "cfree"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfree/"
description: "cfree – free allocated memory"
---

<p>cfree – free allocated memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
/* In SunOS 4 */
int cfree(void *ptr);
/* In glibc or FreeBSD libcompat */
void cfree(void *ptr);
/* In SCO OpenServer */
void cfree(unsigned int n, unsigned int size;
           char ptr[size * n], unsigned int n, unsigned int size);
/* In Solaris watchmalloc.so.1 */
void cfree(size_t n, size_t size;
           void ptr[size * n], size_t n, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>cfree():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function should never be used. Use <b><a href="/docs/linux/man/3-free/">free</a></b>(3) instead. Starting with glibc 2.26, it has been removed from glibc.</p> <h3>1-arg cfree</h3>
<p>In glibc, the function <b>cfree</b>() is a synonym for <b><a href="/docs/linux/man/3-free/">free</a></b>(3), &quot;added for compatibility with SunOS&quot;.</p>
<p>Other systems have other functions with this name. The declaration is sometimes in <i>&lt;stdlib.h&gt;</i> and sometimes in <i>&lt;malloc.h&gt;</i>.</p> <h3>3-arg cfree</h3>
<p>Some SCO and Solaris versions have malloc libraries with a 3-argument <b>cfree</b>(), apparently as an analog to <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3).</p>
<p>If you need it while porting something, add</p>

<pre>#define cfree(p, n, s) free((p))
</pre><p>to your file.</p>
<p>A frequently asked question is &quot;Can I use <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to free memory allocated with <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), or do I need <b>cfree</b>()?&quot;. Answer: use <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p>An SCO manual writes: &quot;The cfree routine is provided for compliance to the iBCSe2 standard and simply calls free. The n and size arguments to cfree are not used.&quot;</p> <h2>RETURN VALUE</h2>
<p>The SunOS version of <b>cfree</b>() (which is a synonym for <b><a href="/docs/linux/man/3-free/">free</a></b>(3)) returns 1 on success and 0 on failure. In case of error, <i>errno</i> is set to <b>EINVAL</b>: the value of <i>ptr</i> was not a pointer to a block previously allocated by one of the routines in the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) family.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cfree ()</td> <td>Thread safety</td> <td>MT-Safe /* In glibc */</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The 3-argument version of <b>cfree</b>() as used by SCO conforms to the iBCSe2 standard: Intel386 Binary Compatibility Specification, Edition 2.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Removed in glibc 2.26.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
