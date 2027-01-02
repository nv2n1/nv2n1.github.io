---
title: "Math::Random::OO::Normal(3)"
name: "math-random-oo-normal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-oo-normal/"
description: "Math::Random::OO::Normal – Generates random numbers from the normal (Gaussian) distribution"
---

<p>Math::Random::OO::Normal – Generates random numbers from the normal (Gaussian) distribution</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Random::OO::Normal;
  push @prngs,
      Math::Random::OO::Normal-&gt;new(),     # mean 0, stdev 1
      Math::Random::OO::Normal-&gt;new(5),    # mean 5, stdev 1
      Math::Random::OO::Normal-&gt;new(1,3);  # mean 1, stdev 3
  $_-&gt;seed(42) for @prngs;
  print( $_-&gt;next() . "\n" ) for @prngs;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Math::Random::OO generates random reals from the normal probability distribution, also called the Gaussian or bell-curve distribution.</p>
<p>The module generates random normals from the inverse of the cumulative normal distribution using an approximation algorithm developed by Peter J. Acklam and released into the public domain. This algorithm claims a relative error of less than 1.15e-9 over the entire region.</p>
<p>See http://home.online.no/~pjacklam/notes/invnorm/ for details and discussion.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre> $prng1 = Math::Random::OO::Normal-&gt;new();
 $prng2 = Math::Random::OO::Normal-&gt;new($mean);
 $prng3 = Math::Random::OO::Normal-&gt;new($mean,$stdev);
</pre>
<p>&quot;new&quot; takes up to two optional parameters and returns a new &quot;Math::Random::OO::Normal&quot; object. With no parameters, the object generates random numbers from the standard normal distribution (mean zero, standard deviation one). With a single parameter, the object generates random numbers with mean equal to the parameter and standard deviation of one. With two parameters, the object generates random numbers with mean equal to the first parameter and standard deviation equal to the second parameter. (Standard deviation should be positive, but this module takes the absolute value of the parameter just in case.)</p> <h3>&quot;seed&quot;</h3>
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
