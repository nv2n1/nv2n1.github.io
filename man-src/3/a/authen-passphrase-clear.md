---
title: "Authen::Passphrase::Clear(3)"
name: "authen-passphrase-clear"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-clear/"
description: "Authen::Passphrase::Clear – cleartext passphrases"
---

<p>Authen::Passphrase::Clear – cleartext passphrases</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::Clear;
        $ppr = Authen::Passphrase::Clear-&gt;new("passphrase");
        if($ppr-&gt;match($passphrase)) { ...
        $passphrase = $ppr-&gt;passphrase;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class is a passphrase recogniser that accepts some particular passphrase which it knows. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p><i>Warning:</i> Storing a passphrase in cleartext, as this class does, is a very bad idea. It means that anyone who sees the passphrase file immediately knows all the passphrases. Do not use this unless you really know what you're doing.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::Clear-&gt;new(PASSPHRASE)</dt> 
<dd>Returns a passphrase recogniser object that stores the specified passphrase in cleartext and accepts only that passphrase.</dd> 
<dt>Authen::Passphrase::Clear-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a cleartext passphrase recogniser from the supplied RFC2307 encoding. The string must consist of &quot;<b>{CLEARTEXT}</b>&quot; (case insensitive) followed by the passphrase.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;passphrase</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface. The &quot;passphrase&quot; method trivially works.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
