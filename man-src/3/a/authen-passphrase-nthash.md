---
title: "Authen::Passphrase::NTHash(3)"
name: "authen-passphrase-nthash"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-nthash/"
description: "Authen::Passphrase::NTHash – passphrases using the NT-Hash algorithm"
---

<p>Authen::Passphrase::NTHash – passphrases using the NT-Hash algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::NTHash;
        $ppr = Authen::Passphrase::NTHash-&gt;new(
                hash_hex =&gt; "7f8fe03093cc84b267b109625f6bbf4b");
        $ppr = Authen::Passphrase::NTHash-&gt;new(
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::NTHash-&gt;from_crypt(
                '$3$$7f8fe03093cc84b267b109625f6bbf4b');
        $ppr = Authen::Passphrase::NTHash-&gt;from_rfc2307(
                '{MSNT}7f8fe03093cc84b267b109625f6bbf4b');
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the NT-Hash function. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The NT-Hash scheme is based on the MD4 digest algorithm. Up to 128 characters of passphrase (characters beyond the 128th are ignored) are represented in Unicode, and hashed using MD4. No salt is used.</p>
<p><i>Warning:</i> MD4 is a weak hash algorithm by current standards, and the lack of salt is a design flaw in this scheme. Use this for compatibility only, not by choice.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::NTHash-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the NT-Hash algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 16 bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 32 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <dl> 
<dt>Authen::Passphrase::NTHash-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new NT-Hash passphrase recogniser object from a crypt string. Two forms are accepted. In the first form, the he crypt string must consist of &quot;<b>$3</b><b>$$</b>&quot; (note the extra &quot;<b>$</b>&quot;) followed by the hash in lowercase hexadecimal. In the second form, the he crypt string must consist of &quot;<b></b><b>$NT</b><b>$</b>&quot; followed by the hash in lowercase hexadecimal.</dd> 
<dt>Authen::Passphrase::NTHash-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new NT-Hash passphrase recogniser object from an RFC 2307 string. Two forms are accepted. In the first form, the string must consist of &quot;<b>{MSNT}</b>&quot; followed by the hash in hexadecimal; case is ignored. In the second form, the string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 16 bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 32 hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Digest::MD4</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
