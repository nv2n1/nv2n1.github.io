---

title: "gnutls_session_ticket_key_generate(3)"
name: "gnutls_session_ticket_key_generate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_ticket_key_generate/"
description: "gnutls_session_ticket_key_generate – API function"
---

<p>gnutls_session_ticket_key_generate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_ticket_key_generate(gnutls_datum_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_datum_t * key</dt> 
<dd>is a pointer to a <b>gnutls_datum_t</b> which will contain a newly created key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Generate a random key to encrypt security parameters within SessionTicket.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, or an error code.</p> <h2>SINCE</h2>
<p>2.10.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
