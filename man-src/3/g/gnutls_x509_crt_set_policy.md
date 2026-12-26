---

title: "gnutls_x509_crt_set_policy(3)"
name: "gnutls_x509_crt_set_policy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_policy/"
description: "gnutls_x509_crt_set_policy – API function"
---

<p>gnutls_x509_crt_set_policy – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_policy(gnutls_x509_crt_t crt, const struct gnutls_x509_policy_st * policy, unsigned int critical);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>should contain a <b>gnutls_x509_crt_t</b> type</dd> 
<dt>const struct gnutls_x509_policy_st * policy</dt> 
<dd>A pointer to a policy</dd> 
<dt>unsigned int critical</dt> 
<dd>use non-zero if the extension is marked as critical</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the certificate policy extension (2.5.29.32). Multiple calls to this function append a new policy.</p>
<p>Note the maximum text size for the qualifier <b>GNUTLS_X509_QUALIFIER_NOTICE</b> is 200 characters. This function will fail with <b>GNUTLS_E_INVALID_REQUEST</b> if this is exceeded.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.1.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
