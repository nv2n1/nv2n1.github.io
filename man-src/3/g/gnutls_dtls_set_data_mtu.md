---

title: "gnutls_dtls_set_data_mtu(3)"
name: "gnutls_dtls_set_data_mtu"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dtls_set_data_mtu/"
description: "gnutls_dtls_set_data_mtu – API function"
---

<p>gnutls_dtls_set_data_mtu – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dtls.h&gt;
int gnutls_dtls_set_data_mtu(gnutls_session_t session, unsigned int mtu);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int mtu</dt> 
<dd>The maximum unencrypted transfer unit of the session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the maximum size of the *unencrypted* records which will be sent over a DTLS session. It is equivalent to calculating the DTLS packet overhead with the current encryption parameters, and calling <b>gnutls_dtls_set_mtu()</b> with that value. In particular, this means that you may need to call this function again after any negotiation or renegotiation, in order to ensure that the MTU is still sufficient to account for the new protocol overhead.</p>
<p>In most cases you only need to call <b>gnutls_dtls_set_mtu()</b> with the maximum MTU of your transport layer.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> (0) on success, or a negative error code.</p> <h2>SINCE</h2>
<p>3.1</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
