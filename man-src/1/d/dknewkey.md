---
title: "dknewkey(1)"
name: "dknewkey"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dknewkey/"
description: "dknewkey – Generates new DKIM public/private key pairs"
---

<p>dknewkey – Generates new DKIM public/private key pairs</p> <h2>VERSION</h2>
<p>0.8.0</p>
 <h2>DESCRIPTION</h2>
<p>dknewykey generates new DKIM keys.</p>
<p>For RSA keys, it defaults to 2048 bit key size. This is controlled by the BITS_REQUIRED variable. ed25519 keys do not have a variable size.</p>
<p>For RSA keys, it uses openssl to do the generation. By default it assumes this is located at /usr/bin/openssl. This is controlled by the OPENSSL_BINARY variable. For ed25519 keys, PyNaCl (python-nacl in Debian and derivatives) is used. For RSA keys k=sha256 is now included in the public DNS record to prevent inadvertent use with the now obsolete sha1 hash algorithm (See RFC 8301).</p>
 <h2>USAGE</h2>
<p>dknewkey.py [-h] [--ktype {rsa,ed25519}] key_name</p>
<p>mandatory positional arguments: <br/> key_name</p>
<p>optional arguments: <br/> -h, --help show this help message and exit <br/> --ktype {rsa,ed25519} <br/> DKIM key type: Default is rsa</p>
<p>NOTE: Depending on the packaging and distribution, the exact path and name for the executable may vary.</p>
 <h2>AUTHORS</h2>
<p>This version of <b>dknewkey</b> was written by Brandon Long &lt;blong@google.com&gt;. It has been substantially rewritten by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt; and is licensed under the same terms as dkimpy.</p>
