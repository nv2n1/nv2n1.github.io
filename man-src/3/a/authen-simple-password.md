---
title: "Authen::Simple::Password(3)"
name: "authen-simple-password"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-simple-password/"
description: "Authen::Simple::Password – Simple password checking"
---

<p>Authen::Simple::Password – Simple password checking</p> <h2>SYNOPSIS</h2>
<pre><code>    if ( Authen::Simple::Password-&gt;check( $password, $encrypted ) ) {
        # OK
    }</code></pre><h2>DESCRIPTION</h2>
<p>Provides a simple way to verify passwords.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>check( $password, $encrypted ) <p>Returns true on success and false on failure.</p> </dd>
</dl> <h2>SUPPORTED PASSWORD FORMATS</h2>
<ul> <li>Plain <p>Plaintext</p> </li> <li>Crypt <p><b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p> </li> <li>Crypt Modular</li>
</ul> <ul> <li>$1$ <p>MD5-based password algorithm</p> </li> <li>$apr$ <p>MD5-based password algorithm, Apache variant</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>LDAP</dd>
</dl> <ul> <li>{CLEARTEXT} <p>Plaintext.</p> </li> <li>{CRYPT} <p>Uses <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p> </li> <li>{MD5} <p>MD5 algorithm</p> </li> <li>{SMD5} <p>Seeded MD5 algorithm</p> </li> <li>{SHA} <p>SHA-1 algorithm</p> </li> <li>{SSHA} <p>Seeded SHA-1 algorithm</p> </li>
</ul> 
<ul> <li>MD5 algorithm <p>Encoded as binary, Base64 or hexadecimal.</p> </li> <li>SHA-1 algorithm <p>Encoded as binary, Base64 or hexadecimal.</p> </li> <li>SHA-2 256 algorithm <p>Encoded as binary, Base64 or hexadecimal.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Authen::Simple</p>
<p><b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
