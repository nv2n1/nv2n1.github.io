---
title: "Authen::Passphrase::MySQL41(3)"
name: "authen-passphrase-mysql41"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-mysql41/"
description: "Authen::Passphrase::MySQL41 – passphrases using the MySQL v4.1 algorithm"
---

<p>Authen::Passphrase::MySQL41 – passphrases using the MySQL v4.1 algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::MySQL41;
        $ppr = Authen::Passphrase::MySQL41-&gt;new(
                hash_hex =&gt; "9CD12C48C4C5DD62914B".
                            "3FABB93131746E9E9115");
        $ppr = Authen::Passphrase::MySQL41-&gt;new(
                passphrase =&gt; "passphrase");
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the algorithm used by MySQL from version 4.1. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The MySQL v4.1 hash scheme is based on the SHA-1 digest algorithm. The passphrase is first hashed using SHA-1, then the output of that stage is hashed using SHA-1 again. The final hash is the output of the second SHA-1. No salt is used.</p>
<p>In MySQL the hash is represented as a &quot;<b>*</b>&quot; followed by 40 uppercase hexadecimal digits.</p>
<p>The lack of salt is a weakness in this scheme. Salted SHA-1 is a better scheme; see Authen::Passphrase::SaltedDigest.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Authen::Passphrase::MySQL41-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the MySQL v4.1 algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of 20 bytes.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 40 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of 20 bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 40 uppercase hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>This method is part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Digest::SHA</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
