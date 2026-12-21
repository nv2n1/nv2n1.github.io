---

title: "iconv_open(3)"
name: "iconv_open"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iconv_open/"
description: "iconv_open – allocate descriptor for character set conversion"
---

<p>iconv_open – allocate descriptor for character set conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iconv.h&gt;
iconv_t iconv_open(const char *tocode, const char *fromcode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iconv_open</b>() function allocates a conversion descriptor suitable for converting byte sequences from character encoding <i>fromcode</i> to character encoding <i>tocode</i>.</p>
<p>The values permitted for <i>fromcode</i> and <i>tocode</i> and the supported combinations are system-dependent. For the GNU C library, the permitted values are listed by the <i>iconv --list</i> command, and all combinations of the listed values are supported. Furthermore the GNU C library and the GNU libiconv library support the following two suffixes:</p>
<dl> 
<dt>//TRANSLIT</dt> 
<dd>When the string &quot;//TRANSLIT&quot; is appended to <i>tocode</i>, transliteration is activated. This means that when a character cannot be represented in the target character set, it can be approximated through one or several similarly looking characters.</dd> 
<dt>//IGNORE</dt> 
<dd>When the string &quot;//IGNORE&quot; is appended to <i>tocode</i>, characters that cannot be represented in the target character set will be silently discarded.</dd>
</dl>
<p>The resulting conversion descriptor can be used with <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) any number of times. It remains valid until deallocated using <b><a href="/docs/linux/man/3-iconv_close/">iconv_close</a></b>(3).</p>
<p>A conversion descriptor contains a conversion state. After creation using <b>iconv_open</b>(), the state is in the initial state. Using <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) modifies the descriptor's conversion state. To bring the state back to the initial state, use <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) with NULL as <i>inbuf</i> argument.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>iconv_open</b>() returns a freshly allocated conversion descriptor. On failure, it returns <i>(iconv_t) -1</i> and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The following error can occur, among others:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The conversion from <i>fromcode</i> to <i>tocode</i> is not supported by the implementation.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iconv_open ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001, SUSv2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-iconv_close/">iconv_close</a></b>(3)</p>
