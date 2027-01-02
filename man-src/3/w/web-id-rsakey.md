---
title: "Web::ID::RSAKey(3)"
name: "web-id-rsakey"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-rsakey/"
description: "Web::ID::RSAKey – an RSA key"
---

<p>Web::ID::RSAKey – an RSA key</p> <h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Standard Moose-style constructor.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;exponent&quot;</dt> 
<dd>The exponent as a Math::BigInt object.</dd> 
<dt>&quot;modulus&quot;</dt> 
<dd>The modulus as a Math::BigInt object.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>rsa_equal($that)</dt> 
<dd>Returns true iff this key is the same as that key.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Web::ID, Web::ID::Certificate.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
