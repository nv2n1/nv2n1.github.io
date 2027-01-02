---
title: "Authen::Passphrase::NetscapeMail(3)"
name: "authen-passphrase-netscapemail"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-netscapemail/"
description: "Authen::Passphrase::NetscapeMail – passphrases using Netscape Mail Server's method"
---

<p>Authen::Passphrase::NetscapeMail – passphrases using Netscape Mail Server's method</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::NetscapeMail;
        $ppr = Authen::Passphrase::NetscapeMail-&gt;new(
                salt =&gt; "8fd9d0a03491ce8f99cfbc9ab39f0dd5",
                hash_hex =&gt; "983757d7b519e86d9b5d472aca4eea3a");
        $ppr = Authen::Passphrase::NetscapeMail-&gt;new(
                salt_random =&gt; 1,
                passphrase =&gt; "passphrase");
        $ppr = Authen::Passphrase::NetscapeMail-&gt;from_rfc2307(
                "{NS-MTA-MD5}8fd9d0a03491ce8f99cfbc9ab39f0dd5".
                "983757d7b519e86d9b5d472aca4eea3a");
        $salt = $ppr-&gt;salt;
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the algorithm used by Netscape Mail Server. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The Netscape Mail Server scheme is based on the MD5 digest algorithm. The passphrase and a salt are concatenated, along with some fixed bytes, and this record is hashed through MD5. The output of MD5 is the password hash.</p>
<p>This algorithm is deprecated, and is supported for compatibility only. Prefer the mechanism of Authen::Passphrase::SaltedDigest.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::NetscapeMail-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the Netscape Mail Server algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>salt</b></dt> 
<dd>The salt, as a raw 32-byte string. It may be any 32-byte string, but it is conventionally limited to lowercase hexadecimal digits.</dd> 
<dt><b>salt_random</b></dt> 
<dd>Causes salt to be generated randomly. The value given for this attribute is ignored. The salt will be a string of 32 lowercase hexadecimal digits.</dd> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 16 bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 32 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>The salt must be given, and either the hash or the passphrase.</p> <dl> 
<dt>Authen::Passphrase::NetscapeMail-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new Netscape Mail Server passphrase recogniser object from an RFC 2307 string. The string must consist of &quot;<b>{NS-MTA-MD5}</b>&quot; (case insensitive) followed by the hash in case-insensitive hexadecimal and then the salt. The salt must be exactly 32 characters long, and cannot contain any character that cannot appear in an RFC 2307 string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;salt</dt> 
<dd>Returns the salt value, as a string of 32 bytes.</dd> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 16 bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 32 hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Digest::MD5</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
