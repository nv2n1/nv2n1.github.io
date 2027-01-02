---
title: "Math::Prime::Util::RandomPrimes(3)"
name: "math-prime-util-randomprimes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-randomprimes/"
description: "Math::Prime::Util::RandomPrimes – Generate random primes"
---

<p>Math::Prime::Util::RandomPrimes – Generate random primes</p> <h2>VERSION</h2>
<p>Version 0.74</p>  <h2>DESCRIPTION</h2>
<p>Routines to generate random primes, including constructing proven primes.</p> <h2>RANDOM PRIME FUNCTIONS</h2> <h3>random_prime</h3>
<p>Generate a random prime between &quot;low&quot; and &quot;high&quot;. If given one argument, &quot;low&quot; will be 2.</p> <h3>random_ndigit_prime</h3>
<p>Generate a random prime with &quot;n&quot; digits. &quot;n&quot; must be at least 1.</p> <h3>random_nbit_prime</h3>
<p>Generate a random prime with &quot;n&quot; bits. &quot;n&quot; must be at least 2.</p> <h3>random_maurer_prime</h3>
<p>Construct a random provable prime of &quot;n&quot; bits using Maurer's FastPrime algorithm. &quot;n&quot; must be at least 2.</p> <h3>random_maurer_prime_with_cert</h3>
<p>Construct a random provable prime of &quot;n&quot; bits using Maurer's FastPrime algorithm. &quot;n&quot; must be at least 2. Returns a list of two items: the prime and the certificate.</p> <h3>random_shawe_taylor_prime</h3>
<p>Construct a random provable prime of &quot;n&quot; bits using Shawe-Taylor's algorithm. &quot;n&quot; must be at least 2. The implementation is from FIPS 186-4 and uses SHA-256 with 512 bits of randomness.</p> <h3>random_shawe_taylor_prime_with_cert</h3>
<p>Construct a random provable prime of &quot;n&quot; bits using Shawe-Taylor's algorithm. &quot;n&quot; must be at least 2. Returns a list of two items: the prime and the certificate.</p> <h3>random_safe_prime</h3>
<p>Construct a random safe prime of &quot;n&quot; bits. &quot;n&quot; must be at least 3.</p> <h3>random_strong_prime</h3>
<p>Construct a random strong prime of &quot;n&quot; bits. &quot;n&quot; must be at least 128.</p> <h3>random_proven_prime</h3>
<p>Generate or construct a random provable prime of &quot;n&quot; bits. &quot;n&quot; must be at least 2.</p> <h3>random_proven_prime_with_cert</h3>
<p>Generate or construct a random provable prime of &quot;n&quot; bits. &quot;n&quot; must be at least 2. Returns a list of two items: the prime and the certificate.</p> <h2>SEE ALSO</h2>
<p>Math::Prime::Util</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
