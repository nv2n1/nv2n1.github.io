---
title: "Math::Prime::Util::Entropy(3)"
name: "math-prime-util-entropy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-entropy/"
description: "Math::Prime::Util::Entropy – Get a good random seed"
---

<p>Math::Prime::Util::Entropy – Get a good random seed</p> <h2>VERSION</h2>
<p>Version 0.74</p>  <h2>DESCRIPTION</h2>
<p>Provides a single method to get a good seed if possible. This is a streamlined version of Crypt::Random::Seed, with ideas from Bytes::Random::Secure::Tiny.</p> <h3>entropy_bytes</h3>
<p>Takes a number of bytes &quot;n&quot; and returns either undef (no good seed available) or a binary string with good entropy.</p>
<p>We try in order:</p>

<pre>   - the Win32 Crypto API
   - /dev/urandom
   - /dev/random
   - L&lt;Crypt::Random::Seed&gt;
   - L&lt;Crypt::PRNG&gt;
</pre> <h2>SEE ALSO</h2>
<p>Math::Prime::Util Crypt::Random::Seed Bytes::Random::Secure Bytes::Random::Secure::Tiny Crypt::PRNG</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
