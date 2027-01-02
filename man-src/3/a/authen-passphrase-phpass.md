---
title: "Authen::Passphrase::PHPass(3)"
name: "authen-passphrase-phpass"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-phpass/"
description: "Authen::Passphrase::PHPass – passphrases using the phpass algorithm"
---

<p>Authen::Passphrase::PHPass – passphrases using the phpass algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::PHPass;
        $ppr = Authen::Passphrase::PHPass-&gt;new(
                cost =&gt; 10, salt =&gt; "NaClNaCl",
                hash_base64 =&gt; "ObRxTm/.EiiYN02xUeAQs/");
        $ppr = Authen::Passphrase::PHPass-&gt;new(
                cost =&gt; 10, salt_random =&gt; 1,
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::PHPass-&gt;from_crypt(
                '$P$8NaClNaClObRxTm/.EiiYN02xUeAQs/');
        $ppr = Authen::Passphrase::PHPass-&gt;from_rfc2307(
                '{CRYPT}$P$8NaClNaClObRxTm/.EiiYN02xUeAQs/');
        $cost = $ppr-&gt;cost;
        $cost_base64 = $ppr-&gt;cost_base64;
        $cost = $ppr-&gt;nrounds_log2;
        $cost_base64 = $ppr-&gt;nrounds_log2_base64;
        $salt = $ppr-&gt;salt;
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the phpass algorithm invented by Solar Designer and described at &lt;http://www.openwall.com/phpass/&gt;. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The phpass algorithm is based on the MD5 message digest algorithm. There is an eight-byte salt, which is conventionally restricted to consist of base 64 digits. There is also a cost parameter that controls the expense of hashing. First the salt and passphrase are concatenated and hashed by MD5. Then, 2^cost times, the hash from the previous stage is concatenated with the passphrase and hashed by MD5. The passphrase hash is the output from the final iteration.</p>
<p>The passphrase hash is represented in ASCII using the crypt format with prefix &quot;<b>$P</b><b>$</b>&quot;. The first character after the format prefix is a base 64 digit giving the cost parameter. The next eight characters are the salt. The salt is followed by 22 base 64 digits giving the hash. The base 64 digits are &quot;<b>.</b>&quot;, &quot;<b>/</b>&quot;, &quot;<b>0</b>&quot; to &quot;<b>9</b>&quot;, &quot;<b>A</b>&quot; to &quot;<b>Z</b>&quot;, &quot;<b>a</b>&quot; to &quot;<b>z</b>&quot; (in ASCII order).</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::PHPass-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the phpass algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>cost</b></dt> 
<dd>Base-two logarithm of the number of hashing rounds to perform.</dd> 
<dt><b>cost_base64</b></dt> 
<dd>Base-two logarithm of the number of hashing rounds to perform, expressed as a single base 64 digit.</dd> 
<dt><b>nrounds_log2</b></dt> 
<dd>Synonym for <b>cost</b>.</dd> 
<dt><b>nrounds_log2_base64</b></dt> 
<dd>Synonym for <b>cost_base64</b>.</dd> 
<dt><b>salt</b></dt> 
<dd>The salt, as an eight-byte string.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute is ignored. The salt will be a string of eight base 64 digits.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a 16-byte string.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of 22 base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The cost and salt must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::PHPass-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new phpass passphrase recogniser object from a crypt string. The crypt string must consist of &quot;<b>$P</b><b>$</b>&quot;, one base 64 character encoding the cost, the salt, then 22 base 64 digits giving the hash. The salt must be exactly 8 characters long, and cannot contain any character that cannot appear in a crypt string.</dd> 
<dt>Authen::Passphrase::PHPass-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new phpass passphrase recogniser object from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;cost</dt> 
<dd>Returns the base-two logarithm of the number of hashing rounds that will be performed.</dd> 
<dt>$ppr-&gt;cost_base64</dt> 
<dd>Returns the base-two logarithm of the number of hashing rounds that will be performed, expressed as a single base 64 digit.</dd> 
<dt>$ppr-&gt;nrounds_log2</dt> 
<dd>Synonym for &quot;cost&quot;.</dd> 
<dt>$ppr-&gt;nrounds_log2_base64</dt> 
<dd>Synonym for &quot;cost_base64&quot;.</dd> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 16 bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of 22 base 64 digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Digest::MD5</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
