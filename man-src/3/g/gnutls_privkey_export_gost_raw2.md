---
title: "gnutls_privkey_export_gost_raw2(3)"
name: "gnutls_privkey_export_gost_raw2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_privkey_export_gost_raw2/"
description: "gnutls_privkey_export_gost_raw2 – API function"
---

<p>gnutls_privkey_export_gost_raw2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_privkey_export_gost_raw2(gnutls_privkey_t key, gnutls_ecc_curve_t * curve, gnutls_digest_algorithm_t * digest, gnutls_gost_paramset_t * paramset, gnutls_datum_t * x, gnutls_datum_t * y, gnutls_datum_t * k, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_privkey_t key</dt> 
<dd>Holds the public key</dd> 
<dt>gnutls_ecc_curve_t * curve</dt> 
<dd>will hold the curve</dd> 
<dt>gnutls_digest_algorithm_t * digest</dt> 
<dd>will hold the digest</dd> 
<dt>gnutls_gost_paramset_t * paramset</dt> 
<dd>will hold the GOST parameter set ID</dd> 
<dt>gnutls_datum_t * x</dt> 
<dd>will hold the x-coordinate</dd> 
<dt>gnutls_datum_t * y</dt> 
<dd>will hold the y-coordinate</dd> 
<dt>gnutls_datum_t * k</dt> 
<dd>will hold the private key</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_abstract_export_flags_t</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the GOST private key's parameters found in the given structure. The new parameters will be allocated using <b>gnutls_malloc()</b> and will be stored in the appropriate datum.</p> <h2>NOTE</h2>
<p>parameters will be stored with least significant byte first. On version 3.6.3 this was incorrectly returned in big-endian format.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
