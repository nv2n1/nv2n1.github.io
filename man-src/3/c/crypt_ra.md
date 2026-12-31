---

title: "crypt_ra(3)"
name: "crypt_ra"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt_ra/"
description: "crypt, crypt_r, crypt_rn, crypt_ra – passphrase hashing"
---

<p><code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, <code>crypt_ra</code> – passphrase hashing</p> <h2>LIBRARY</h2>
<p>Crypt Library (libcrypt, -lcrypt)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;crypt.h&gt;
char *
crypt(const char *phrase, const char *setting);
char *
crypt_r(const char *phrase, const char *setting, struct crypt_data *data);
char *
crypt_rn(const char *phrase, const char *setting, struct crypt_data *data, int size);
char *
crypt_ra(const char *phrase, const char *setting, void **data, int *size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> functions irreversibly “hash” <var>phrase</var> for storage in the system password database (<a href="/docs/linux/man/5-shadow/">shadow</a>(5)) using a cryptographic “hashing method.” The result of this operation is called a “hashed passphrase” or just a “hash.” Hashing methods are described in <a href="/docs/linux/man/5-crypt/">crypt</a>(5).</p>
<p><var>setting</var> controls which hashing method to use, and also supplies various parameters to the chosen method, most importantly a random “salt” which ensures that no two stored hashes are the same, even if the <var>phrase</var> strings are the same.</p>
<p>The <var>data</var> argument to <code>crypt_r</code> is a structure of type <var>struct crypt_data</var>. It has at least these fields:</p> <pre>struct crypt_data {
    char output[CRYPT_OUTPUT_SIZE];
    char setting[CRYPT_OUTPUT_SIZE];
    char input[CRYPT_MAX_PASSPHRASE_SIZE];
    char initialized;
};</pre> <p>Upon a successful return from <code>crypt_r</code>, the hashed passphrase will be stored in <var>output</var>. Applications are encouraged, but not required, to use the <var>input</var> and <var>setting</var> fields to store the strings that they will pass as <var>input phrase</var> and <var>setting</var> to <code>crypt_r</code>. This will make it easier to erase all sensitive data after it is no longer needed.</p>
<p>The <var>initialized</var> field must be set to zero before the first time a <var>struct crypt_data</var> object is first used in a call to <code>crypt_r</code>(). We recommend zeroing the entire object, not just <var>initialized</var> and not just the documented fields, before the first use. (Of course, do this before storing anything in <var>setting</var> and <var>input</var>.)</p>
<p>The <var>data</var> argument to <code>crypt_rn</code> should also point to a <var>struct crypt_data</var> object, and <var>size</var> should be the size of that object, cast to <var>int</var>. When used with <code>crypt_rn</code>, the entire <var>data</var> object (except for the <var>input</var> and <var>setting</var> fields) must be zeroed before its first use; this is not just a recommendation, as it is for <code>crypt_r</code>. Otherwise, the fields of the object have the same uses that they do for <code>crypt_r</code>.</p>
<p>On the first call to <code>crypt_ra</code>, <var>data</var> should be the address of a <var>void *</var> variable set to NULL, and <var>size</var> should be the address of an <var>int</var> variable set to zero. <code>crypt_ra</code> will allocate and initialize a <var>struct crypt_data</var> object, using <a href="/docs/linux/man/3-malloc/">malloc</a>(3), and write its address and size into the variables pointed to by <var>data</var> and <var>size</var>. These can be reused in subsequent calls. After the application is done hashing passphrases, it should deallocate the <var>struct crypt_data</var> object using <a href="/docs/linux/man/3-free/">free</a>(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> return a pointer to a string which encodes both the hashed passphrase, and the settings that were used to encode it. This string is directly usable as <var>setting</var> in other calls to <code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code>, and as <var>prefix</var> in calls to <code>crypt_gensalt</code>, <code>crypt_gensalt_rn</code>, and <code>crypt_gensalt_ra</code>. It will be entirely printable ASCII, and will not contain whitespace or the characters ‘<code>:</code>’, ‘<code>;</code>’, ‘<code>*</code>’, ‘<code>!</code>’, or ‘<code>\</code>’. See <a href="/docs/linux/man/5-crypt/">crypt</a>(5) for more detail on the format of hashed passphrases.</p>
<p><code>crypt</code> places its result in a static storage area, which will be overwritten by subsequent calls to <code>crypt</code>. It is not safe to call <code>crypt</code> from multiple threads simultaneously. It's also not recommended to use the pointer returned as an argument for another call to <code>crypt</code>, as some implementations, including earlier releases of libxcrypt, may overwrite the underlying static output buffer before computing the hash.</p>
<p><code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> place their result in the <var>output</var> field of their <var>data</var> argument. It is safe to call them from multiple threads simultaneously, as long as a separate <var>data</var> object is used for each thread. It's also not recommended to use the pointer returned as an argument for another call to <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> using the same <var>data</var> object for subsequent calls, as some implementations, including earlier releases of libxcrypt, may overwrite the <var>output</var> field of the passed <var>data</var> argument before computing the hash. Calling <code>crypt_ra</code> with the <var>phrase</var> and/or <var>setting</var> parameters located within a passed <var>data</var> object which is smaller than the size of <var>struct crypt_data</var> is not recommended, as some implementations, including earlier releases of libxcrypt, may not preserve the passed literals, if the <var>data</var> object needs to be altered.</p>
<p>Upon error, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> write an <i>invalid</i> hash to the <var>output</var> field of their <var>data</var> argument, and <code>crypt</code> writes an invalid hash to its static storage area. This string will be shorter than 13 characters, will begin with a ‘<code>*</code>’, and will not compare equal to <var>setting</var>.</p>
<p>Upon error, <code>crypt_rn</code> and <code>crypt_ra</code> return a null pointer. <code>crypt_r</code> and <code>crypt</code> may also return a null pointer, or they may return a pointer to the invalid hash, depending on how libcrypt was configured. (The option to return the invalid hash is for compatibility with old applications that assume that <code>crypt</code> cannot return a null pointer. See PORTABILITY NOTES below.)</p>
<p>All four functions set <var>errno</var> when they fail. When the functions succeed, the value of <var>errno</var> is unspecified and must not be relied upon.</p> <h2>ERRORS</h2>
<dl> 
<dt><code>EINVAL</code></dt> 
<dd><var>setting</var> is invalid, or requests a hashing method that is not supported.</dd> 
<dt><code>ERANGE</code></dt> 
<dd><var>phrase</var> is too long (more than <code>CRYPT_MAX_PASSPHRASE_SIZE</code> characters; some hashing methods may have lower limits). <br/> <code>crypt_rn</code> only: <var>size</var> is too small for the hashing method requested by <var>setting</var>.</dd> 
<dt><code>ENOMEM</code></dt> 
<dd>Failed to allocate internal scratch memory. <br/> <code>crypt_ra</code> only: failed to allocate memory for <var>data</var>.</dd> 
<dt><code>ENOSYS</code> or <code>EOPNOTSUPP</code></dt> 
<dd>Hashing passphrases is not supported at all on this installation, or the hashing method requested by <var>setting</var> is not supported. These error codes are not used by this version of libcrypt, but may be encountered on other systems.</dd>
</dl> <h2>PORTABILITY NOTES</h2>
<p><code>crypt</code> is included in POSIX, but <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> are not part of any standard.</p>
<p>POSIX does not specify any hashing methods, and does not require hashed passphrases to be portable between systems. In practice, hashed passphrases are portable as long as both systems support the hashing method that was used. However, the set of supported hashing methods varies considerably from system to system.</p>
<p>The behavior of <code>crypt</code> on errors isn't well standardized. Some implementations simply can't fail (except by crashing the program), others return a null pointer or a fixed string. Most implementations don't set <var>errno</var>, but some do. POSIX specifies returning a null pointer and setting <var>errno</var>, but it defines only one possible error, <code>ENOSYS</code>, in the case where <code>crypt</code> is not supported at all. Some older applications are not prepared to handle null pointers returned by <code>crypt</code>. The behavior described above for this implementation, setting <var>errno</var> and returning an invalid hash different from <var>setting</var>, is chosen to make these applications fail closed when an error occurs.</p>
<p>Due to historical restrictions on the export of cryptographic software from the USA, <code>crypt</code> is an optional POSIX component. Applications should therefore be prepared for <code>crypt</code> not to be available, or to always fail (setting <var>errno</var> to <code>ENOSYS</code>) at runtime.</p>
<p>POSIX specifies that <code>crypt</code> is declared in <code>&lt;unistd.h&gt;</code>, but only if the macro <code>_XOPEN_CRYPT</code> is defined and has a value greater than or equal to zero. Since libcrypt does not provide <code>&lt;unistd.h&gt;</code>, it declares <code>crypt</code>, <code>crypt_r</code>, <code>crypt_rn</code>, and <code>crypt_ra</code> in <code>&lt;crypt.h&gt;</code> instead.</p>
<p>On a minority of systems (notably recent versions of Solaris), <code>crypt</code> uses a thread-specific static storage buffer, which makes it safe to call from multiple threads simultaneously, but does not prevent each call within a thread from overwriting the results of the previous one.</p> <h2>BUGS</h2>
<p>Some implementations of <code>crypt</code>, upon error, return an invalid hash that is stored in a read-only location or only initialized once, which means that it is only safe to erase the buffer pointed to by the <code>crypt</code> return value if an error did not occur.</p>
<p><var>struct crypt_data</var> may be quite large (32kB in this implementation of libcrypt; over 128kB in some other implementations). This is large enough that it may be unwise to allocate it on the stack.</p>
<p>Some recently designed hashing methods need even more scratch memory, but the <code>crypt_r</code> interface makes it impossible to change the size of <var>struct crypt_data</var> without breaking binary compatibility. The <code>crypt_rn</code> interface could accommodate larger allocations for specific hashing methods, but the caller of <code>crypt_rn</code> has no way of knowing how much memory to allocate. <code>crypt_ra</code> does the allocation itself, but can only make a single call to <a href="/docs/linux/man/3-malloc/">malloc</a>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <a href="/docs/linux/man/7-attributes/">attributes</a>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>crypt</td> <td>Thread safety</td> <td>MT-Unsafe race:crypt</td> </tr> <tr> <td>crypt_r , crypt_rn , crypt_ra</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>HISTORY</h2>
<p>A rotor-based <code>crypt</code> function appeared in Version 6 AT&amp;T UNIX. The “traditional” DES-based <code>crypt</code> first appeared in Version 7 AT&amp;T UNIX.</p>
<p><code>crypt_r</code> originates with the GNU C Library. There's also a <code>crypt_r</code> function on HP-UX and MKS Toolkit, but the prototypes and semantics differ.</p>
<p><code>crypt_rn</code> and <code>crypt_ra</code> originate with the Openwall project.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt_gensalt/">crypt_gensalt</a>(3), <a href="/docs/linux/man/3-getpass/">getpass</a>(3), <a href="/docs/linux/man/3-getpwent/">getpwent</a>(3), <a href="/docs/linux/man/3-shadow/">shadow</a>(3), <a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/1-passwd/">passwd</a>(1), <a href="/docs/linux/man/5-crypt/">crypt</a>(5), <a href="/docs/linux/man/5-passwd/">passwd</a>(5), <a href="/docs/linux/man/5-shadow/">shadow</a>(5), <a href="/docs/linux/man/8-pam/">pam</a>(8)</p>
