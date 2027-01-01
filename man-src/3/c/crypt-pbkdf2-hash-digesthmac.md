---
title: "Crypt::PBKDF2::Hash::DigestHMAC(3)"
name: "crypt-pbkdf2-hash-digesthmac"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pbkdf2-hash-digesthmac/"
description: "Crypt::PBKDF2::Hash::DigestHMAC – Digest::HMAC hash support for Crypt::PBKDF2."
---

<p>Crypt::PBKDF2::Hash::DigestHMAC – Digest::HMAC hash support for Crypt::PBKDF2.</p> <h2>VERSION</h2>
<p>version 0.261630</p> <h2>DESCRIPTION</h2>
<p>Uses Digest::HMAC to make nearly any Digest-compatible module compatible with Crypt::PBKDF2 by driving it with the standard HMAC algorithm to combine the key and the data.</p> <h2>ATTRIBUTES</h2> <h3>digest_class</h3>
<p>The Digest class to use. Will be passed to &quot;Digest-&gt;new&quot;.</p> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
