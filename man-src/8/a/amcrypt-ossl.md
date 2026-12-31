---
title: "amcrypt-ossl(8)"
name: "amcrypt-ossl"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcrypt-ossl/"
description: "amcrypt-ossl – crypt program for Amanda symmetric data encryption using OpenSSL"
---

<p>amcrypt-ossl – crypt program for Amanda symmetric data encryption using OpenSSL</p> <h2>SYNOPSIS</h2>
<pre><code>amcrypt-ossl [-d]</code></pre><h2>DESCRIPTION</h2>
<p><b>amcrypt-ossl</b> uses <b>OpenSSL</b> to encrypt and decrypt data. OpenSSL is available from www.openssl.org. OpenSSL offers a wide variety of cipher choices ( <b>amcrypt-ossl</b> defaults to 256-bit AES) and can use hardware cryptographic accelerators on several platforms.</p>
<p><b>amcrypt-ossl</b> will search for the OpenSSL program in the following directories: /bin:/usr/bin:/usr/local/bin:/usr/ssl/bin:/usr/local/ssl/bin.</p> <h2>PASSPHRASE MANAGEMENT</h2>
<p><b>amcrypt-ossl</b> uses the same pass phrase to encrypt and decrypt data. It is very important to store and protect the pass phrase properly. Encrypted backup data can <b>only</b> be recovered with the correct passphrase.</p>
<p>OpenSSL's key derivation routines use a salt to guard against dictionary attacks on the pass phrase; still it is important to pick a pass phrase that is hard to guess. The Diceware method (see www.diceware.com) can be used to create passphrases that are difficult to guess and easy to remember.</p> <h2>FILES</h2>
<p>/var/lib/amanda/.am_passphrase</p>
<p>File containing the pass phrase. It should not be readable by any user other than the Amanda user.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b>openssl</b>(1), <b><a href="/docs/linux/man/8-amcrypt-ossl-asym/">amcrypt-ossl-asym</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>www.openssl.org</dd>
</dl>
<p>http://www.openssl.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>www.diceware.com</dd>
</dl>
<p>http://www.diceware.com/</p>
