---
title: "gnutls_x509_crq_get_tlsfeatures(3)"
name: "gnutls_x509_crq_get_tlsfeatures"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_tlsfeatures/"
description: "gnutls_x509_crq_get_tlsfeatures – API function"
---

<p>gnutls_x509_crq_get_tlsfeatures – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_tlsfeatures(gnutls_x509_crq_t crq, gnutls_x509_tlsfeatures_t features, unsigned int flags, unsigned int * critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>An X.509 certificate request</dd> 
<dt>gnutls_x509_tlsfeatures_t features</dt> 
<dd>If the function succeeds, the features will be stored in this variable.</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or <b>GNUTLS_EXT_FLAG_APPEND</b></dd> 
<dt>unsigned int * critical</dt> 
<dd>the extension status</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will get the X.509 TLS features extension structure from the certificate request. The returned structure needs to be freed using <b>gnutls_x509_tlsfeatures_deinit()</b>.</p>
<p>When the <i>flags</i> is set to <b>GNUTLS_EXT_FLAG_APPEND</b>, then if the <i>features</i> structure is empty this function will behave identically as if the flag was not set. Otherwise if there are elements in the <i>features</i> structure then they will be merged with.</p>
<p>Note that <i>features</i> must be initialized prior to calling this function.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.5.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
