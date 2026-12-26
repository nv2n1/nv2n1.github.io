---

title: "gnutls_x509_crt_set_subject_alternative_name(3)"
name: "gnutls_x509_crt_set_subject_alternative_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_subject_alternative_name/"
description: "gnutls_x509_crt_set_subject_alternative_name – API function"
---

<p>gnutls_x509_crt_set_subject_alternative_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_subject_alternative_name(gnutls_x509_crt_t crt, gnutls_x509_subject_alt_name_t type, const char * data_string);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>gnutls_x509_subject_alt_name_t type</dt> 
<dd>is one of the gnutls_x509_subject_alt_name_t enumerations</dd> 
<dt>const char * data_string</dt> 
<dd>The data to be set, a (0) terminated string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the subject alternative name certificate extension. This function assumes that data can be expressed as a null terminated string.</p>
<p>The name of the function is unfortunate since it is inconsistent with <b>gnutls_x509_crt_get_subject_alt_name()</b>.</p>
<p>See <b>gnutls_x509_crt_set_subject_alt_name()</b> for more information.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
