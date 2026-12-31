---
title: "amcrypt(8)"
name: "amcrypt"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amcrypt/"
description: "amcrypt – reference crypt program for Amanda symmetric data encryption"
---

<p>amcrypt – reference crypt program for Amanda symmetric data encryption</p> <h2>SYNOPSIS</h2>
<pre><code>amcrypt</code></pre><h2>DESCRIPTION</h2>
<p><b>amcrypt</b> requires <b>aespipe</b>, <b>uuencode</b> and <b>gpg</b> to work. Aespipe is available from : http://loop-aes.sourceforge.net</p>
<p><b>amcrypt</b> will search for the aespipe program in the following directories: /usr/bin:/usr/local/bin:/sbin:/usr/sbin.</p>
<p><b>amcrypt</b> calls <b>amaespipe</b> and pass the <b>passphrase</b> through file descriptor 3. The passphrase should be stored in ~amanda/.am_passphrase.</p> <h2>HOW TO CREATE ENCRYPTION KEYS FOR AMCRYPT</h2>
<p>1. Create 65 random encryption keys and encrypt those keys using gpg. Reading from /dev/random may take indefinitely long if kernel's random entropy pool is empty. If that happens, do some other work on some other console (use keyboard, mouse and disks).</p>
<p>head -c 2925 /dev/random | uuencode -m - | head -n 66 | tail -n 65 \ | gpg --symmetric -a &gt; ~amanda/.gnupg/am_key.gpg</p>
<p>This will ask for a passphrase. Remember this passphrase as you will need it in the next step.</p>
<p>2. Store the passphrase inside the home-directory of the AMANDA-user and protect it with proper permissions:</p>
<pre>echo my_secret_passphrase &gt; ~amanda/.am_passphrase
chown amanda:disk ~amanda/.am_passphrase
chmod 700 ~amanda/.am_passphrase</pre> <h2>KEY AND PASSPHRASE</h2>
<p><b>amcrypt</b> uses the same key to encrypt and decrypt data.</p>
<p>It is very important to store and protect the key and the passphrase properly. Encrypted backup data can <b>only</b> be recovered with the correct key and passphrase.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/1-aespipe/">aespipe</a></b>(1), <b><a href="/docs/linux/man/8-amaespipe/">amaespipe</a></b>(8), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Kevin Till</b> &lt;kevin.till@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
