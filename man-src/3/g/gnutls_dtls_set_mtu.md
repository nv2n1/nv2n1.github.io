---

title: "gnutls_dtls_set_mtu(3)"
name: "gnutls_dtls_set_mtu"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dtls_set_mtu/"
description: "gnutls_dtls_set_mtu – API function"
---

<p>gnutls_dtls_set_mtu – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dtls.h&gt;
void gnutls_dtls_set_mtu(gnutls_session_t session, unsigned int mtu);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int mtu</dt> 
<dd>The maximum transfer unit of the transport</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the maximum transfer unit of the transport that DTLS packets are sent over. Note that this should exclude the IP (or IPv6) and UDP headers. So for DTLS over IPv6 on an Ethernet device with MTU 1500, the DTLS MTU set with this function would be 1500 - 40 (IPV6 header) - 8 (UDP header) = 1452.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
