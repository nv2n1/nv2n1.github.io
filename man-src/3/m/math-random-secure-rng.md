---
title: "Math::Random::Secure::RNG(3)"
name: "math-random-secure-rng"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-secure-rng/"
description: "Math::Random::Secure::RNG – The underlying PRNG, as an object."
---

<p>Math::Random::Secure::RNG – The underlying PRNG, as an object.</p> <h2>VERSION</h2>
<p>version 0.080001</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::Random::Secure::RNG;
 my $rng = Math::Random::Secure::RNG-&gt;new();
 my $int = $rng-&gt;irand();</code></pre><h2>DESCRIPTION</h2>
<p>This represents a random number generator, as an object.</p>
<p>Generally, you shouldn't have to worry about this, and you should just use Math::Random::Secure. But if for some reason you want to modify how the random number generator works or you want an object-oriented interface to a random-number generator, you can use this.</p> <h2>METHODS</h2> <h3>irand</h3>
<p>Generates a random unsigned 32-bit integer.</p> <h3>rand</h3>
<p>Generates a random floating-point number greater than or equal to 0 and less than 1.</p> <h2>ATTRIBUTES</h2>
<p>These are all options that can be passed to &quot;new()&quot; or called as methods on an existing object.</p> <h3>rng</h3>
<p>The underlying random number generator. Defaults to an instance of Math::Random::ISAAC.</p> <h3>seed</h3>
<p>The random data used to seed &quot;rng&quot;, as a string of bytes. This should be large enough to properly seed &quot;rng&quot;. This means <i>minimally</i>, it should be 8 bytes (64 bits) and more ideally, 32 bytes (256 bits) or 64 bytes (512 bits). For an idea of how large your seed should be, see &lt;http://burtleburtle.net/bob/crypto/magnitude.html#brute&gt; for information on how long it would take to brute-force seeds of each size.</p>
<p>Note that &quot;seed&quot; should not be an integer, but a <b>string of bytes</b>.</p>
<p>It is very important that the seed be large enough, and also that the seed be very random. <b>There are serious attacks possible against random number</b> <b>generators that are seeded with non-random data or with insufficient random</b> <b>data.</b></p>
<p>By default, we use a 512-bit (64 byte) seed. If Moore's Law &lt;http://en.wikipedia.org/wiki/Moore's_law&gt; continues to hold true, it will be approximately 1000 years before computers can brute-force a 512-bit (64 byte) seed at any reasonable speed (and physics suggests that computers will never actually become that fast, although there could always be improvements or new methods of computing we can't now imagine, possibly making Moore's Law continue to hold true forever).</p>
<p>If you pass this to &quot;new()&quot;, &quot;seeder&quot; and &quot;seed_size&quot; will be ignored.</p> <h3>seeder</h3>
<p>An instance of Crypt::Random::Source::Base that will be used to get the seed for &quot;rng&quot;.</p> <h3>seed_size</h3>
<p>How much data (in bytes) should be read using &quot;seeder&quot; to seed &quot;rng&quot;. Defaults to 64 bytes (which is 512 bits).</p>
<p>See &quot;seed&quot; for more info about what is a reasonable seed size.</p> <h2>SEE ALSO</h2>
<p>Math::Random::Secure</p> <h2>AUTHORS</h2>
<ul> <li>Max Kanat-Alexander &lt;mkanat@cpan.org&gt;</li> <li>Arthur Axel &quot;fREW&quot; Schmidt &lt;math-random-secure@afoolishmanifesto.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2010 by BugzillaSource, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
