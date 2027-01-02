---
title: "Authen::Passphrase::Crypt16(3)"
name: "authen-passphrase-crypt16"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-crypt16/"
description: "Authen::Passphrase::Crypt16 – passphrases using Ultrix crypt16 algorithm"
---

<p>Authen::Passphrase::Crypt16 – passphrases using Ultrix crypt16 algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::Crypt16;
        $ppr = Authen::Passphrase::Crypt16-&gt;new(
                salt_base64 =&gt; "qi",
                hash_base64 =&gt; "8H8R7OM4xMUNMPuRAZxlY.");
        $ppr = Authen::Passphrase::Crypt16-&gt;new(
                salt_random =&gt; 12,
                passphrase =&gt; "passphrase");
        $salt = $ppr-&gt;salt;
        $salt_base64 = $ppr-&gt;salt_base64_2;
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        $ppr0 = $ppr-&gt;first_half;
        $ppr1 = $ppr-&gt;second_half;
        if($ppr-&gt;match($passphrase)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the &quot;crypt16&quot; hash function found in Ultrix and Tru64. Do not confuse this with the &quot;bigcrypt&quot; found on HP-UX, Digital Unix, and OSF/1 (for which see Authen::Passphrase::BigCrypt). This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>This is a derivation of the original DES-based crypt function found on all Unices (see Authen::Passphrase::DESCrypt). The first eight bytes of the passphrase are used as a DES key to encrypt the all-bits-zero block through 20 rounds of (12-bit) salted DES. (The standard crypt function does this, but with 25 encryption rounds instead of 20.) Then the next eight bytes, or the null string if the passphrase is eight bytes or shorter, are used as a DES key to encrypt the all-bits-zero block through 5 rounds of salted DES with the same salt. The two eight-byte ciphertexts are concatenated to form the sixteen-byte hash.</p>
<p>A password hash of this scheme is conventionally represented in ASCII as a 24-character string using a base 64 encoding. The first two characters give the salt, the next eleven give the hash of the first half, and the last eleven give the hash of the second half. A hash thus encoded is used as a crypt string, on those systems where the crypt16 algorithm is part of <b>crypt()</b>, but the syntax clashes with that of bigcrypt. This module does not treat it as a crypt string syntax.</p>
<p>Because the two halves of the passphrase are hashed separately, it is possible to manipulate (e.g., crack) a half hash in isolation. See Authen::Passphrase::DESCrypt for handling of a single half.</p>
<p><i>Warning:</i> This is a fatally flawed design, often providing <i>less</i> security than the plain DES scheme alone. Do not use seriously.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Authen::Passphrase::Crypt16-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the crypt16 hash algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>salt</b></dt> 
<dd>The salt, as an integer in the range [0, 4096).</dd> 
<dt><b>salt_base64</b></dt> 
<dd>The salt, as a string of two base 64 digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute must be 12, indicating generation of 12 bits of salt.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 16 bytes.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of 22 base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The salt must be given, and either the hash or the passphrase.</p> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, as a Perl integer.</dd> 
<dt>$ppr-&gt;salt_base64_2</dt> 
<dd>Returns the salt, as a string of two base 64 digits.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 16 bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of 22 base 64 digits. This is the concatenation of the base 64 encodings of the two hashes, rather than a base64 encoding of the combined hash.</dd> 
<dt>$ppr-&gt;first_half</dt> 
<dd>Returns the hash of the first half of the passphrase, as an Authen::Passphrase::DESCrypt passphrase recogniser.</dd> 
<dt>$ppr-&gt;second_half</dt> 
<dd>Returns the hash of the second half of the passphrase, as an Authen::Passphrase::DESCrypt passphrase recogniser.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>This method is part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Authen::Passphrase::DESCrypt</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
