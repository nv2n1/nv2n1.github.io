---
title: "Crypt::Eksblowfish::Bcrypt(3)"
name: "crypt-eksblowfish-bcrypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-eksblowfish-bcrypt/"
description: "Crypt::Eksblowfish::Bcrypt – Blowfish-based Unix crypt() password hash"
---

<p>Crypt::Eksblowfish::Bcrypt – Blowfish-based Unix crypt() password hash</p> <h2>SYNOPSIS</h2>
<pre><code>        use Crypt::Eksblowfish::Bcrypt qw(bcrypt_hash);
        $hash = bcrypt_hash({
                        key_nul =&gt; 1,
                        cost =&gt; 8,
                        salt =&gt; $salt,
                }, $password);
        use Crypt::Eksblowfish::Bcrypt qw(en_base64 de_base64);
        $text = en_base64($octets);
        $octets = de_base64($text);
        use Crypt::Eksblowfish::Bcrypt qw(bcrypt);
        $hashed_password = bcrypt($password, $settings);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Blowfish-based Unix <b>crypt()</b> password hashing algorithm, known as &quot;bcrypt&quot;. This hash uses a variant of Blowfish, known as &quot;Eksblowfish&quot;, modified to have particularly expensive key scheduling. Eksblowfish and bcrypt were devised by Niels Provos and David Mazieres for OpenBSD. The design is described in a paper at &lt;http://www.usenix.org/events/usenix99/provos.html&gt;.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>bcrypt_hash(SETTINGS, PASSWORD)</dt> 
<dd>Hashes PASSWORD according to the supplied SETTINGS, and returns the 23-octet hash. SETTINGS must be a reference to a hash, with these keys:</dd>
</dl> <dl> 
<dt><b>key_nul</b></dt> 
<dd>Truth value: whether to append a NUL to the password before using it as a key. The algorithm as originally devised does not do this, but it was later modified to do it. The version that does append NUL is to be preferred; not doing so is supported only for backward compatibility.</dd> 
<dt><b>cost</b></dt> 
<dd>Non-negative integer controlling the cost of the hash function. The number of operations is proportional to 2^cost.</dd> 
<dt><b>salt</b></dt> 
<dd>Exactly sixteen octets of salt.</dd>
</dl> 
<dl> 
<dt>en_base64(BYTES)</dt> 
<dd>Encodes the octet string textually using the form of base 64 that is conventionally used with bcrypt.</dd> 
<dt>de_base64(TEXT)</dt> 
<dd>Decodes an octet string that was textually encoded using the form of base 64 that is conventionally used with bcrypt.</dd> 
<dt>bcrypt(PASSWORD, SETTINGS)</dt> 
<dd>This is a version of &quot;crypt&quot; (see &quot;crypt&quot; in perlfunc) that implements the bcrypt algorithm. It does not implement any other hashing algorithms, so if others are desired then it necessary to examine the algorithm prefix in SETTINGS and dispatch between more than one version of &quot;crypt&quot;. <p>SETTINGS must be a string which encodes the algorithm parameters, including salt. It must begin with &quot;$2&quot;, optional &quot;a&quot;, &quot;$&quot;, two digits, &quot;$&quot;, and 22 base 64 digits. The rest of the string is ignored. The presence of the optional &quot;a&quot; means that a NUL is to be appended to the password before it is used as a key. The two digits set the cost parameter. The 22 base 64 digits encode the salt. The function will &quot;die&quot; if SETTINGS does not have this format.</p> <p>The PASSWORD is hashed according to the SETTINGS. The value returned is a string which encodes the algorithm parameters and the hash: the parameters are in the same format required in SETTINGS, and the hash is appended in the form of 31 base 64 digits. This result is suitable to be used as a SETTINGS string for input to this function: the hash part of the string is ignored on input.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Crypt::Eksblowfish, &lt;http://www.usenix.org/events/usenix99/provos.html&gt;</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2008, 2009, 2010, 2011 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
