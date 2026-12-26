---

title: "gnutls_x509_crl_set_next_update(3)"
name: "gnutls_x509_crl_set_next_update"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_set_next_update/"
description: "gnutls_x509_crl_set_next_update – API function"
---

<p>gnutls_x509_crl_set_next_update – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_set_next_update(gnutls_x509_crl_t crl, time_t exp_time);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>time_t exp_time</dt> 
<dd>The actual time</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the time this CRL will be updated. This is an optional value to be set on a CRL and this call can be omitted when generating a CRL.</p>
<p>Prior to GnuTLS 3.5.7, setting a nextUpdate field was required in order to generate a CRL.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
