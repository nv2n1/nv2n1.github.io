---
title: "Authen::Passphrase::BlowfishCrypt(3)"
name: "authen-passphrase-blowfishcrypt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-blowfishcrypt/"
description: "Authen::Passphrase::BlowfishCrypt – passphrases using the Blowfish-based Unix crypt()"
---

<p>Authen::Passphrase::BlowfishCrypt – passphrases using the Blowfish-based Unix crypt()</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::BlowfishCrypt;
        $ppr = Authen::Passphrase::BlowfishCrypt-&gt;new(
                cost =&gt; 14,
                salt =&gt; "sodium__chloride",
                hash_base64 =&gt; "BPZijhMHLvPeNMHd6XwZyNamOXVBTPi");
        $ppr = Authen::Passphrase::BlowfishCrypt-&gt;new(
                cost =&gt; 14, salt_random =&gt; 1,
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::BlowfishCrypt-&gt;from_crypt(
                '$2a$08$a07iYVTrVz7hYEvtakjiXOB'.
                'PZijhMHLvPeNMHd6XwZyNamOXVBTPi');
        $ppr = Authen::Passphrase::BlowfishCrypt-&gt;from_rfc2307(
                '{CRYPT}$2a$08$a07iYVTrVz7hYEvtakjiXOB'.
                'PZijhMHLvPeNMHd6XwZyNamOXVBTPi');
        $key_nul = $ppr-&gt;key_nul;
        $cost = $ppr-&gt;cost;
        $cost = $ppr-&gt;keying_nrounds_log2;
        $salt = $ppr-&gt;salt;
        $salt_base64 = $ppr-&gt;salt_base64;
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the Blowfish-based Unix <b>crypt()</b> hash function, known as &quot;bcrypt&quot;. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The <b>crypt()</b> function in a modern Unix actually supports several different passphrase schemes. This class is concerned only with one particular scheme, a Blowfish-based algorithm designed by Niels Provos and David Mazieres for OpenBSD. To handle the whole range of passphrase schemes supported by the modern <b>crypt()</b>, see the from_crypt constructor and the as_crypt method in Authen::Passphrase.</p>
<p>The Blowfish-based <b>crypt()</b> scheme uses a variant of Blowfish called &quot;Eksblowfish&quot;, for &quot;expensive key schedule Blowfish&quot;. It has the cryptographic strength of Blowfish, and a very slow key setup phase to resist brute-force attacks. There is a &quot;cost&quot; parameter to the scheme: the length of key setup is proportional to 2^cost. There is a 128-bit salt. Up to 72 characters of the passphrase will be used; any more will be ignored.</p>
<p>The cost, salt, and passphrase are all used to (very slowly) key Eksblowfish. Once key setup is done, the string &quot;OrpheanBeholderScryDoubt&quot; (three Blowfish blocks long) is encrypted 64 times in ECB mode. The final byte of the ciphertext is then dropped, yielding a 23-byte hash.</p>
<p>In the <b>crypt()</b> function the salt and hash are represented in ASCII using a base 64 encoding. The base 64 digits are &quot;<b>.</b>&quot;, &quot;<b>/</b>&quot;, &quot;<b>A</b>&quot; to &quot;<b>Z</b>&quot;, &quot;<b>a</b>&quot; to &quot;<b>z</b>&quot;, &quot;<b>0</b>&quot; to &quot;<b>9</b>&quot; (in that order). The 16-byte salt is represented as 22 base 64 digits, and the 23-byte hash as 31 base 64 digits.</p>
<p>This algorithm is intended for situations where the efficiency of a brute force attack is a concern. It is suitable for use in new applications where this requirement exists. If that is not a concern, and it suffices to merely make brute force the most efficient attack, see Authen::Passphrase::SaltedDigest for more efficient hash algorithms.</p>
<p>Choice of the cost parameter is critical, due to the need to trade off expense of brute-force attack against speed of legitimate passphrase verification. A traditional target is that verification should take about one second on widely-available hardware. (Algorithms that are concerned about brute force speed but lack a cost parameter have often aimed for this, with respect to hardware available at the time of the algorithm's introduction.) As of 2011, this is achieved with a cost parameter around 14.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::BlowfishCrypt-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the Blowfish-based <b>crypt()</b> algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>key_nul</b></dt> 
<dd>Truth value indicating whether to append a NUL to the passphrase before using it as a key. The algorithm as originally devised does not do this, but it was later modified to do it. The version that does append NUL is to be preferred. Default true.</dd> 
<dt><b>cost</b></dt> 
<dd>Base-two logarithm of the number of keying rounds to perform.</dd> 
<dt><b>keying_nrounds_log2</b></dt> 
<dd>Synonym for <b>cost</b>.</dd> 
<dt><b>salt</b></dt> 
<dd>The salt, as a 16-byte string.</dd> 
<dt><b>salt_base64</b></dt> 
<dd>The salt, as a string of 22 base 64 digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute is ignored.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a 23-byte string.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of 31 base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The cost and salt must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::BlowfishCrypt-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new passphrase recogniser object using the Blowfish-based <b>crypt()</b> algorithm, from a crypt string. The crypt string must start with &quot;<b>$2</b><b>$</b>&quot; for the version that does not append NUL to the key, or &quot;<b></b><b>$2a</b><b>$</b>&quot; for the version that does. The next two characters must be decimal digits giving the cost parameter. This must be followed by &quot;<b>$</b>&quot;, 22 base 64 digits giving the salt, and finally 31 base 64 digits giving the hash.</dd> 
<dt>Authen::Passphrase::BlowfishCrypt-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new passphrase recogniser object using the Blowfish-based <b>crypt()</b> algorithm, from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;key_nul</dt> 
<dd>Returns a truth value indicating whether a NUL will be appended to the passphrase before using it as a key.</dd> 
<dt>$ppr-&gt;cost</dt> 
<dd>Returns the base-two logarithm of the number of keying rounds that will be performed.</dd> 
<dt>$ppr-&gt;keying_nrounds_log2</dt> 
<dd>Synonym for &quot;cost&quot;.</dd> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, as a string of sixteen bytes.</dd> 
<dt>$ppr-&gt;salt_base64</dt> 
<dd>Returns the salt, as a string of 22 base 64 digits.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 23 bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of 31 base 64 digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::Eksblowfish::Bcrypt</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
