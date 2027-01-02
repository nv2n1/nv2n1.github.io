---
title: "Authen::Passphrase::SaltedDigest(3)"
name: "authen-passphrase-salteddigest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-salteddigest/"
description: "Authen::Passphrase::SaltedDigest – passphrases using the generic salted digest algorithm"
---

<p>Authen::Passphrase::SaltedDigest – passphrases using the generic salted digest algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::SaltedDigest;
        $ppr = Authen::Passphrase::SaltedDigest-&gt;new(
                algorithm =&gt; "SHA-1",
                salt_hex =&gt; "a9f524b1e819e96d8cc7".
                            "a04d5471e8b10c84e596",
                hash_hex =&gt; "8270d9d1a345d3806ab2".
                            "3b0385702e10f1acc943");
        $ppr = Authen::Passphrase::SaltedDigest-&gt;new(
                algorithm =&gt; "SHA-1", salt_random =&gt; 20,
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::SaltedDigest-&gt;from_rfc2307(
                "{SSHA}gnDZ0aNF04BqsjsDhXAuEPGsy".
                "UOp9SSx6BnpbYzHoE1UceixDITllg==");
        $algorithm = $ppr-&gt;algorithm;
        $salt = $ppr-&gt;salt;
        $salt_hex = $ppr-&gt;salt_hex;
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using a generic digest-algorithm-based scheme. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The salt is an arbitrary string of bytes. It is appended to passphrase, and the combined string is passed through a specified message digest algorithm. The output of the message digest algorithm is the passphrase hash.</p>
<p>The strength depends entirely on the choice of digest algorithm, so choose according to the level of security required. SHA-1 is suitable for most applications, but recent work has revealed weaknesses in the basic structure of MD5, SHA-1, SHA-256, and all similar digest algorithms. A new generation of digest algorithms emerged in 2008, centred around NIST's competition to design SHA-3. Once these algorithms have been subjected to sufficient cryptanalysis, the survivors will be preferred over SHA-1 and its generation.</p>
<p>Digest algorithms are generally designed to be as efficient to compute as possible for their level of cryptographic strength. An unbroken digest algorithm makes brute force the most efficient way to attack it, but makes no effort to resist a brute force attack. This is a concern in some passphrase-using applications.</p>
<p>The use of this kind of passphrase scheme is generally recommended for new systems. Choice of digest algorithm is important: SHA-1 is suitable for most applications. If efficiency of brute force attack is a concern, see Authen::Passphrase::BlowfishCrypt for an algorithm designed to be expensive to compute.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::SaltedDigest-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the generic salted digest algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>algorithm</b></dt> 
<dd>Specifies the algorithm to use. If it is a reference to a blessed object, it must be possible to call the &quot;new&quot; method on that object to generate a digest context object. <p>If it is a string containing the subsequence &quot;::&quot; then it specifies a module to use. A plain package name in bareword syntax, optionally preceded by &quot;::&quot; (so that top-level packages can be recognised as such), is taken as a class name, on which the &quot;new&quot; method will be called to generate a digest context object. The package name may optionally be followed by &quot;-&quot; to cause automatic loading of the module, and the &quot;-&quot; (if present) may optionally be followed by a version number that will be checked against. For example, &quot;Digest::MD5-1.99_53&quot; would load the Digest::MD5 module and check that it is at least version 1.99_53 (which is the first version that can be used by this module).</p> <p>A string not containing &quot;::&quot; and which is understood by Digest-&gt;new will be passed to that function to generate a digest context object.</p> <p>Any other type of algorithm specifier has undefined behaviour.</p> <p>The digest context objects must support at least the standard &quot;add&quot; and &quot;digest&quot; methods.</p> </dd> 
<dt><b>salt</b></dt> 
<dd>The salt, as a raw string of bytes. Defaults to the empty string, yielding an unsalted scheme.</dd> 
<dt><b>salt_hex</b></dt> 
<dd>The salt, as a string of hexadecimal digits. Defaults to the empty string, yielding an unsalted scheme.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute must be a non-negative integer, giving the number of bytes of salt to generate. (The same length as the hash is recommended.)</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The digest algorithm must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::SaltedDigest-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a salted-digest passphrase recogniser from the supplied RFC2307 encoding. The scheme identifier gives the digest algorithm and controls whether salt is permitted. It is followed by a base 64 string, using standard MIME base 64, which encodes the concatenation of the hash and salt. <p>The scheme identifiers accepted are &quot;<b>{MD4}</b>&quot; (unsalted MD4), &quot;<b>{MD5}</b>&quot; (unsalted MD5), &quot;<b>{RMD160}</b>&quot; (unsalted RIPEMD-160), &quot;<b>{SHA}</b>&quot; (unsalted SHA-1), &quot;<b>{SMD5}</b>&quot; (salted MD5), and &quot;<b>{SSHA}</b>&quot; (salted SHA-1). All scheme identifiers are recognised case-insensitively.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;algorithm</dt> 
<dd>Returns the digest algorithm, in the same form as supplied to the constructor.</dd> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, in raw form.</dd> 
<dt>$ppr-&gt;salt_hex</dt> 
<dd>Returns the salt, as a string of hexadecimal digits.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, in raw form.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface. Only passphrase recognisers using certain well-known digest algorithms can be represented in RFC 2307 form.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::SaltedHash</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
