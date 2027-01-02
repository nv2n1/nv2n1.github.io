---
title: "Authen::Passphrase::LANManagerHalf(3)"
name: "authen-passphrase-lanmanagerhalf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-lanmanagerhalf/"
description: "Authen::Passphrase::LANManagerHalf – passphrases using half the LAN Manager algorithm"
---

<p>Authen::Passphrase::LANManagerHalf – passphrases using half the LAN Manager algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::LANManagerHalf;
        $ppr = Authen::Passphrase::LANManagerHalf-&gt;new(
                hash_hex =&gt; "855c3697d9979e78");
        $ppr = Authen::Passphrase::LANManagerHalf-&gt;new(
                passphrase =&gt; "passphr");
        $ppr = Authen::Passphrase::LANManagerHalf-&gt;from_crypt(
                '$LM$855c3697d9979e78');
        $ppr = Authen::Passphrase::LANManagerHalf-&gt;from_rfc2307(
                '{CRYPT}$LM$855c3697d9979e78');
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates half of a passphrase hashed using the Microsoft LAN Manager hash function. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class. For the complete LAN Manager hash function, see Authen::Passphrase::LANManager.</p>
<p>In a spectacularly bad design decision, the Microsoft LAN Manager hash function splits the passphrase into two parts and hashes them separately. It is therefore possible to separate the halves of a LAN Manager hash, and do things with them (such as crack them) separately. This class is about using such a hash half on its own.</p>
<p>The half hash algorithm can be used on up to seven Latin-1 characters of passphrase. First the passphrase is folded to uppercase, and zero-padded to seven bytes. Then the seven bytes are used as a 56-bit DES key, to encrypt the fixed plaintext block &quot;KGS!@#$%&quot;. The eight byte ciphertext block is the half hash. There is no salt.</p>
<p><i>Warning:</i> Don't even think about using this seriously. It's an exceptionally weak design, flawed in pretty much every respect.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::LANManagerHalf-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the LAN Manager half hash algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 8 bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 16 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <dl> 
<dt>Authen::Passphrase::LANManagerHalf-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new LAN Manager half passphrase recogniser object from a crypt string. The crypt string must consist of &quot;<b>$LM</b><b>$</b>&quot; followed by the hash in lowercase hexadecimal.</dd> 
<dt>Authen::Passphrase::LANManagerHalf-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new LAN Manager half passphrase recogniser object from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 8 bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 16 hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Authen::Passphrase::LANManager, Crypt::DES</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
