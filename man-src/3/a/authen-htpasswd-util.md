---
title: "Authen::Htpasswd::Util(3)"
name: "authen-htpasswd-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-htpasswd-util/"
description: "Authen::Htpasswd::Util – performs encryption of supported .htpasswd formats"
---

<p>Authen::Htpasswd::Util – performs encryption of supported .htpasswd formats</p> <h2>METHODS</h2> <h3>htpasswd_encrypt</h3>
<pre>    htpasswd_encrypt($hash,$password,$hashed_password);
</pre>
<p>Encrypts a cleartext $password given the specified $hash (valid values are &quot;md5&quot;, &quot;sha1&quot;, &quot;crypt&quot;, or &quot;plain&quot;). For &quot;crypt&quot; and &quot;md5&quot; it is sometimes necessary to pass the old encrypted password as $hashed_password to be sure that the new one uses the correct salt. Exported by default.</p> <h3>supported_hashes</h3>
<pre>    my @hashes = Authen::Htpasswd::Util::supported_hashes();
</pre>
<p>Returns an array of hash types available. &quot;crypt&quot; and &quot;plain&quot; are always available. &quot;sha1&quot; is checked by attempting to load it via Digest. &quot;md5&quot; requires Crypt::PasswdMD5.</p> <h2>AUTHOR</h2>
<p>David Kamholz &quot;dkamholz@cpan.org&quot;</p>
<p>Yuval Kogman</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>    Copyright (c) 2005 - 2007 the aforementioned authors.
    
    This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>
