---
title: "amcrypt-ossl-asym(8)"
name: "amcrypt-ossl-asym"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcrypt-ossl-asym/"
description: "amcrypt-ossl-asym – crypt program for Amanda asymmetric data encryption using OpenSSL"
---

<p>amcrypt-ossl-asym – crypt program for Amanda asymmetric data encryption using OpenSSL</p> <h2>SYNOPSIS</h2>
<pre><code>amcrypt-ossl-asym [-d]</code></pre><h2>DESCRIPTION</h2>
<p><b>amcrypt-ossl-asym</b> uses <b>OpenSSL</b> to encrypt and decrypt data. OpenSSL is available from www.openssl.org. OpenSSL offers a wide variety of cipher choices ( <b>amcrypt-ossl-asym</b> defaults to 256-bit AES) and can use hardware cryptographic accelerators on several platforms.</p>
<p><b>amcrypt-ossl-asym</b> will search for the OpenSSL program in the following directories: /bin:/usr/bin:/usr/local/bin:/usr/ssl/bin:/usr/local/ssl/bin.</p> <h2>GENERATING PUBLIC AND PRIVATE KEYS</h2>
<p>RSA keys can be generated with the standard OpenSSL commands, e.g.:</p>
<pre>$ cd /var/lib/amanda
$ openssl genrsa -aes128 -out backup-privkey.pem 1024
Generating RSA private key, 1024 bit long modulus
[...]
Enter pass phrase for backup-privkey.pem: <i>ENTER YOUR PASS PHRASE</i>
Verifying - Enter pass phrase for backup-key.pem: <i>ENTER YOUR PASS PHRASE</i>
$ openssl rsa -in backup-privkey.pem -pubout -out backup-pubkey.pem
Enter pass phrase for backup-privkey.pem: <i>ENTER YOUR PASS PHRASE</i>
Writing RSA key</pre>
<p>To generate a private key without a passphrase, omit the <b>-aes128</b> option. See <b>openssl_genrsa</b>(1) for more key generation options.</p>
<p>Note that it is always possible to generate the public key from the private key.</p> <h2>KEY AND PASSPHRASE MANAGEMENT</h2>
<p><b>amcrypt-ossl-asym</b> uses the <i>public key</i> to encrypt data. The security of the data does not depend on the confidentiality of the public key. The <i>private key</i> is used to decrypt data, and must be protected. Encrypted backup data cannot be recovered without the private key. The private key may optionally be encrypted with a passphrase.</p>
<p>While the public key must be online at all times to perorm backups, the private key and optional passphrase are only needed to restore data. It is recommended that the latter be stored offline all other times. For example, you could keep the private key on removable media, and copy it into place for a restore; or you could keep the private key online, encrypted with a passphrase that is present only for a restore.</p>
<p>OpenSSL's key derivation routines use a salt to guard against dictionary attacks on the pass phrase; still it is important to pick a pass phrase that is hard to guess. The Diceware method (see www.diceware.com) can be used to create passphrases that are difficult to guess and easy to remember.</p> <h2>FILES</h2>
<p>/var/lib/amanda/backup-privkey.pem</p>
<p>File containing the RSA private key. It should not be readable by any user other than the Amanda user.</p>
<p>/var/lib/amanda/backup-pubkey.pem</p>
<p>File containing the RSA public key.</p>
<p>/var/lib/amanda/.am_passphrase</p>
<p>File containing the passphrase. It should not be readable by any user other than the Amanda user.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b>openssl</b>(1), <b><a href="/docs/linux/man/8-amcrypt-ossl/">amcrypt-ossl</a></b>(8)</p>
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
