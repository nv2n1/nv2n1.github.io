---

title: "crypt_gensalt_rn(3)"
name: "crypt_gensalt_rn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt_gensalt_rn/"
description: "crypt_gensalt, crypt_gensalt_rn, crypt_gensalt_ra – encode settings for passphrase hashing"
---

<p><code>crypt_gensalt</code>, <code>crypt_gensalt_rn</code>, <code>crypt_gensalt_ra</code> – encode settings for passphrase hashing</p> <h2>LIBRARY</h2>
<p>Crypt Library (libcrypt, -lcrypt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;crypt.h&gt;
char *
crypt_gensalt(const char *prefix, unsigned long count, const char *rbytes, int nrbytes);
char *
crypt_gensalt_rn(const char * prefix, unsigned long count, const char *rbytes, int nrbytes, char * output, int output_size);
char *
crypt_gensalt_ra(const char *prefix, unsigned long count, const char *rbytes, int nrbytes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>crypt_gensalt</code>, <code>crypt_gensalt_rn</code>, and <code>crypt_gensalt_ra</code> functions compile a string for use as the <var>setting</var> argument to <code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code>. <var>prefix</var> selects the hashing method to use. <var>count</var> controls the processing cost of the hash; the valid range and exact meaning of <var>count</var> depend on the hashing method, but larger numbers correspond to more costly hashes in terms of CPU time and possibly memory usage. <var>rbytes</var> should point to <var>nrbytes</var> cryptographically random bytes for use as “salt.”</p>
<p>If <var>prefix</var> is a null pointer, the best available hashing method will be selected. (<b>CAUTION</b>: if <var>prefix</var> is an empty string, the “traditional” DES-based hashing method will be selected; this method is unacceptably weak by modern standards.) If <var>count</var> is 0, a low default cost will be selected. If <var>rbytes</var> is a null pointer, an appropriate number of random bytes will be obtained from the operating system, and <var>nrbytes</var> is ignored.</p>
<p>See <a href="/docs/linux/man/5-crypt/">crypt</a>(5) for other strings that can be used as <var>prefix</var>, and valid values of <var>count</var> for each.</p> <h2>RETURN VALUES</h2>
<p><code>crypt_gensalt</code>, <code>crypt_gensalt_rn</code>, and <code>crypt_gensalt_ra</code> return a pointer to an encoded setting string. This string will be entirely printable ASCII, and will not contain whitespace or the characters ‘<code>:</code>’, ‘<code>;</code>’, ‘<code>*</code>’, ‘<code>!</code>’, or ‘<code>\</code>’. See <a href="/docs/linux/man/5-crypt/">crypt</a>(5) for more detail on the format of this string. Upon error, they return a null pointer and set <var>errno</var> to an appropriate error code. When the functions succeed, the value of <var>errno</var> is unspecified and must not be relied upon.</p>
<p><code>crypt_gensalt</code> places its result in a static storage area, which will be overwritten by subsequent calls to <code>crypt_gensalt</code>. It is not safe to call <code>crypt_gensalt</code> from multiple threads simultaneously. It's also not recommended to use the pointer returned as an argument for another call to <code>crypt_gensalt</code>, as some implementations, including earlier releases of libxcrypt, may overwrite the underlying static output buffer before computing the setting. However, it <i>is</i> safe to pass the string returned by <code>crypt_gensalt</code> directly to <code>crypt</code> without copying it; each function has its own static storage area.</p>
<p><code>crypt_gensalt_rn</code> places its result in the supplied <var>output</var> buffer, which has <var>output_size</var> bytes of storage available. <var>output_size</var> should be greater than or equal to <code>CRYPT_GENSALT_OUTPUT_SIZE</code>. It's also not recommended to use the pointer returned as an argument for another call to <code>crypt_gensalt_rn</code> using the same <var>output</var> buffer for subsequent calls, as some implementations, including earlier releases of libxcrypt, may overwrite the supplied buffer before computing the setting.</p>
<p><code>crypt_gensalt_ra</code> allocates memory for its result using <a href="/docs/linux/man/3-malloc/">malloc</a>(3). It should be freed with <a href="/docs/linux/man/3-free/">free</a>(3) after use.</p>
<p>Upon error, in addition to returning a null pointer, <code>crypt_gensalt</code> and <code>crypt_gensalt_rn</code> will write an invalid setting string to their output buffer, if there is enough space; this string will begin with a ‘<code>*</code>’ and will not be equal to <var>prefix</var>.</p> <h2>ERRORS</h2>
<dl> 
<dt><code>EINVAL</code></dt> 
<dd><var>prefix</var> is invalid or not supported by this implementation; <var>count</var> is invalid for the requested <var>prefix</var>; the input <var>nrbytes</var> is insufficient for the smallest valid salt with the requested <var>prefix</var>.</dd> 
<dt><code>ERANGE</code></dt> 
<dd><code>crypt_gensalt_rn</code> only: <var>output_size</var> is too small to hold the compiled <var>setting</var> string.</dd> 
<dt><code>ENOMEM</code></dt> 
<dd>Failed to allocate internal scratch memory. <br/> <code>crypt_gensalt_ra</code> only: failed to allocate memory for the compiled <var>setting</var> string.</dd> 
<dt><code>ENOSYS</code>, <code>EACCES</code>, <code>EIO</code>, etc.</dt> 
<dd>Obtaining random bytes from the operating system failed. This can only happen when <var>rbytes</var> is a null pointer.</dd>
</dl> <h2>FEATURE TEST MACROS</h2>
<p>The following macros are defined by <code>&lt;crypt.h&gt;</code>:</p>
<dl> 
<dt><code>CRYPT_GENSALT_IMPLEMENTS_DEFAULT_PREFIX</code></dt> 
<dd>A null pointer can be specified as the <var>prefix</var> argument.</dd> 
<dt><code>CRYPT_GENSALT_IMPLEMENTS_AUTO_ENTROPY</code></dt> 
<dd>A null pointer can be specified as the <var>rbytes</var> argument.</dd>
</dl> <h2>PORTABILITY NOTES</h2>
<p>The functions <code>crypt_gensalt</code>, <code>crypt_gensalt_rn</code>, and <code>crypt_gensalt_ra</code> are not part of any standard. They originate with the Openwall project. A function with the name <code>crypt_gensalt</code> also exists on Solaris 10 and newer, but its prototype and semantics differ.</p>
<p>The default prefix and auto entropy features are available since libxcrypt version 4.0.0. Portable software can use feature test macros to find out whether null pointers can be used for the <var>prefix</var> and <var>rbytes</var> arguments.</p>
<p>The set of supported hashing methods varies considerably from system to system.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <a href="/docs/linux/man/7-attributes/">attributes</a>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>crypt_gensalt</td> <td>Thread safety</td> <td>MT-Unsafe race:crypt_gensalt</td> </tr> <tr> <td>crypt_gensalt_rn , crypt_gensalt_ra</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), <a href="/docs/linux/man/3-getpass/">getpass</a>(3), <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3), <a href="/docs/linux/man/3-shadow/">shadow</a>(3), <a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/1-passwd/">passwd</a>(1), <a href="/docs/linux/man/5-crypt/">crypt</a>(5), <a href="/docs/linux/man/5-passwd/">passwd</a>(5), <a href="/docs/linux/man/5-shadow/">shadow</a>(5), <a href="/docs/linux/man/8-pam/">pam</a>(8)</p>
