---
title: "gnutls_certificate_get_ocsp_expiration(3)"
name: "gnutls_certificate_get_ocsp_expiration"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_get_ocsp_expiration/"
description: "gnutls_certificate_get_ocsp_expiration – API function"
---

<p>gnutls_certificate_get_ocsp_expiration – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
time_t gnutls_certificate_get_ocsp_expiration(gnutls_certificate_credentials_t sc, unsigned idx, int oidx, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t sc</dt> 
<dd>is a credentials structure.</dd> 
<dt>unsigned idx</dt> 
<dd>is a certificate chain index as returned by <b>gnutls_certificate_set_key()</b> and friends</dd> 
<dt>int oidx</dt> 
<dd>is an OCSP response index</dd> 
<dt>unsigned flags</dt> 
<dd>should be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the validity of the loaded OCSP responses, to provide information on when to reload/refresh them.</p>
<p>Note that the credentials structure should be read-only when in use, thus when reloading, either the credentials structure must not be in use by any sessions, or a new credentials structure should be allocated for new sessions.</p>
<p>When <i>oidx</i> is (-1) then the minimum refresh time for all responses is returned. Otherwise the index specifies the response corresponding to the <i>odix</i> certificate in the certificate chain.</p> <h2>RETURNS</h2>
<p>On success, the expiration time of the OCSP response. Otherwise (time_t)(-1) on error, or (time_t)-2 on out of bounds.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
