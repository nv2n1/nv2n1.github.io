---
title: "gnutls_x509_trust_list_iter_get_ca(3)"
name: "gnutls_x509_trust_list_iter_get_ca"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_iter_get_ca/"
description: "gnutls_x509_trust_list_iter_get_ca – API function"
---

<p>gnutls_x509_trust_list_iter_get_ca – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_iter_get_ca(gnutls_x509_trust_list_t list, gnutls_x509_trust_list_iter_t * iter, gnutls_x509_crt_t * crt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>gnutls_x509_trust_list_iter_t * iter</dt> 
<dd>A pointer to an iterator (initially the iterator should be <b>NULL</b>)</dd> 
<dt>gnutls_x509_crt_t * crt</dt> 
<dd>where the certificate will be copied</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function obtains a certificate in the trust list and advances the iterator to the next certificate. The certificate returned in <i>crt</i> must be deallocated with <b>gnutls_x509_crt_deinit()</b>.</p>
<p>When past the last element is accessed <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned and the iterator is reset.</p>
<p>The iterator is deinitialized and reset to <b>NULL</b> automatically by this function after iterating through all elements until <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b> is returned. If the iteration is aborted early, it must be manually deinitialized using <b>gnutls_x509_trust_list_iter_deinit()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
