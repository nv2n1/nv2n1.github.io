---
title: "gnutls_compress_certificate_set_methods(3)"
name: "gnutls_compress_certificate_set_methods"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_compress_certificate_set_methods/"
description: "gnutls_compress_certificate_set_methods – API function"
---

<p>gnutls_compress_certificate_set_methods – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_compress_certificate_set_methods(gnutls_session_t session, const gnutls_compression_method_t * methods, size_t methods_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const gnutls_compression_method_t * methods</dt> 
<dd>is a list of supported compression methods.</dd> 
<dt>size_t methods_len</dt> 
<dd>number of compression methods in <i>methods</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the supported compression methods for certificate compression for the given session. The list of supported compression methods will be used for a) requesting the compression of peer's certificate and b) selecting the method to compress the local certificate before sending it to the peer. The order of compression methods inside the list does matter as the method that appears earlier in the list will be preferred before the later ones. Note that even if you set the list of supported compression methods, the compression might not be used if the peer does not support any of your chosen compression methods.</p>
<p>The list of supported compression methods must meet the following criteria: Argument <i>methods</i> must be an array of valid compression methods of type <b>gnutls_compression_method_t</b>. Argument <i>methods_len</i> must contain the number of compression methods stored in the <i>methods</i> array and must be within range &lt;1, 127&gt;. The length constraints are defined by <b>MIN_COMPRESS_CERTIFICATE_METHODS</b> and <b>MAX_COMPRESS_CERTIFICATE_METHODS</b> macros located in the header file compress_certificate.h.</p>
<p>If either <i>methods</i> or <i>methods_len</i> is equal to 0, current list of supported compression methods will be unset.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p>
<p>Since 3.7.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
