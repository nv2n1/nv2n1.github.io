---
title: "gnutls_pcert_import_x509_list(3)"
name: "gnutls_pcert_import_x509_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pcert_import_x509_list/"
description: "gnutls_pcert_import_x509_list – API function"
---

<p>gnutls_pcert_import_x509_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pcert_import_x509_list(gnutls_pcert_st * pcert_list, gnutls_x509_crt_t * crt, unsigned * ncrt, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pcert_st * pcert_list</dt> 
<dd>The structures to store the certificates; must not contain initialized <b>gnutls_pcert_st</b> structures.</dd> 
<dt>gnutls_x509_crt_t * crt</dt> 
<dd>The certificates to be imported</dd> 
<dt>unsigned * ncrt</dt> 
<dd>The number of certificates in <i>crt</i> ; will be updated if necessary</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or <b>GNUTLS_X509_CRT_LIST_SORT</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This convenience function will import the given certificates to an already allocated set of <b>gnutls_pcert_st</b> structures. The structures must be deinitialized afterwards using <b>gnutls_pcert_deinit()</b>. <i>pcert_list</i> should contain space for at least <i>ncrt</i> elements.</p>
<p>In the case <b>GNUTLS_X509_CRT_LIST_SORT</b> is specified and that function cannot sort the list, <b>GNUTLS_E_CERTIFICATE_LIST_UNSORTED</b> will be returned. Currently sorting can fail if the list size exceeds an internal constraint (16).</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
