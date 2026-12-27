---
title: "gnutls_x509_ct_sct_get(3)"
name: "gnutls_x509_ct_sct_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_ct_sct_get/"
description: "gnutls_x509_ct_sct_get – API function"
---

<p>gnutls_x509_ct_sct_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509-ext.h&gt;
int gnutls_x509_ct_sct_get(const gnutls_x509_ct_scts_t scts, unsigned idx, time_t * timestamp, gnutls_datum_t * logid, gnutls_sign_algorithm_t * sigalg, gnutls_datum_t * signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_x509_ct_scts_t scts</dt> 
<dd>A list of SCTs</dd> 
<dt>unsigned idx</dt> 
<dd>The index of the target SCT in the list</dd> 
<dt>time_t * timestamp</dt> 
<dd>The timestamp of the SCT</dd> 
<dt>gnutls_datum_t * logid</dt> 
<dd>The LogID field of the SCT; must be freed with <b>gnutls_free()</b></dd> 
<dt>gnutls_sign_algorithm_t * sigalg</dt> 
<dd>The signature algorithm</dd> 
<dt>gnutls_datum_t * signature</dt> 
<dd>The signature of the SCT; must be freed with <b>gnutls_free()</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a specific SCT (Signed Certificate Timestamp) stored in the SCT list <i>scts</i> .</p>
<p>The datums holding the SCT's LogId and signature will be allocated using <b>gnutls_malloc()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) will be returned on success, <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> if <i>idx</i> exceeds the number of SCTs in the list or a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
