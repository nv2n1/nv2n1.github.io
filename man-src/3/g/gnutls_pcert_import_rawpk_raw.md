---
title: "gnutls_pcert_import_rawpk_raw(3)"
name: "gnutls_pcert_import_rawpk_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pcert_import_rawpk_raw/"
description: "gnutls_pcert_import_rawpk_raw – API function"
---

<p>gnutls_pcert_import_rawpk_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pcert_import_rawpk_raw(gnutls_pcert_st * pcert, const gnutls_datum_t * rawpubkey, gnutls_x509_crt_fmt_t format, unsigned int key_usage, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pcert_st * pcert</dt> 
<dd>The pcert structure to import the data into.</dd> 
<dt>const gnutls_datum_t * rawpubkey</dt> 
<dd>The raw public-key in <b>gnutls_datum_t</b> format to be imported.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>The format of the raw public-key. DER or PEM.</dd> 
<dt>unsigned int key_usage</dt> 
<dd>An ORed sequence of <b>GNUTLS_KEY_</b>* flags.</dd> 
<dt>unsigned int flags</dt> 
<dd>zero for now</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This convenience function will import (i.e. convert) the given raw public key <i>rawpubkey</i> into a <b>gnutls_pcert_st</b> structure. The structure must be deinitialized afterwards using <b>gnutls_pcert_deinit()</b>. Note that the caller is responsible for freeing <i>rawpubkey</i> . All necessary values will be copied into <i>pcert</i> .</p>
<p>Key usage (as defined by X.509 extension (2.5.29.15)) can be explicitly set because there is no certificate structure around the key to define this value. See for more info <b>gnutls_x509_crt_get_key_usage()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.6.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
