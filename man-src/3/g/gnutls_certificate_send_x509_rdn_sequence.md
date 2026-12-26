---

title: "gnutls_certificate_send_x509_rdn_sequence(3)"
name: "gnutls_certificate_send_x509_rdn_sequence"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_send_x509_rdn_sequence/"
description: "gnutls_certificate_send_x509_rdn_sequence – API function"
---

<p>gnutls_certificate_send_x509_rdn_sequence – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_certificate_send_x509_rdn_sequence(gnutls_session_t session, int status);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>a <b>gnutls_session_t</b> type.</dd> 
<dt>int status</dt> 
<dd>is 0 or 1</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If status is non zero, this function will order gnutls not to send the rdnSequence in the certificate request message. That is the server will not advertise its trusted CAs to the peer. If status is zero then the default behaviour will take effect, which is to advertise the server's trusted CAs.</p>
<p>This function has no effect in clients, and in authentication methods other than certificate with X.509 certificates.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
