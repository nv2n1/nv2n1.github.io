---
title: "Crypt::SysRandom(3)"
name: "crypt-sysrandom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-sysrandom/"
description: "Crypt::SysRandom – Perl interface to system randomness"
---

<p>Crypt::SysRandom – Perl interface to system randomness</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::SysRandom 'random_bytes';
 my $random = random_bytes(16);</code></pre><h2>DESCRIPTION</h2>
<p>This module uses whatever interface is available to procure cryptographically random data from the system.</p> <h2>FUNCTIONS</h2> <h3>random_bytes($count)</h3>
<p>This will fetch a string of $count random bytes containing cryptographically secure random date.</p> <h2>Backends</h2>
<p>The current backends are tried in order:</p>
<ul> <li>Crypt::SysRandom::XS</li> <li>&quot;RtlGenRandom&quot; using Win32::API</li> <li>&quot;/dev/urandom&quot;</li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
