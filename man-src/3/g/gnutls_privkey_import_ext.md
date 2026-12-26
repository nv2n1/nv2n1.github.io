---

title: "gnutls_privkey_import_ext(3)"
name: "gnutls_privkey_import_ext"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_import_ext/"
description: "gnutls_privkey_import_ext – API function"
---

<p>gnutls_privkey_import_ext – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_import_ext(gnutls_privkey_t pkey, gnutls_pk_algorithm_t pk, void * userdata, gnutls_privkey_sign_func sign_func, gnutls_privkey_decrypt_func decrypt_func, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t pkey</dt> 
<dd>The private key</dd> 
<dt>gnutls_pk_algorithm_t pk</dt> 
<dd>The public key algorithm</dd> 
<dt>void * userdata</dt> 
<dd>private data to be provided to the callbacks</dd> 
<dt>gnutls_privkey_sign_func sign_func</dt> 
<dd>callback for signature operations</dd> 
<dt>gnutls_privkey_decrypt_func decrypt_func</dt> 
<dd>callback for decryption operations</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags for the import</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will associate the given callbacks with the <b>gnutls_privkey_t</b> type. At least one of the two callbacks must be non-null.</p>
<p>Note that the signing function is supposed to &quot;raw&quot; sign data, i.e., without any hashing or preprocessing. In case of RSA the DigestInfo will be provided, and the signing function is expected to do the PKCS <b>1</b> 1.5 padding and the exponentiation.</p>
<p>See also <b>gnutls_privkey_import_ext3()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
