---

title: "gnutls_ocsp_req_set_nonce(3)"
name: "gnutls_ocsp_req_set_nonce"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ocsp_req_set_nonce/"
description: "gnutls_ocsp_req_set_nonce – API function"
---

<p>gnutls_ocsp_req_set_nonce – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/ocsp.h&gt;
int gnutls_ocsp_req_set_nonce(gnutls_ocsp_req_t req, unsigned int critical, const gnutls_datum_t * nonce);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_ocsp_req_t req</dt> 
<dd>should contain a <b>gnutls_ocsp_req_t</b> type</dd> 
<dt>unsigned int critical</dt> 
<dd>critical flag, normally false.</dd> 
<dt>const gnutls_datum_t * nonce</dt> 
<dd>the nonce data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add an nonce extension to the OCSP request. Calling this function multiple times will overwrite values from earlier calls.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
