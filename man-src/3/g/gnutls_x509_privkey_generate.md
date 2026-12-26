---

title: "gnutls_x509_privkey_generate(3)"
name: "gnutls_x509_privkey_generate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_generate/"
description: "gnutls_x509_privkey_generate – API function"
---

<p>gnutls_x509_privkey_generate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_generate(gnutls_x509_privkey_t key, gnutls_pk_algorithm_t algo, unsigned int bits, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>an initialized key</dd> 
<dt>gnutls_pk_algorithm_t algo</dt> 
<dd>is one of the algorithms in <b>gnutls_pk_algorithm_t</b>.</dd> 
<dt>unsigned int bits</dt> 
<dd>the size of the parameters to generate</dd> 
<dt>unsigned int flags</dt> 
<dd>Must be zero or flags from <b>gnutls_privkey_flags_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate a random private key. Note that this function must be called on an initialized private key.</p>
<p>The flag <b>GNUTLS_PRIVKEY_FLAG_PROVABLE</b> instructs the key generation process to use algorithms like Shawe-Taylor (from FIPS PUB186-4) which generate provable parameters out of a seed for RSA and DSA keys. See <b>gnutls_x509_privkey_generate2()</b> for more information.</p>
<p>Note that when generating an elliptic curve key, the curve can be substituted in the place of the bits parameter using the <b>GNUTLS_CURVE_TO_BITS()</b> macro. The input to the macro is any curve from <b>gnutls_ecc_curve_t</b>.</p>
<p>For DSA keys, if the subgroup size needs to be specified check the <b>GNUTLS_SUBGROUP_TO_BITS()</b> macro.</p>
<p>It is recommended to do not set the number of <i>bits</i> directly, use <b>gnutls_sec_param_to_pk_bits()</b> instead .</p>
<p>See also <b>gnutls_privkey_generate()</b>, <b>gnutls_x509_privkey_generate2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
