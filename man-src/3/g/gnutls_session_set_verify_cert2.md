---
title: "gnutls_session_set_verify_cert2(3)"
name: "gnutls_session_set_verify_cert2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_set_verify_cert2/"
description: "gnutls_session_set_verify_cert2 – API function"
---

<p>gnutls_session_set_verify_cert2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_session_set_verify_cert2(gnutls_session_t session, gnutls_typed_vdata_st * data, unsigned elements, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>gnutls_typed_vdata_st * data</dt> 
<dd>an array of typed data</dd> 
<dt>unsigned elements</dt> 
<dd>the number of data elements</dd> 
<dt>unsigned flags</dt> 
<dd>flags for certificate verification -- <b>gnutls_certificate_verify_flags</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function instructs GnuTLS to verify the peer's certificate using the provided typed data information. If the verification fails the handshake will also fail with <b>GNUTLS_E_CERTIFICATE_VERIFICATION_ERROR</b>. In that case the verification result can be obtained using <b>gnutls_session_get_verify_cert_status()</b>.</p>
<p>The acceptable typed data are the same as in <b>gnutls_certificate_verify_peers()</b>, and once set must remain valid for the lifetime of the session. More precisely they should be available during any subsequent handshakes.</p>
<p>If <i>flags</i> is provided which contain a profile, this function should be called after any session priority setting functions.</p> <h2>SINCE</h2>
<p>3.4.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
