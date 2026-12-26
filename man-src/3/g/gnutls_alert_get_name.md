---

title: "gnutls_alert_get_name(3)"
name: "gnutls_alert_get_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_alert_get_name/"
description: "gnutls_alert_get_name – API function"
---

<p>gnutls_alert_get_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_alert_get_name(gnutls_alert_description_t alert);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_alert_description_t alert</dt> 
<dd>is an alert number.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return a string that describes the given alert number, or <b>NULL</b>. See <b>gnutls_alert_get()</b>.</p> <h2>RETURNS</h2>
<p>string corresponding to <b>gnutls_alert_description_t</b> value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
