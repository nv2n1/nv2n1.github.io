---
title: "gnutls_x509_trust_list_set_getissuer_function(3)"
name: "gnutls_x509_trust_list_set_getissuer_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_set_getissuer_function/"
description: "gnutls_x509_trust_list_set_getissuer_function – API function"
---

<p>gnutls_x509_trust_list_set_getissuer_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
void gnutls_x509_trust_list_set_getissuer_function(gnutls_x509_trust_list_t tlist, gnutls_x509_trust_list_getissuer_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t tlist</dt> 
<dd>is a <b>gnutls_x509_trust_list_t</b> type.</dd> 
<dt>gnutls_x509_trust_list_getissuer_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets a callback to be called when the peer's certificate chain is incomplete due a missing intermediate certificate. The callback may provide the missing certificate for use during verification.</p>
<p>The callback's function prototype is defined in gnutls/x509.h as:</p>
<p>int (*callback)(gnutls_x509_trust_list_t list, const gnutls_x509_crt_t cert, gnutls_x509_crt_t **issuers, unsigned int *issuers_size);</p>
<p>If the callback function is provided then gnutls will call it during the certificate verification procedure. The callback may wish to use <b>gnutls_x509_crt_get_authority_info_access()</b> to get a URI from which to attempt to download the missing issuer certificate, if available.</p>
<p>On a successful call, the callback shall set '*issuers' and '*issuers_size' even if the result is empty; in that case '*issuers' will point to <b>NULL</b> and allocated using <b>gnutls_x509_crt_list_import2()</b>. The ownership of both the array and the elements is transferred to the caller and thus the application does not need to maintain the memory after the call.</p>
<p>The callback function should return 0 if the attempt to retrieve the issuer certificates for 'crt' succeeded, or non-zero to indicate any error occurred during the attempt. In the latter case, '*issuers' and '*issuers_size' are not set.</p> <h2>SINCE</h2>
<p>3.7.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
