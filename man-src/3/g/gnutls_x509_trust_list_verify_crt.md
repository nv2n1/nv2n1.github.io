---

title: "gnutls_x509_trust_list_verify_crt(3)"
name: "gnutls_x509_trust_list_verify_crt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_verify_crt/"
description: "gnutls_x509_trust_list_verify_crt – API function"
---

<p>gnutls_x509_trust_list_verify_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_verify_crt(gnutls_x509_trust_list_t list, gnutls_x509_crt_t * cert_list, unsigned int cert_list_size, unsigned int flags, unsigned int * voutput, gnutls_verify_output_function func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>gnutls_x509_crt_t * cert_list</dt> 
<dd>is the certificate list to be verified</dd> 
<dt>unsigned int cert_list_size</dt> 
<dd>is the certificate list size</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.</dd> 
<dt>unsigned int * voutput</dt> 
<dd>will hold the certificate verification output.</dd> 
<dt>gnutls_verify_output_function func</dt> 
<dd>If non-null will be called on each chain element verification with the output.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will try to verify the given certificate and return its status. The <i>voutput</i> parameter will hold an OR'ed sequence of <b>gnutls_certificate_status_t</b> flags.</p>
<p>The details of the verification are the same as in <b>gnutls_x509_trust_list_verify_crt2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
