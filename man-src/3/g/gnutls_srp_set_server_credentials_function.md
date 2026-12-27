---
title: "gnutls_srp_set_server_credentials_function(3)"
name: "gnutls_srp_set_server_credentials_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_set_server_credentials_function/"
description: "gnutls_srp_set_server_credentials_function – API function"
---

<p>gnutls_srp_set_server_credentials_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_srp_set_server_credentials_function(gnutls_srp_server_credentials_t cred, gnutls_srp_server_credentials_function * func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_srp_server_credentials_t cred</dt> 
<dd>is a <b>gnutls_srp_server_credentials_t</b> type.</dd> 
<dt>gnutls_srp_server_credentials_function * func</dt> 
<dd>is the callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used to set a callback to retrieve the user's SRP credentials. The callback's function form is:</p>
<p>int (*callback)(gnutls_session_t, const char* username, gnutls_datum_t *salt, gnutls_datum_t *verifier, gnutls_datum_t *generator, gnutls_datum_t *prime);</p>
<p> <br/> <i>username</i> contains the actual username. The <i>salt</i> , <i>verifier</i> , <i>generator</i> and <i>prime</i> must be filled in using the <b>gnutls_malloc()</b>. For convenience <i>prime</i> and <i>generator</i> may also be one of the static parameters defined in gnutls.h.</p>
<p>Initially, the data field is NULL in every <b>gnutls_datum_t</b> structure that the callback has to fill in. When the callback is done GnuTLS deallocates all of those buffers which are non-NULL, regardless of the return value.</p>
<p>In order to prevent attackers from guessing valid usernames, if a user does not exist, g and n values should be filled in using a random user's parameters. In that case the callback must return the special value (1). See <b>gnutls_srp_set_server_fake_salt_seed</b> too. If this is not required for your application, return a negative number from the callback to abort the handshake.</p>
<p>The callback function will only be called once per handshake. The callback function should return 0 on success, while -1 indicates an error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
