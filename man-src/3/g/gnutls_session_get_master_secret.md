---

title: "gnutls_session_get_master_secret(3)"
name: "gnutls_session_get_master_secret"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_master_secret/"
description: "gnutls_session_get_master_secret – API function"
---

<p>gnutls_session_get_master_secret – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_session_get_master_secret(gnutls_session_t session, gnutls_datum_t * secret);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * secret</dt> 
<dd>the session's master secret</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns pointers to the master secret used in the TLS session. The pointers are not to be modified or deallocated.</p>
<p>This function is only applicable under TLS 1.2 or earlier versions.</p> <h2>SINCE</h2>
<p>3.5.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
