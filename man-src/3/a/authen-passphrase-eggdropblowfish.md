---
title: "Authen::Passphrase::EggdropBlowfish(3)"
name: "authen-passphrase-eggdropblowfish"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-eggdropblowfish/"
description: "Authen::Passphrase::EggdropBlowfish – passphrases using Eggdrop's blowfish.mod"
---

<p>Authen::Passphrase::EggdropBlowfish – passphrases using Eggdrop's blowfish.mod</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::EggdropBlowfish;
        $ppr = Authen::Passphrase::EggdropBlowfish-&gt;new(
                hash_base64 =&gt; "9tpsG/61YqX/");
        $ppr = Authen::Passphrase::EggdropBlowfish-&gt;new(
                passphrase =&gt; "passphrase");
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        if($ppr-&gt;match($passphrase)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the Blowfish-based algorithm used in Eggdrop's blowfish.mod. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>This hash scheme uses no salt, and does not accept a zero-length passphrase. It uses the passphrase as a Blowfish key to encrypt a standard plaintext block. The hash is the ciphertext block. The standard Blowfish key schedule only accepts keys from 8 to 56 bytes long; this algorithm relaxes that requirement and accepts any non-zero length. Up to 72 bytes of passphrase/key are significant; any more are ignored.</p>
<p>In Eggdrop the hash is represented as a &quot;<b>+</b>&quot; followed by twelve base 64 digits. The first six digits encode the second half of the hash, and the last six encode the first half. Within each half the bytes are encoded in reverse order. The base 64 digits are &quot;<b>.</b>&quot;, &quot;<b>/</b>&quot;, &quot;<b>0</b>&quot; to &quot;<b>9</b>&quot;, &quot;<b>a</b>&quot; to &quot;<b>z</b>&quot;, &quot;<b>A</b>&quot; to &quot;<b>Z</b>&quot; (in that order).</p>
<p><i>Warning:</i> The hash is small by modern standards, and the lack of salt is a weakness in this scheme. For a scheme that makes better use of Blowfish see Authen::Passphrase::BlowfishCrypt.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Authen::Passphrase::EggdropBlowfish-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the Eggdrop blowfish.mod algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of eight bytes.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of twelve base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of twelve base 64 digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>This method is part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::Eksblowfish::Uklblowfish</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
