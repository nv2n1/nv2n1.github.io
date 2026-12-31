---
title: "amaespipe(8)"
name: "amaespipe"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amaespipe/"
description: "amaespipe – wrapper program for aespipe"
---

<p>amaespipe – wrapper program for aespipe</p> <h2>SYNOPSIS</h2>
<pre><code>amaespipe</code></pre><h2>DESCRIPTION</h2>
<p><b>amaespipe</b> requires <b>aespipe</b>, <b>uuencode</b> and <b>gpg</b> to work. Aespipe is available from : http://loop-aes.sourceforge.net</p>
<p><b>amaespipe</b> will search for the aespipe program in the following directories: /usr/bin:/usr/local/bin:/sbin:/usr/sbin.</p>
<p><b>amaespipe</b> is called by <b>amcrypt</b> for Amanda data encryption.</p>
<p><b>amaespipe</b> is based on aespipe's bzaespipe program. It calls aespipe to encrypt data using AES256 as the encryption and SHA256 as the hash function. GPG key should be stored in $AMANDA_HOME/.gnupg/am_key.gpg. <b>amaespipe</b> reads passphrase from file descriptor 3. During decryption, <b>amaespipe</b> autodects encryption type and hash function from the encrypted image.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/1-aespipe/">aespipe</a></b>(1), <b><a href="/docs/linux/man/8-amcrypt/">amcrypt</a></b>(8), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
