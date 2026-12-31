---
title: "amcryptsimple(8)"
name: "amcryptsimple"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcryptsimple/"
description: "amcryptsimple – reference simple crypt program for Amanda symmetric data encryption"
---

<p>amcryptsimple – reference simple crypt program for Amanda symmetric data encryption</p> <h2>SYNOPSIS</h2>
<pre><code>amcryptsimple to be called by Amanda only</code></pre><h2>DESCRIPTION</h2>
<p><b>amcryptsimple</b> calls <b>gpg</b> to perform symmetric data encryption on Amanda backup. <b>amcryptsimple</b> will search for the gpg program in the following directories: /usr/local/bin:/usr/bin:/usr/sbin:/bin:/sbin</p>
<p><b>amcryptsimple</b> uses one passphrase to encrypt the Amanda data and uses the same passphrase to decrypt the Amanda backup data. <b>amcryptsimple</b> uses AES256 as the symmetric cipher.</p> <h2>HOW TO CREATE PASSPHRASE</h2>
<p>Store the passphrase inside the home-directory of the Amanda user ($amanda_user) and protect it with proper permissions:</p>

<pre>echo my_secret_passphrase &gt; ~$amanda_user/.am_passphrase
chown $amanda_user:disk ~$amanda_user/.am_passphrase
chmod 700 ~$amanda_user/.am_passphrase</pre> <h2>NOTES</h2>
<p>Choose a good passphrase and protect it properly. Backup data can only be restored with the passphrase. There is no backdoor.</p>
<p>If storing and securing passphrase in your environment presents challenges, Amanda provide public-key data encryption through <b>amgpgcrypt</b>. Public-key encryption uses the public key to encrypt and uses the private key to decrypt.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/8-amcrypt/">amcrypt</a></b>(8), <b><a href="/docs/linux/man/8-amgpgcrypt/">amgpgcrypt</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
