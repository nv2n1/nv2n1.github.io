---
title: "Crypt::SysRandom::XS(3)"
name: "crypt-sysrandom-xs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-sysrandom-xs/"
description: "Crypt::SysRandom::XS – Perl interface to system randomness, XS version"
---

<p>Crypt::SysRandom::XS – Perl interface to system randomness, XS version</p> <h2>VERSION</h2>
<p>version 0.011</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::SysRandom::XS 'random_bytes';
 my $random = random_bytes(16);</code></pre><h2>DESCRIPTION</h2>
<p>This module uses whatever C interface is available to procure cryptographically random data from the system.</p> <h2>FUNCTIONS</h2> <h3>random_bytes($count)</h3>
<p>This will fetch a string of $count random bytes containing cryptographically secure random data.</p> <h2>BACKENDS</h2>
<p>At build-time, it will try the following backends in order:</p>
<ul> <li>getrandom <p>This backend is available on Linux, FreeBSD and Solaris</p> </li> <li>arc4random <p>This interface is supported on most BSDs and Mac.</p> </li> <li>BCryptGenRandom <p>This backend is available on Windows (Vista and newer)</p> </li> <li>rdrand64 <p>This is available on &quot;x86_64&quot; architectures using most compilers.</p> </li> <li>rdrand32 <p>This is available on &quot;x86_64&quot; and &quot;x86&quot; architectures using most compilers.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
