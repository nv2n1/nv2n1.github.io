---
title: "gnutls_srp_set_server_fake_salt_seed(3)"
name: "gnutls_srp_set_server_fake_salt_seed"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_set_server_fake_salt_seed/"
description: "gnutls_srp_set_server_fake_salt_seed – API function"
---

<p>gnutls_srp_set_server_fake_salt_seed – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_srp_set_server_fake_salt_seed(gnutls_srp_server_credentials_t cred, const gnutls_datum_t * seed, unsigned int salt_length);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_srp_server_credentials_t cred</dt> 
<dd>is a <b>gnutls_srp_server_credentials_t</b> type</dd> 
<dt>const gnutls_datum_t * seed</dt> 
<dd>is the seed data, only needs to be valid until the function returns; size of the seed must be greater than zero</dd> 
<dt>unsigned int salt_length</dt> 
<dd>is the length of the generated fake salts</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the seed that is used to generate salts for invalid (non-existent) usernames.</p>
<p>In order to prevent attackers from guessing valid usernames, when a user does not exist gnutls generates a salt and a verifier and proceeds with the protocol as usual. The authentication will ultimately fail, but the client cannot tell whether the username is valid (exists) or invalid.</p>
<p>If an attacker learns the seed, given a salt (which is part of the handshake) which was generated when the seed was in use, it can tell whether or not the authentication failed because of an unknown username. This seed cannot be used to reveal application data or passwords.</p>
<p> <br/> <i>salt_length</i> should represent the salt length your application uses. Generating fake salts longer than 20 bytes is not supported.</p>
<p>By default the seed is a random value, different each time a <b>gnutls_srp_server_credentials_t</b> is allocated and fake salts are 16 bytes long.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
