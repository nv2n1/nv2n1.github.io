---
title: "gnutls_x509_privkey_import_gost_raw(3)"
name: "gnutls_x509_privkey_import_gost_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_import_gost_raw/"
description: "gnutls_x509_privkey_import_gost_raw – API function"
---

<p>gnutls_x509_privkey_import_gost_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_import_gost_raw(gnutls_x509_privkey_t key, gnutls_ecc_curve_t curve, gnutls_digest_algorithm_t digest, gnutls_gost_paramset_t paramset, const gnutls_datum_t * x, const gnutls_datum_t * y, const gnutls_datum_t * k);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>The data to store the parsed key</dd> 
<dt>gnutls_ecc_curve_t curve</dt> 
<dd>holds the curve</dd> 
<dt>gnutls_digest_algorithm_t digest</dt> 
<dd>will hold the digest</dd> 
<dt>gnutls_gost_paramset_t paramset</dt> 
<dd>will hold the GOST parameter set ID</dd> 
<dt>const gnutls_datum_t * x</dt> 
<dd>holds the x-coordinate</dd> 
<dt>const gnutls_datum_t * y</dt> 
<dd>holds the y-coordinate</dd> 
<dt>const gnutls_datum_t * k</dt> 
<dd>holds the k (private key)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given GOST private key's parameters to the native <b>gnutls_x509_privkey_t</b> format. The output will be stored in <i>key</i> . <i>digest</i> should be one of GNUTLS_DIG_GOSR_94, GNUTLS_DIG_STREEBOG_256 or GNUTLS_DIG_STREEBOG_512. If <i>paramset</i> is set to GNUTLS_GOST_PARAMSET_UNKNOWN default one will be selected depending on <br/> <i>digest</i> .</p> <h2>NOTE</h2>
<p>parameters should be stored with least significant byte first. On version 3.6.3 big-endian format was used incorrectly.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
