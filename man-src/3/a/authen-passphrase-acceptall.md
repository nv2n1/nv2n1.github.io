---
title: "Authen::Passphrase::AcceptAll(3)"
name: "authen-passphrase-acceptall"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-acceptall/"
description: "Authen::Passphrase::AcceptAll – accept any passphrase"
---

<p>Authen::Passphrase::AcceptAll – accept any passphrase</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::AcceptAll;
        $ppr = Authen::Passphrase::AcceptAll-&gt;new;
        $ppr = Authen::Passphrase::AcceptAll
                -&gt;from_crypt("");
        $ppr = Authen::Passphrase::AcceptAll
                -&gt;from_rfc2307("{CRYPT}");
        if($ppr-&gt;match($passphrase)) { ...
        $passphrase = $ppr-&gt;passphrase;
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class is a passphrase recogniser that accepts any passphrase whatsoever. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>This type of passphrase recogniser is obviously of no use at all in controlling access to any resource. Its use is to permit a resource to be public in a system that expects some type of passphrase access control.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::AcceptAll-&gt;new</dt> 
<dd>Returns an accept-all passphrase recogniser object. The same object is returned from each call.</dd> 
<dt>Authen::Passphrase::AcceptAll-&gt;from_crypt(&quot;&quot;)</dt> 
<dd>Returns an accept-all passphrase recogniser object. The same object is returned from each call. The argument must be the empty string.</dd> 
<dt>Authen::Passphrase::AcceptAll-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new accept-all passphrase recogniser object from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;passphrase</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface. The &quot;match&quot; method always returns true, and the &quot;passphrase&quot; method returns the empty string (the shortest of the infinite number of correct passphrases).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
