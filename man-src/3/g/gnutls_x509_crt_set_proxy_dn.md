---

title: "gnutls_x509_crt_set_proxy_dn(3)"
name: "gnutls_x509_crt_set_proxy_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_proxy_dn/"
description: "gnutls_x509_crt_set_proxy_dn – API function"
---

<p>gnutls_x509_crt_set_proxy_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_proxy_dn(gnutls_x509_crt_t crt, gnutls_x509_crt_t eecrt, unsigned int raw_flag, const void * name, unsigned int sizeof_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a gnutls_x509_crt_t type with the new proxy cert</dd> 
<dt>gnutls_x509_crt_t eecrt</dt> 
<dd>the end entity certificate that will be issuing the proxy</dd> 
<dt>unsigned int raw_flag</dt> 
<dd>must be 0, or 1 if the CN is DER encoded</dd> 
<dt>const void * name</dt> 
<dd>a pointer to the CN name, may be NULL (but MUST then be added later)</dd> 
<dt>unsigned int sizeof_name</dt> 
<dd>holds the size of <i>name</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the subject in <i>crt</i> to the end entity's <br/> <i>eecrt</i> subject name, and add a single Common Name component <i>name</i> of size <i>sizeof_name</i> . This corresponds to the required proxy certificate naming style. Note that if <i>name</i> is <b>NULL</b>, you MUST set it later by using <b>gnutls_x509_crt_set_dn_by_oid()</b> or similar.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
