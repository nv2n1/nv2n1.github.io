---
title: "Authen::Passphrase::LANManager(3)"
name: "authen-passphrase-lanmanager"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-lanmanager/"
description: "Authen::Passphrase::LANManager – passphrases using the LAN Manager hash algorithm"
---

<p>Authen::Passphrase::LANManager – passphrases using the LAN Manager hash algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::LANManager;
        $ppr = Authen::Passphrase::LANManager-&gt;new(
                hash_hex =&gt; "855c3697d9979e78ac404c4ba2c66533");
        $ppr = Authen::Passphrase::LANManager-&gt;new(
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::LANManager-&gt;from_rfc2307(
                "{LANMAN}855c3697d9979e78ac404c4ba2c66533");
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        $ppr0 = $ppr-&gt;first_half;
        $ppr1 = $ppr-&gt;second_half;
        if($ppr-&gt;match($passphrase)) { ...
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the Microsoft LAN Manager hash function. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The hash algorithm can be used on up to fourteen Latin-1 characters of passphrase. First the passphrase is folded to uppercase, and zero-padded to fourteen bytes. Then it is split into two halves. Each seven-byte half is used as a 56-bit DES key, to encrypt the fixed plaintext block &quot;KGS!@#$%&quot;. The eight-byte ciphertexts are concatenated to form the sixteen-byte hash. There is no salt.</p>
<p>Because the two halves of the passphrase are hashed separately, it is possible to manipulate (e.g., crack) a half hash in isolation. See Authen::Passphrase::LANManagerHalf.</p>
<p><i>Warning:</i> Don't even think about using this seriously. It's an exceptionally weak design, flawed in pretty much every respect.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::LANManager-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the LAN Manager hash algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 16 bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 32 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <dl> 
<dt>Authen::Passphrase::LANManager-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a LAN Manager passphrase recogniser from the supplied RFC2307 encoding. The string must consist of &quot;<b>{LANMAN}</b>&quot; (or its synonym &quot;<b>{LANM}</b>&quot;) followed by the hash in hexadecimal; case is ignored.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 16 bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 32 hexadecimal digits.</dd> 
<dt>$ppr-&gt;first_half</dt> 
<dd>Returns the hash of the first half of the passphrase, as an Authen::Passphrase::LANManagerHalf passphrase recogniser.</dd> 
<dt>$ppr-&gt;second_half</dt> 
<dd>Returns the hash of the second half of the passphrase, as an Authen::Passphrase::LANManagerHalf passphrase recogniser.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Authen::Passphrase::LANManagerHalf, Crypt::DES</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
