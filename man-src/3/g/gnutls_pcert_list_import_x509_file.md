---
title: "gnutls_pcert_list_import_x509_file(3)"
name: "gnutls_pcert_list_import_x509_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pcert_list_import_x509_file/"
description: "gnutls_pcert_list_import_x509_file – API function"
---

<p>gnutls_pcert_list_import_x509_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pcert_list_import_x509_file(gnutls_pcert_st * pcert_list, unsigned * pcert_list_size, const char * file, gnutls_x509_crt_fmt_t format, gnutls_pin_callback_t pin_fn, void * pin_fn_userdata, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pcert_st * pcert_list</dt> 
<dd>The structures to store the certificates; must not contain initialized <b>gnutls_pcert_st</b> structures.</dd> 
<dt>unsigned * pcert_list_size</dt> 
<dd>Initially must hold the maximum number of certs. It will be updated with the number of certs available.</dd> 
<dt>const char * file</dt> 
<dd>A file or supported URI with the certificates to load</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd><b>GNUTLS_X509_FMT_DER</b> or <b>GNUTLS_X509_FMT_PEM</b> if a file is given</dd> 
<dt>gnutls_pin_callback_t pin_fn</dt> 
<dd>a PIN callback if not globally set</dd> 
<dt>void * pin_fn_userdata</dt> 
<dd>parameter for the PIN callback</dd> 
<dt>unsigned int flags</dt> 
<dd>zero or flags from <b>gnutls_certificate_import_flags</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This convenience function will import a certificate chain from the given file or supported URI to <b>gnutls_pcert_st</b> structures. The structures must be deinitialized afterwards using <b>gnutls_pcert_deinit()</b>.</p>
<p>This function will always return a sorted certificate chain.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value; if the <i>pcert</i> list doesn't have enough space <b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> will be returned.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
