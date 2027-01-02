---
title: "Math::Random::OO::Bootstrap(3)"
name: "math-random-oo-bootstrap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-oo-bootstrap/"
description: "Math::Random::OO::Bootstrap – Generate random numbers with bootstrap resampling from a non-parametric distribution"
---

<p>Math::Random::OO::Bootstrap – Generate random numbers with bootstrap resampling from a non-parametric distribution</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Random::OO::Bootstrap;
  @sample = qw( 2 3 3 4 4 5 5 6 6 7 );
  $prng = Math::Random::OO::Bootstrap-&gt;new(@sample);
  $prng-&gt;seed(42);
  $prng-&gt;next() # draws randomly from the sample</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Math::Random::OO generates random numbers with bootstrap resampling (i.e. resampling with replacement) from a given set of observations. Each item in the sample array is drawn with equal probability.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre> $prng = Math::Random::OO::Bootstrap-&gt;new(@sample);
 $prng = Math::Random::OO::Bootstrap-&gt;new(\@sample);
</pre>
<p>&quot;new&quot; takes either a list or a reference to an array containing a set of observations and returns a new &quot;Math::Random::OO::Bootstrap&quot; object. If a reference is provided, the object will make an internal copy of the array to avoid unexpected results if the source reference is modified.</p>
<p>If the desired sample is an array of array references, the list must be enclosed in an anonymous array reference to avoid ambiguity.</p>

<pre> @sample = ( [ 1, 2, 3], [2, 3, 4] );
 # Correct way
 $prng = Math::Random::OO::Bootstrap-&gt;new( [ @sample ] );
 
 # Incorrect -- will only use [1, 2, 3] as the desired sample
 $prng = Math::Random::OO::Bootstrap-&gt;new( @sample );
</pre>
<p>It is an error to call &quot;new&quot; with no arguments.</p> <h3>&quot;seed&quot;</h3>
<pre> $rv = $prng-&gt;seed( @seeds );
</pre>
<p>This method seeds the random number generator. At the moment, only the first seed value matters. It should be a positive integer.</p> <h3>&quot;next&quot;</h3>
<pre> $rnd = $prng-&gt;next();
</pre>
<p>This method returns the next random number from the random number generator by resampling with replacement from the provided data. It does not take any parameters.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
