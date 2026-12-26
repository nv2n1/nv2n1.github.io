---

title: "gnutls_x509_crq_get_dn(3)"
name: "gnutls_x509_crq_get_dn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_get_dn/"
description: "gnutls_x509_crq_get_dn – API function"
---

<p>gnutls_x509_crq_get_dn – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_get_dn(gnutls_x509_crq_t crq, char * buf, size_t * buf_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>char * buf</dt> 
<dd>a pointer to a structure to hold the name (may be <b>NULL</b>)</dd> 
<dt>size_t * buf_size</dt> 
<dd>initially holds the size of <i>buf</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will copy the name of the Certificate request subject to the provided buffer. The name will be in the form &quot;C=xxxx,O=yyyy,CN=zzzz&quot; as described in RFC 2253. The output string <br/> <i>buf</i> will be ASCII or UTF-8 encoded, depending on the certificate data.</p>
<p>This function does not output a fully RFC4514 compliant string, if that is required see <b>gnutls_x509_crq_get_dn3()</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SHORT_MEMORY_BUFFER</b> if the provided buffer is not long enough, and in that case the * <i>buf_size</i> will be updated with the required size. On success 0 is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
