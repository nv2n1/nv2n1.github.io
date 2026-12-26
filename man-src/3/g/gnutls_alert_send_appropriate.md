---

title: "gnutls_alert_send_appropriate(3)"
name: "gnutls_alert_send_appropriate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alert_send_appropriate/"
description: "gnutls_alert_send_appropriate – API function"
---

<p>gnutls_alert_send_appropriate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_alert_send_appropriate(gnutls_session_t session, int err);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int err</dt> 
<dd>is an error code returned by another GnuTLS function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sends an alert to the peer depending on the error code returned by a gnutls function. This function will call <b>gnutls_error_to_alert()</b> to determine the appropriate alert to send.</p>
<p>This function may also return <b>GNUTLS_E_AGAIN</b>, or <b>GNUTLS_E_INTERRUPTED</b>.</p>
<p>This function historically was always sending an alert to the peer, even if <i>err</i> was inappropriate to respond with an alert (e.g., <b>GNUTLS_E_SUCCESS</b>). Since 3.6.6 this function returns success without transmitting any data on error codes that should not result to an alert.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
