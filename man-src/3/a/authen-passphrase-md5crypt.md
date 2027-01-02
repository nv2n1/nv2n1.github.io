---
title: "Authen::Passphrase::MD5Crypt(3)"
name: "authen-passphrase-md5crypt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-md5crypt/"
description: "Authen::Passphrase::MD5Crypt – passphrases using the MD5-based Unix crypt()"
---

<p>Authen::Passphrase::MD5Crypt – passphrases using the MD5-based Unix crypt()</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::MD5Crypt;
        $ppr = Authen::Passphrase::MD5Crypt-&gt;new(
                        salt =&gt; "Vd3f8aG6",
                        hash_base64 =&gt; "GcsdF4YCXb0PM2UmXjIoI1");
        $ppr = Authen::Passphrase::MD5Crypt-&gt;new(
                        salt_random =&gt; 1,
                        passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::MD5Crypt-&gt;from_crypt(
                '$1$Vd3f8aG6$GcsdF4YCXb0PM2UmXjIoI1');
        $ppr = Authen::Passphrase::MD5Crypt-&gt;from_rfc2307(
                '{CRYPT}$1$Vd3f8aG6$GcsdF4YCXb0PM2UmXjIoI1');
        $salt = $ppr-&gt;salt;
        $hash_base64 = $ppr-&gt;hash_base64;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the MD5-based Unix <b>crypt()</b> hash function. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The <b>crypt()</b> function in a modern Unix actually supports several different passphrase schemes. This class is concerned only with one particular scheme, an MD5-based algorithm designed by Poul-Henning Kamp and originally implemented in FreeBSD. To handle the whole range of passphrase schemes supported by the modern <b>crypt()</b>, see the from_crypt constructor and the as_crypt method in Authen::Passphrase.</p>
<p>The MD5-based <b>crypt()</b> scheme uses the whole passphrase, a salt which can in principle be an arbitrary byte string, and the MD5 message digest algorithm. First the passphrase and salt are hashed together, yielding an MD5 message digest. Then a new digest is constructed, hashing together the passphrase, the salt, and the first digest, all in a rather complex form. Then this digest is passed through a thousand iterations of a function which rehashes it together with the passphrase and salt in a manner that varies between rounds. The output of the last of these rounds is the resulting passphrase hash.</p>
<p>In the <b>crypt()</b> function the raw hash output is then represented in ASCII as a 22-character string using a base 64 encoding. The base 64 digits are &quot;<b>.</b>&quot;, &quot;<b>/</b>&quot;, &quot;<b>0</b>&quot; to &quot;<b>9</b>&quot;, &quot;<b>A</b>&quot; to &quot;<b>Z</b>&quot;, &quot;<b>a</b>&quot; to &quot;<b>z</b>&quot; (in ASCII order). Because the base 64 encoding can represent 132 bits in 22 digits, more than the 128 required, the last digit can only take four of the base 64 digit values. An additional complication is that the bytes of the raw algorithm output are permuted in a bizarre order before being represented in base 64.</p>
<p>There is no tradition of handling these passphrase hashes in raw binary form. The textual encoding described above, including the final permutation, is used universally, so this class does not support any binary format.</p>
<p>The complex algorithm was designed to be slow to compute, in order to resist brute force attacks. However, the complexity is fixed, and the operation of Moore's Law has rendered it far less expensive than intended. If efficiency of a brute force attack is a concern, see Authen::Passphrase::BlowfishCrypt.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::MD5Crypt-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the MD5-based <b>crypt()</b> algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>salt</b></dt> 
<dd>The salt, as a raw string. It may be any byte string, but in <b>crypt()</b> usage it is conventionally limited to zero to eight base 64 digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute is ignored. The salt will be a string of eight base 64 digits.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of 22 base 64 digits. This is the final part of what <b>crypt()</b> outputs.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The salt must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::MD5Crypt-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new passphrase recogniser object using the MD5-based <b>crypt()</b> algorithm, from a crypt string. The crypt string must consist of &quot;<b>$1</b><b>$</b>&quot;, the salt, &quot;<b>$</b>&quot;, then 22 base 64 digits giving the hash. The salt may be up to 8 characters long, and cannot contain &quot;<b>$</b>&quot; or any character that cannot appear in a crypt string.</dd> 
<dt>Authen::Passphrase::MD5Crypt-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new passphrase recogniser object using the MD5-based <b>crypt()</b> algorithm, from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, in raw form.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of 22 base 64 digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface. Not every passphrase recogniser of this type can be represented as a crypt string: the crypt format only allows the salt to be up to eight bytes, and it cannot contain any NUL or &quot;<b>$</b>&quot; characters.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::PasswdMD5</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
