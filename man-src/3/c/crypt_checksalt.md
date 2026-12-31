---

title: "crypt_checksalt(3)"
name: "crypt_checksalt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt_checksalt/"
description: "crypt_checksalt – validate a crypt setting string"
---

<p><code>crypt_checksalt</code> – validate a crypt setting string</p> <h2>LIBRARY</h2>
<p>Crypt Library (libcrypt, -lcrypt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;crypt.h&gt;
int
crypt_checksalt(const char *setting);</code></pre><h2>DESCRIPTION</h2>
<p><code>crypt_checksalt</code> checks the <var>setting</var> string against the system configuration and reports whether the hashing method and parameters it specifies are acceptable. It is intended to be used by programs such as <a href="/docs/linux/man/1-login/">login</a>(1) to determine whether the user's passphrase should be re-hashed using the currently preferred hashing method.</p> <h2>RETURN VALUES</h2>
<p>The return value is 0 if there is nothing wrong with this setting. Otherwise, it is one of the following constants:</p>
<dl> 
<dt><code>CRYPT_SALT_OK</code></dt> 
<dd><var>setting</var> is a fully correct setting string. This constant is guaranteed to equal 0.</dd> 
<dt><code>CRYPT_SALT_INVALID</code></dt> 
<dd><var>setting</var> is not a valid setting string; either it specifies a hashing method that is not known to this version of libxcrypt, or it specifies invalid parameters for the method.</dd> 
<dt><code>CRYPT_SALT_METHOD_DISABLED (Not implemented, yet)</code></dt> 
<dd><var>setting</var> specifies a hashing method that is no longer allowed to be used at all; <code>crypt</code> will fail if passed this <var>setting</var>. Manual intervention will be required to reactivate the user's account.</dd> 
<dt><code>CRYPT_SALT_METHOD_LEGACY</code></dt> 
<dd><var>setting</var> specifies a hashing method that is no longer considered strong enough for use with new passphrases. <code>crypt</code> will still authenticate a passphrase against this setting, but if authentication succeeds, the passphrase should be re-hashed using the currently preferred method.</dd> 
<dt><code>CRYPT_SALT_TOO_CHEAP (Not implemented, yet)</code></dt> 
<dd><var>setting</var> specifies cost parameters that are considered too cheap for use with new passphrases. <code>crypt</code> will still authenticate a passphrase against this setting, but if authentication succeeds, the passphrase should be re-hashed using the currently preferred method.</dd>
</dl> <h2>FEATURE TEST MACROS</h2>
<p><code>&lt;crypt.h&gt;</code> will define the macro <code>CRYPT_CHECKSALT_AVAILABLE</code> if <code>crypt_checksalt</code> is available in the current version of libxcrypt.</p> <h2>BUGS</h2>
<p>Since full configurability is not yet implemented, the current implementation will only ever return <code>CRYPT_SALT_OK (0)</code> or <code>CRYPT_SALT_INVALID</code> when invoked.</p> <h2>PORTABILITY NOTES</h2>
<p>The function <code>crypt_checksalt</code> is not part of any standard. It was added to libxcrypt in version 4.3.0.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <a href="/docs/linux/man/7-attributes/">attributes</a>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td></td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), <a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3), <a href="/docs/linux/man/5-crypt/">crypt</a>(5)</p>
