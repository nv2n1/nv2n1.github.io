---
title: "Math::Random::OO::UniformInt(3)"
name: "math-random-oo-uniformint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-oo-uniformint/"
description: "Math::Random::OO::UniformInt – Generates random integers with uniform probability"
---

<p>Math::Random::OO::UniformInt – Generates random integers with uniform probability</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Random::OO::UniformInt;
  push @prngs,
      Math::Random::OO::UniformInt-&gt;new(),     # 0 or 1
      Math::Random::OO::UniformInt-&gt;new(5),    # 0, 1, 2, 3, 4, or 5
      Math::Random::OO::UniformInt-&gt;new(-1,1); # -1, 0, or 1
  $_-&gt;seed(42) for @prngs;
  print( $_-&gt;next() . "\n" ) for @prngs;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Math::Random::OO generates random integers with uniform probability.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre> $prng1 = Math::Random::OO::UniformInt-&gt;new();
 $prng2 = Math::Random::OO::UniformInt-&gt;new($high);
 $prng3 = Math::Random::OO::UniformInt-&gt;new($low,$high);
</pre>
<p>&quot;new&quot; takes up to two optional parameters and returns a new &quot;Math::Random::OO::UniformInt&quot; object. Unlike Uniform, it returns integers inclusive of specified endpoints. With no parameters, the object generates random integers in the range of zero (inclusive) to one (inclusive). With a single parameter, the object generates random numbers from zero (inclusive) to the value of the parameter (inclusive). Note, the object does this with multiplication, so if the parameter is negative, the function will return negative numbers. This is a feature or bug, depending on your point of view. With two parameters, the object generates random integers from the first parameter (inclusive) to the second parameter (inclusive). (Actually, as long as you have two parameters, &quot;new&quot; will put them in the right order). If parameters are non-integers, they will be truncated to integers before the range is calculated. I.e., &quot;new(-1.2, 3.6)&quot; is equivalent to &quot;new(-1,3)&quot;.</p> <h3>&quot;seed&quot;</h3>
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
