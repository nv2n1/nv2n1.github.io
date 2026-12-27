---
title: "gnutls_pkcs7_get_signature_info(3)"
name: "gnutls_pkcs7_get_signature_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_get_signature_info/"
description: "gnutls_pkcs7_get_signature_info – API function"
---

<p>gnutls_pkcs7_get_signature_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_get_signature_info(gnutls_pkcs7_t pkcs7, unsigned idx, gnutls_pkcs7_signature_info_st * info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>should contain a <b>gnutls_pkcs7_t</b> type</dd> 
<dt>unsigned idx</dt> 
<dd>the index of the signature info to check</dd> 
<dt>gnutls_pkcs7_signature_info_st * info</dt> 
<dd>will contain the output signature</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return information about the signature identified by idx in the provided PKCS <b>7</b> structure. The information should be deinitialized using <b>gnutls_pkcs7_signature_info_deinit()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
