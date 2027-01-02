---
title: "Math::Prime::Util::ChaCha(3)"
name: "math-prime-util-chacha"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-chacha/"
description: "Math::Prime::Util::ChaCha – Pure Perl ChaCha20 CSPRNG"
---

<p>Math::Prime::Util::ChaCha – Pure Perl ChaCha20 CSPRNG</p> <h2>VERSION</h2>
<p>Version 0.74</p>  <h2>DESCRIPTION</h2>
<p>A pure Perl implementation of ChaCha20 with a CSPRNG interface.</p> <h2>FUNCTIONS</h2> <h3>csrand</h3>
<p>Takes a binary string as input and seeds the internal CSPRNG.</p> <h3>srand</h3>
<p>A method for sieving the CSPRNG with a small value. This will not be secure but can be useful for simulations and emulating the system &quot;srand&quot;.</p>
<p>With no argument, chooses a random number, seeds and returns the number. With a single integer argument, seeds and returns the number.</p> <h3>irand</h3>
<p>Returns a random 32-bit integer.</p> <h3>irand64</h3>
<p>Returns a random 64-bit integer.</p> <h3>random_bytes</h3>
<p>Takes an unsigned number &quot;n&quot; as input and returns that many random bytes as a single binary string.</p> <h3></h3> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Daniel J. Bernstein wrote the ChaCha family of stream ciphers in 2008 as an update to the popular Salsa20 cipher from 2005.</p>
<p>RFC7539: &quot;ChaCha20 and Poly1305 for IETF Protocols&quot; was used to create both the C and Perl implementations. Test vectors from that document are used here as well.</p>
<p>For final optimizations I got ideas from Christopher Madsen's Crypt::Salsa20 for how to best work around some of Perl's aggressive dynamic typing. Our core is still about 20% slower than Salsa20.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
