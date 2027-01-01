---
title: "Crypt::PBKDF2::Hash::HMACSHA3(3)"
name: "crypt-pbkdf2-hash-hmacsha3"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pbkdf2-hash-hmacsha3/"
description: "Crypt::PBKDF2::Hash::HMACSHA3 – HMAC-SHA3 support for Crypt::PBKDF2 using Digest::SHA"
---

<p>Crypt::PBKDF2::Hash::HMACSHA3 – HMAC-SHA3 support for Crypt::PBKDF2 using Digest::SHA</p> <h2>VERSION</h2>
<p>version 0.261630</p> <h2>DESCRIPTION</h2>
<p>Uses Digest::HMAC and Digest::SHA3 &quot;sha3_256&quot;/&quot;sha3_384&quot;/&quot;sha3_512&quot; to provide the HMAC-ShA3 family of hashes for Crypt::PBKDF2.</p>
<p>This could be done with Crypt::PBKDF2::Hash::DigestHMAC instead, but it seemed nice to have a uniform interface to HMACSHA*.</p> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
