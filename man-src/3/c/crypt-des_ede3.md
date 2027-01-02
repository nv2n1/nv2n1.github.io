---
title: "Crypt::DES_EDE3(3)"
name: "crypt-des_ede3"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-des_ede3/"
description: "Crypt::DES_EDE3 – Triple-DES EDE encryption/decryption"
---

<p>Crypt::DES_EDE3 – Triple-DES EDE encryption/decryption</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::DES_EDE3;
    my $ede3 = Crypt::DES_EDE3-&gt;new($key);
    $ede3-&gt;encrypt($block);</code></pre><h2>DESCRIPTION</h2>
<p><i>Crypt::DES_EDE3</i> implements DES-EDE3 encryption. This is triple-DES encryption where an encrypt operation is encrypt-decrypt-encrypt, and decrypt is decrypt-encrypt-decrypt. This implementation uses <i>Crypt::DES</i> to do its dirty DES work, and simply provides a wrapper around that module: setting up the individual DES ciphers, initializing the keys, and performing the encryption/decryption steps.</p>
<p>DES-EDE3 encryption requires a key size of 24 bytes.</p>
<p>You're probably best off not using this module directly, as the <i>encrypt</i> and <i>decrypt</i> methods expect 8-octet blocks. You might want to use the module in conjunction with <i>Crypt::CBC</i>, for example. This would be DES-EDE3-CBC, or triple-DES in outer CBC mode.</p> <h2>USAGE</h2> <h3>$ede3 = Crypt::DES_EDE3-&gt;new($key)</h3>
<p>Creates a new <i>Crypt::DES_EDE3</i> object (really, a collection of three DES ciphers), and initializes each cipher with part of <i>$key</i><i></i>, which should be at least 24 bytes. If it's longer than 24 bytes, the extra bytes will be ignored.</p>
<p>Returns the new object.</p> <h3>$ede3-&gt;encrypt($block)</h3>
<p>Encrypts an 8-byte block of data <i>$block</i><i></i> using the three DES ciphers in an encrypt-decrypt-encrypt operation.</p>
<p>Returns the encrypted block.</p> <h3>$ede3-&gt;decrypt($block)</h3>
<p>Decrypts an 8-byte block of data <i>$block</i><i></i> using the three DES ciphers in a decrypt-encrypt-decrypt operation.</p>
<p>Returns the decrypted block.</p> <h3>$ede3-&gt;blocksize</h3>
<p>Returns the block size (8).</p> <h3>$ede3-&gt;keysize</h3>
<p>Returns the key size (24).</p> <h2>LICENSE</h2>
<p>Crypt::DES_EDE3 is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHTS</h2>
<p>Crypt::DES_EDE3 is Copyright 2001 Benjamin Trott, ben@rhumba.pair.com. All rights reserved.</p>
