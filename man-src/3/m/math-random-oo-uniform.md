---
title: "Math::Random::OO::Uniform(3)"
name: "math-random-oo-uniform"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-oo-uniform/"
description: "Math::Random::OO::Uniform – Generates random numbers from the uniform distribution"
---

<p>Math::Random::OO::Uniform – Generates random numbers from the uniform distribution</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Random::OO::Uniform;
  push @prngs,
      Math::Random::OO::Uniform-&gt;new(),     # range [0,1)
      Math::Random::OO::Uniform-&gt;new(5),    # range [0,5)
      Math::Random::OO::Uniform-&gt;new(-1,1); # range [-1,1)
  $_-&gt;seed(42) for @prngs;
  print( $_-&gt;next() . "\n" ) for @prngs;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Math::Random::OO generates random reals from a uniform probability distribution.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre> $prng1 = Math::Random::OO::Uniform-&gt;new();
 $prng2 = Math::Random::OO::Uniform-&gt;new($high);
 $prng3 = Math::Random::OO::Uniform-&gt;new($low,$high);
</pre>
<p>&quot;new&quot; takes up to two optional parameters and returns a new &quot;Math::Random::OO::Uniform&quot; object. With no parameters, the object generates random numbers in the range of zero (inclusive) to one (exclusive). With a single parameter, the object generates random numbers from zero (inclusive) to the value of the parameter (exclusive). Note, the object does this with multiplication, so if the parameter is negative, the function will return negative numbers. This is a feature or bug, depending on your point of view. With two parameters, the object generates random numbers from the first parameter (inclusive) to the second parameter (exclusive). (Actually, as long as you have two parameters, &quot;new&quot; will put them in the right order).</p> <h3>&quot;seed&quot;</h3>
<pre> $rv = $prng-&gt;seed( @seeds );
</pre>
<p>This method seeds the random number generator. At the moment, only the first seed value matters. It should be a positive integer.</p> <h3>&quot;next&quot;</h3>
<pre> $rnd = $prng-&gt;next();
</pre>
<p>This method returns the next random number from the random number generator. It does not take any parameters.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
