---

title: "gnutls_alert_get(3)"
name: "gnutls_alert_get"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alert_get/"
description: "gnutls_alert_get – API function"
---

<p>gnutls_alert_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_alert_description_t gnutls_alert_get(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the last alert number received. This function should be called when <b>GNUTLS_E_WARNING_ALERT_RECEIVED</b> or <b>GNUTLS_E_FATAL_ALERT_RECEIVED</b> errors are returned by a gnutls function. The peer may send alerts if he encounters an error. If no alert has been received the returned value is undefined.</p> <h2>RETURNS</h2>
<p>the last alert received, a <b>gnutls_alert_description_t</b> value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
