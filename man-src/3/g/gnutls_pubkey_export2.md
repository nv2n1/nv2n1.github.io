---

title: "gnutls_pubkey_export2(3)"
name: "gnutls_pubkey_export2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pubkey_export2/"
description: "gnutls_pubkey_export2 – API function"
---

<p>gnutls_pubkey_export2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pubkey_export2(gnutls_pubkey_t key, gnutls_x509_crt_fmt_t format, gnutls_datum_t * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pubkey_t key</dt> 
<dd>Holds the certificate</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>the format of output params. One of PEM or DER.</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>will contain a certificate PEM or DER encoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the public key to DER or PEM format. The contents of the exported data is the SubjectPublicKeyInfo X.509 structure.</p>
<p>The output buffer will be allocated using <b>gnutls_malloc()</b>.</p>
<p>If the structure is PEM encoded, it will have a header of &quot;BEGIN CERTIFICATE&quot;.</p> <h2>RETURNS</h2>
<p>In case of failure a negative error code will be returned, and 0 on success.</p> <h2>SINCE</h2>
<p>3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
