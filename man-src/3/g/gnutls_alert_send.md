---

title: "gnutls_alert_send(3)"
name: "gnutls_alert_send"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alert_send/"
description: "gnutls_alert_send – API function"
---

<p>gnutls_alert_send – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_alert_send(gnutls_session_t session, gnutls_alert_level_t level, gnutls_alert_description_t desc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_alert_level_t level</dt> 
<dd>is the level of the alert</dd> 
<dt>gnutls_alert_description_t desc</dt> 
<dd>is the alert description</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will send an alert to the peer in order to inform him of something important (eg. his Certificate could not be verified). If the alert level is Fatal then the peer is expected to close the connection, otherwise he may ignore the alert and continue.</p>
<p>The error code of the underlying record send function will be returned, so you may also receive <b>GNUTLS_E_INTERRUPTED</b> or <b>GNUTLS_E_AGAIN</b> as well.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
