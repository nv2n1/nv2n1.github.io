---
title: "Authen::Passphrase::RejectAll(3)"
name: "authen-passphrase-rejectall"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-passphrase-rejectall/"
description: "Authen::Passphrase::RejectAll – reject all passphrases"
---

<p>Authen::Passphrase::RejectAll – reject all passphrases</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::Passphrase::RejectAll;
        $ppr = Authen::Passphrase::RejectAll-&gt;new;
        $ppr = Authen::Passphrase::RejectAll
                -&gt;from_crypt("*");
        $ppr = Authen::Passphrase::RejectAll
                -&gt;from_rfc2307("{CRYPT}*");
        if($ppr-&gt;match($passphrase)) { ...
        $passwd = $ppr-&gt;as_crypt;
        $userPassword = $ppr-&gt;as_rfc2307;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class is a passphrase recogniser that accepts no passphrase whatsoever. This is a subclass of Authen::Passphrase, and this document assumes that the reader is familiar with the documentation for that class.</p>
<p>This type of passphrase recogniser is obviously of no use at all in controlling access to any resource. Its use is to permit a resource to be completely inaccessible in a system that expects some type of passphrase access control.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>Authen::Passphrase::RejectAll-&gt;new</dt> 
<dd>Returns a reject-all passphrase recogniser object. The same object is returned from each call.</dd> 
<dt>Authen::Passphrase::RejectAll-&gt;from_crypt(PASSWD)</dt> 
<dd>Returns a reject-all passphrase recogniser object. The same object is returned from each call. The argument, a crypt string, must be between one and twelve (inclusive) characters long and must not start with &quot;<b>$</b>&quot;.</dd> 
<dt>Authen::Passphrase::RejectAll-&gt;from_rfc2307(USERPASSWORD)</dt> 
<dd>Generates a new reject-all passphrase recogniser object from an RFC 2307 string. The string must consist of &quot;<b>{CRYPT}</b>&quot; (case insensitive) followed by an acceptable crypt string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ppr-&gt;match(PASSPHRASE)</dt> 
 
<dt>$ppr-&gt;as_crypt</dt> 
 
<dt>$ppr-&gt;as_rfc2307</dt> 
<dd>These methods are part of the standard Authen::Passphrase interface. The &quot;match&quot; method always returns false.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::Passphrase</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2012 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
