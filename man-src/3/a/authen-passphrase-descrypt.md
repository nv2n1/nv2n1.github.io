---
title: "Authen::Passphrase::DESCrypt(3)"
name: "authen-passphrase-descrypt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-descrypt/"
description: "Authen::Passphrase::DESCrypt – passphrases using the DES-based Unix crypt()"
---

<p>Authen::Passphrase::DESCrypt – passphrases using the DES-based Unix crypt()</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::DESCrypt;
        $ppr = Authen::Passphrase::DESCrypt-&gt;new(
                        salt_base64 =&gt; "my",
                        hash_base64 =&gt; "TYK.j.88/9s");
        $ppr = Authen::Passphrase::DESCrypt-&gt;new(
                        salt_random =&gt; 12,
                        passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::DESCrypt
                -&gt;from_crypt('myTYK.j.88/9s');
        $ppr = Authen::Passphrase::DESCrypt-&gt;new(
                        fold =&gt; 1,
                        initial =&gt; "xyzzy!!!",
                        nrounds =&gt; 500,
                        salt_base64 =&gt; "quux",
                        hash_base64 =&gt; "QCKcHlgVsRY");
        $fold = $ppr-&gt;fold;
        $initial = $ppr-&gt;initial;
        $initial_base64 = $ppr-&gt;initial_base64;
        $nrounds = $ppr-&gt;nrounds;
        $nrounds_base64 = $ppr-&gt;nrounds_base64_4;
        $salt = $ppr-&gt;salt;
        $salt_base64 = $ppr-&gt;salt_base64_2;
        $salt_base64 = $ppr-&gt;salt_base64_4;
        $hash = $ppr-&gt;hash;
        $hash_base64 = $ppr-&gt;hash_base64;
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using some form of the DES-based Unix <b>crypt()</b> hash function. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The <b>crypt()</b> function in a modern Unix actually supports several different passphrase schemes. That is not what this class is about. This class is concerned only with one family of schemes, variants of the DES-based scheme that <b>crypt()</b> originally implemented, which confusingly is usually referred to merely as &quot;<b>crypt()</b>&quot;. To handle the whole range of passphrase schemes supported by the modern <b>crypt()</b>, see the from_crypt constructor and the as_crypt method in Authen::Passphrase.</p>
<p><i>Warning:</i> this password scheme is weak by modern standards, and in any case does not support a large password space. Cracking <b>crypt()</b>ed passwords has been a routine activity since the early 1990s. This scheme is supported for compatibility reasons only, and should not be used except when compatibility is required. Do not use this in the design of any new system or for new passwords in any system that supports better passphrase schemes.</p> <h3>The traditional DES-based Unix <b>crypt()</b> password scheme</h3>
<p>The traditional Unix <b>crypt()</b> password scheme is based on the DES block encryption algorithm. Using the password as a 56-bit key, it passes a 64-bit data block, initialised to zero, through the encryption function 25 times, and the hash is the 64-bit output of this process. A 12-bit salt is used to tweak the encryption algorithm.</p>
<p>The 56-bit key is extracted from the password in a very poor way. Only the first eight bytes of the password are used, and any remainder is ignored. This makes it impossible to use a passphrase, rather than a password, hence the terminology in this section. Of the eight bytes used, the top bit is also ignored; this function hails from the days of pure ASCII.</p>
<p>A password hash of this scheme is conventionally represented in ASCII as a 13-character string using a base 64 encoding. The base 64 digits are &quot;<b>.</b>&quot;, &quot;<b>/</b>&quot;, &quot;<b>0</b>&quot; to &quot;<b>9</b>&quot;, &quot;<b>A</b>&quot; to &quot;<b>Z</b>&quot;, &quot;<b>a</b>&quot; to &quot;<b>z</b>&quot; (in ASCII order). The first two characters give the 12-bit salt. The remaining eleven characters give the 64-bit hash. Because the base 64 encoding can represent 66 bits in eleven digits, more than the 64 required, the last character of the string can only take sixteen of the base 64 digit values.</p> <h3>Variant DES-based Unix <b>crypt()</b> passphrase schemes</h3>
<p>To make password cracking more difficult, historically some Unix sites modified the <b>crypt()</b> function to be incompatible with the standard one. This was easily achieved by initialising the data block to something other than the standard all-bits-zero. Another variation used was to increase the number of encryption rounds, which makes cracking take longer in addition to being non-standard. Password hashes on such a system looked normal but were not interoperable with standard <b>crypt()</b> implementations. To interpret them properly it is necessary to know the modified parameters.</p>
<p>BSDi standardised an extended DES-based scheme. The salt is extended to 24 bits, and the number of encryption rounds is variable. Passphrases longer than 8 characters are handled by an additional step that folds (hashes) them down to 8 characters, rather than just throwing away the characters after the eighth. Passphrase hashes in this scheme are conventionally represented in ASCII as a &quot;<b>_</b>&quot; followed by 19 characters of base 64. The first four base 64 digits give the number of encryption rounds, the next four give the salt, and the remaining eleven give the hash.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::DESCrypt-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the generalised DES-based <b>crypt()</b> algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>fold</b></dt> 
<dd>Truth value indicating whether the BSDi passphrase folding scheme should be used for long passphrases. Default false, for compatibility with the original DES-based scheme.</dd> 
<dt><b>initial</b></dt> 
<dd>The initial data block to encrypt, as a string of exactly eight bytes. Default all bits zero, for compatibility with the original DES-based scheme.</dd> 
<dt><b>initial_base64</b></dt> 
<dd>The initial data block to encrypt, as a string of eleven base 64 digits.</dd> 
<dt><b>nrounds</b></dt> 
<dd>The number of encryption rounds to use, as a Perl integer. Default 25, for compatibility with the original DES-based scheme.</dd> 
<dt><b>nrounds_base64</b></dt> 
<dd>The number of encryption rounds to use, as a string of four base 64 digits.</dd> 
<dt><b>salt</b></dt> 
<dd>The salt, as an integer in the range [0, 16777216).</dd> 
<dt><b>salt_base64</b></dt> 
<dd>The salt, as a string of two or four base 64 digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute must be either 12 or 24, giving the number of bits of salt to generate.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash (output of encryption), as a string of exactly eight bytes.</dd> 
<dt><b>hash_base64</b></dt> 
<dd>The hash, as a string of eleven base 64 digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The salt must be given, and either the hash or the passphrase. The other parameters default to those used in the original DES-based <b>crypt()</b>.</p> <dl> 
<dt>Authen::Passphrase::DESCrypt-&gt;from_crypt(PASSWD)</dt> 
<dd>Generates a new passphrase recogniser object using the DES-based <b>crypt()</b> algorithm, from a crypt string. Two forms of crypt string are supported. <p>The first form of crypt string must consist of 13 base 64 digits. The first two give the salt, and the next eleven give the hash. Long passphrases are not folded, the initial block is all bits zero, and 25 encryption rounds are performed.</p> <p>The second form of crypt string must consist of an &quot;<b>_</b>&quot; followed by 19 base 64 digits. The first four give the number of encryption rounds, the next four give the salt, and the next eleven give the hash. Long passphrases are folded, and the initial block is all bits zero.</p> </dd> 
<dt>Authen::Passphrase::DESCrypt-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new passphrase recogniser object using the DES-based <b>crypt()</b> algorithm, from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;fold</dt> 
<dd>Returns a truth value indicating whether passphrase folding is used.</dd> 
<dt>$ppr-&gt;initial</dt> 
<dd>Returns the initial block, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;initial_base64</dt> 
<dd>Returns the initial block, as a string of eleven base 64 digits.</dd> 
<dt>$ppr-&gt;nrounds</dt> 
<dd>Returns the number of encryption rounds, as a Perl integer.</dd> 
<dt>$ppr-&gt;nrounds_base64_4</dt> 
<dd>Returns the number of encryption rounds, as a string of four base 64 digits.</dd> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt, as a Perl integer.</dd> 
<dt>$ppr-&gt;salt_base64_2</dt> 
<dd>Returns the salt, as a string of two base 64 digits. &quot;die&quot;s if it doesn't fit into two digits.</dd> 
<dt>$ppr-&gt;salt_base64_4</dt> 
<dd>Returns the salt, as a string of four base 64 digits.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;hash_base64</dt> 
<dd>Returns the hash value, as a string of eleven base 64 digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::UnixCrypt_XS</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
