---
title: "Authen::SASL::Perl::SCRAM_SHA_512(3)"
name: "authen-sasl-perl-scram_sha_512"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-scram_sha_512/"
description: "Authen::SASL::Perl::SCRAM_SHA_512 – SCRAM-SHA-512 support for Authen::SASL"
---

<p>Authen::SASL::Perl::SCRAM_SHA_512 – SCRAM-SHA-512 support for Authen::SASL</p> <h2>VERSION</h2>
<p>0.04</p> <h2>SYNOPSIS</h2>
<pre><code>   # with Authen::SASL::SCRAM installed
   use Authen::SASL;
   my $client = Authen::SASL-&gt;new(
        username =&gt; 'user',
        password =&gt; 'pass',
        mechanism =&gt; 'SCRAM-SHA-512'
   );
   # authenticates using SCRAM SHA-512 hash</code></pre><h2>BUGS</h2>
<p>Please report bugs via &lt;https://github.com/ehuelsmann/authen-sasl-scram/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::SCRAM, Authen::SCRAM</p> <h2>AUTHOR</h2>
<p>Erik Huelsmann &lt;ehuels@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2023 Erik Huelsmann. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
