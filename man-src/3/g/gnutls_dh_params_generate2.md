---

title: "gnutls_dh_params_generate2(3)"
name: "gnutls_dh_params_generate2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dh_params_generate2/"
description: "gnutls_dh_params_generate2 – API function"
---

<p>gnutls_dh_params_generate2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_dh_params_generate2(gnutls_dh_params_t dparams, unsigned int bits);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_dh_params_t dparams</dt> 
<dd>The parameters</dd> 
<dt>unsigned int bits</dt> 
<dd>is the prime's number of bits</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will generate a new pair of prime and generator for use in the Diffie-Hellman key exchange. This may take long time.</p>
<p>It is recommended not to set the number of bits directly, but use <b>gnutls_sec_param_to_pk_bits()</b> instead. Also note that the DH parameters are only useful to servers. Since clients use the parameters sent by the server, it's of no use to call this in client side.</p>
<p>The parameters generated are of the DSA form. It also is possible to generate provable parameters (following the Shawe-Taylor algorithm), using <b>gnutls_x509_privkey_generate2()</b> with DSA option and the <b>GNUTLS_PRIVKEY_FLAG_PROVABLE</b> flag set. These can the be imported with <b>gnutls_dh_params_import_dsa()</b>.</p>
<p>It is no longer recommended for applications to generate parameters. See the &quot;Parameter generation&quot; section in the manual.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
