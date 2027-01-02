---
title: "Authen::Passphrase::MySQL323(3)"
name: "authen-passphrase-mysql323"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-mysql323/"
description: "Authen::Passphrase::MySQL323 – passphrases using the MySQL v3.23 algorithm"
---

<p>Authen::Passphrase::MySQL323 – passphrases using the MySQL v3.23 algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::MySQL323;
        $ppr = Authen::Passphrase::MySQL323-&gt;new(
                hash_hex =&gt; "2af8a0a82c8f9086");
        $ppr = Authen::Passphrase::MySQL323-&gt;new(
                passphrase =&gt; "passphrase");
        $hash = $ppr-&gt;hash;
        $hash_hex = $ppr-&gt;hash_hex;
        if($ppr-&gt;match($passphrase)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class encapsulates a passphrase hashed using the algorithm used by MySQL from version 3.23. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>The MySQL v3.23 hash scheme is composed entirely of linear operations. It accepts an arbitrarily long passphrase, and ignores all space and tab characters. No salt is used. 62 bits of hash are generated. Each character influences only a minority of the result bits, so similar passphrases of the same length have noticeably similar hashes.</p>
<p>In MySQL the hash is represented as a string of sixteen lowercase hexadecimal digits.</p>
<p><i>Warning:</i> This is not a serious cryptographic algorithm. Do not use for any security purpose.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>Authen::Passphrase::MySQL323-&gt;new(ATTR =&gt; VALUE, ...)</dt> 
<dd>Generates a new passphrase recogniser object using the MySQL v3.23 algorithm. The following attributes may be given:</dd>
</dl> <dl> 
<dt><b>hash</b></dt> 
<dd>The hash, as a string of eight bytes. The first and fifth bytes must have their top bit clear.</dd> 
<dt><b>hash_hex</b></dt> 
<dd>The hash, as a string of 16 hexadecimal digits.</dd> 
<dt><b>passphrase</b></dt> 
<dd>A passphrase that will be accepted.</dd>
</dl> <p>Either the hash or the passphrase must be given.</p> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;hash</dt> 
<dd>Returns the hash value, as a string of eight bytes.</dd> 
<dt>$ppr-&gt;hash_hex</dt> 
<dd>Returns the hash value, as a string of 16 hexadecimal digits.</dd> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
<dd>This method is part of the standard Authen::Passphrase interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase, Crypt::MySQL</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
