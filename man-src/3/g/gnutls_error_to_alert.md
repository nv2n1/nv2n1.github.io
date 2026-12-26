---

title: "gnutls_error_to_alert(3)"
name: "gnutls_error_to_alert"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_error_to_alert/"
description: "gnutls_error_to_alert – API function"
---

<p>gnutls_error_to_alert – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_error_to_alert(int err, int * level);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int err</dt> 
<dd>is a negative integer</dd> 
<dt>int * level</dt> 
<dd>the alert level will be stored there</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get an alert depending on the error code returned by a gnutls function. All alerts sent by this function should be considered fatal. The only exception is when <i>err</i> is <b>GNUTLS_E_REHANDSHAKE</b>, where a warning alert should be sent to the peer indicating that no renegotiation will be performed.</p>
<p>If there is no mapping to a valid alert the alert to indicate internal error (<b>GNUTLS_A_INTERNAL_ERROR</b>) is returned.</p> <h2>RETURNS</h2>
<p>the alert code to use for a particular error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
