---
title: "amgpgcrypt(8)"
name: "amgpgcrypt"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amgpgcrypt/"
description: "amgpgcrypt – reference crypt program for Amanda public-key data encryption"
---

<p>amgpgcrypt – reference crypt program for Amanda public-key data encryption</p> <h2>SYNOPSIS</h2>
<pre><code>amgpgcrypt to be called by Amanda only</code></pre><h2>DESCRIPTION</h2>
<p><b>amgpgcrypt</b> calls <b>gpg</b> to perform public-key data encryption on Amanda backup. <b>amgpgcrypt</b> will search for the gpg program in the following directories: /usr/local/bin:/usr/bin:/usr/sbin:/bin:/sbin</p>
<p><b>amgpgcrypt</b> sets GNUPGHOME to $AMANDA_HOME/.gnupg where gpg will look for the gpg keys. <b>amgpgcrypt</b> uses the public key to encrypt the Amanda data and uses the private key to decrypt the Amanda backup data. Thus, passphrase is only required at the time of data restore.</p> <h2>KEY AND PASSPHRASE</h2>
<p><b>amgpgcrypt</b> uses the private key to decrypt Amanda backup data.</p>
<p>It is very important to store, manage and protect the key and the passphrase properly. Encrypted backup data can <b>only</b> be recovered with the correct key and passphrase.</p> <h2>HOW TO CREATE ENCRYPTION KEYS AND PASSPHRASE FOR AMGPGCRYPT</h2>
<p>Store the passphrase that you used in following &quot;gpg --gen-key&quot; command inside the home-directory of the AMANDA-user($amanda_user) and protect it with proper permissions:</p>
<p> <br/> echo my_secret_passphrase &gt; ~$amanda_user/.am_passphrase <br/> chown $amanda_user:disk ~$amanda_user/.am_passphrase <br/> chmod 700 ~$amanda_user/.am_passphrase</p>
<p>Run &quot;gpg --gen-key&quot;. Below is an example:</p>
<pre>$ gpg --gen-key
gpg (GnuPG) 1.2.6; Copyright (C) 2004 Free Software Foundation, Inc.
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions. See the file COPYING for details.
Please select what kind of key you want:
   (1) DSA and ElGamal (default)
   (2) DSA (sign only)
   (4) RSA (sign only)
Your selection? 1
DSA keypair will have 1024 bits.
About to generate a new ELG-E keypair.
              minimum keysize is  768 bits
              default keysize is 1024 bits
    highest suggested keysize is 2048 bits
What keysize do you want? (1024)
Requested keysize is 1024 bits
Please specify how long the key should be valid.
         0 = key does not expire
      (n)  = key expires in n days
      (n)w = key expires in n weeks
      (n)m = key expires in n months
      (n)y = key expires in n years
Key is valid for? (0) 6m
Key expires at Sun 06 Aug 2006 03:51:25 PM PDT
Is this correct (y/n)? y
You need a User-ID to identify your key; the software constructs the user id
from Real Name, Comment and Email Address in this form:
    &quot;Heinrich Heine (Der Dichter) (heinrichh@duesseldorf.de)&quot;
Real name: backup
Email address:
Comment: gpg keys for backup
You selected this USER-ID:
    &quot;backup (gpg keys for backup)&quot;
Change (N)ame, (C)omment, (E)mail or (O)kay/(Q)uit? o
You need a Passphrase to protect your secret key.
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enough entropy.
We need to generate a lot of random bytes. It is a good idea to perform
some other action (type on the keyboard, move the mouse, utilize the
disks) during the prime generation; this gives the random number
generator a better chance to gain enough entropy.
public and secret key created and signed.
key marked as ultimately trusted.
pub  1024D/4417A8CB 2006-02-07 backup (gpg keys for backup)
     Key fingerprint = 139C 6369 44FC 7F1A 655C  E5E9 7EAA 515A 4417 A8CB
sub  1024g/8C3A6A78 2006-02-07 [expires: 2006-08-06]</pre> <h2>FILES</h2>
<p><b>$AMANDA_HOME/.gnupg/pubring.gpg</b></p>
<p>The public key. <b>amgpgcrypt</b> encrypt data with this public key along with the cipher algorithm.</p>
<p><b>$AMANDA_HOME/.gnupg/secring.gpg</b></p>
<p>The private/secret key. It's only needed during amrecover/amrestore. Store and protect it properly during other time.</p>
<p><b>$AMANDA_HOME/.am_passphrase</b></p>
<p>The passphrase. It's only needed during amrecover/amrestore. Store and protect it properly during other time.</p> <h2>BUGS</h2>
<p>Amanda has problem with gpg mdc(modification detection code) in the binary mode. <b>amgpgcrypt</b> calls gpg with mdc disabled</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/8-amcrypt/">amcrypt</a></b>(8), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
