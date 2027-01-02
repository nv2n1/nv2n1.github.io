---
title: "Authen::Passphrase::BigCrypt(3)"
name: "authen-passphrase-bigcrypt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-bigcrypt/"
description: "Authen::Passphrase::BigCrypt – passphrases using bigcrypt algorithm"
---

<p>Authen::Passphrase::BigCrypt – passphrases using bigcrypt algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::BigCrypt;
        $ppr = Authen::Passphrase::BigCrypt-&gt;new(
                salt_base64 =&gt; "qi",
                hash_base64 =&gt; "yh4XPJGsOZ2MEAyLkfWqeQ");
        $ppr = Authen::Passphrase::BigCrypt-&gt;new(
                salt_random =&gt; 12,
                passphrase =&gt; "passphrase");
        $salt = $ppr-&gt;salt;
        $salt_base64 = $ppr-&gt;salt_base64_2;
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        $pprs = $ppr-&gt;sections;
        if($ppr-&gt;match($passphrase)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the &quot;bigcrypt&quot; hash function found in HP-UX, Digital Unix, OSF/1, and some other flavours of Unix. Do not confuse this with the &quot;crypt16&quot; found on Ultrix and Tru64 (for which see Authen::Passphrase::Crypt16). This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>This is a derivation of the original DES-based crypt function found on all Unices (see Authen::Passphrase::DESCrypt). The first eight bytes of the passphrase are used as a DES key to encrypt the all-bits-zero block through 25 rounds of (12-bit) salted DES, just like the original crypt. Then, if the passphrase is longer than eight bytes, the next eight bytes are used as a DES key to encrypt the all-bits-zero block through 25 rounds of salted DES, using as salt the first 12 bits of the hash of the first section. Then, if the passphrase is longer than sixteen bytes, the next eight bytes are used, with salt consisting of the first 12 bits of the hash of the second section. This repeats until the entire passphrase has been used. The hashes of all the sections are concatenated to form the final hash.</p>
<p>A password hash of this scheme is conventionally represented in ASCII using the base 64 encoding of the underlying DES-based crypt function. The first two characters give the salt for the first section, the next eleven give the hash of the first section, the next eleven give the hash of the second section, and so on. A hash thus encoded is used as a crypt string, on those systems where the bigcrypt algorithm is part of <b>crypt()</b>, but the syntax clashes with that of crypt16. This module does not treat it as a crypt string syntax.</p>
<p>Because the sections of the passphrase are hashed separately, it is possible to manipulate (e.g., crack) a section hash in isolation. See Authen::Passphrase::DESCrypt for handling of a single section.</p>
<p><i>Warning:</i> This is a fatally flawed design, often providing <i>less</i> security than the plain DES scheme alone. Do not use seriously.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Authen::Passphrase::BigCrypt-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the bigcrypt hash algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>salt</b></dt> 
<dd>The salt for the first section, as an integer in the range [0, 4096).</dd> 
<dt><b>salt_base64</b></dt> 
<dd>The salt for the first section, as a string of two base 64 digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt for the first section to be generated randomly. The value given for this attribute must be 12, indicating generation of 12 bits of salt.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of bytes.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The salt for the first section must be given, and either the hash or the passphrase.</p> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt for the first section, as a Perl integer.</dd> 
<dt>$ppr-&gt;salt_base64_2</dt> 
<dd>Returns the salt for the first section, as a string of two base 64 digits.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of base 64 digits. This is the concatenation of the base 64 encodings of the section hashes, rather than a base64 encoding of the combined hash.</dd> 
<dt>$ppr-&gt;sections</dt> 
<dd>Returns a reference to an array of Authen::Passphrase::DESCrypt passphrase recognisers for the sections of the passphrase.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>This method is part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Authen::Passphrase::DESCrypt</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
