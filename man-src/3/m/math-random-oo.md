---
title: "Math::Random::OO(3)"
name: "math-random-oo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-oo/"
description: "Math::Random::OO – Consistent object-oriented interface for generating random numbers"
---

<p>Math::Random::OO – Consistent object-oriented interface for generating random numbers</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  # Using factory functions
  use Math::Random::OO qw( Uniform UniformInt );
  push @prngs, Uniform(), UniformInt(1,6);
 
  # Explicit creation of subclasses
  use Math::Random::OO::Normal;
  push @prngs, Math::Random::OO::Normal-&gt;new(0,2);
 
  $_-&gt;seed(23) for (@prngs);
  print( $_-&gt;next(), "\n") for (@prngs);</code></pre><h2>DESCRIPTION</h2>
<p>CPAN contains many modules for generating random numbers in various ways and from various probability distributions using pseudo-random number generation algorithms or other entropy sources. (The &quot;SEE ALSO&quot; section has some examples.) Unfortunately, no standard interface exists across these modules. This module defines an abstract interface for random number generation. Subclasses of this model will implement specific types of random number generators or will wrap existing random number generators.</p>
<p>This consistency will come at the cost of some efficiency, but will enable generic routines to be written that can manipulate any provided random number generator that adheres to the interface. E.g., a stochastic simulation could take a number of user-supplied parameters, each of which is a Math::Random::OO subclass object and which represent a stochastic variable with a particular probability distribution.</p> <h2>USAGE</h2> <h3>Factory Functions</h3>
<pre> use Math::Random::OO qw( Uniform UniformInt Normal Bootstrap );
 $uniform = Uniform(-1,1);
 $uni_int = UniformInt(1,6);
 $normal  = Normal(1,1);
 $boot    = Bootstrap( 2, 3, 3, 4, 4, 4, 5, 5, 5 );
</pre>
<p>In addition to defining the abstract interface for subclasses, this module imports subclasses and exports factory functions upon request to simplify creating many random number generators at once without typing &quot;Math::Random::OO::Subclass-&gt;new()&quot; each time. The factory function names are the same as the suffix of the subclass following &quot;Math::Random::OO&quot;. When called, they pass their arguments directly to the &quot;new&quot; constructor method of the corresponding subclass and return a new object of the subclass type. Supported functions and their subclasses include:</p>
<ul> <li>&quot;Uniform&quot; -- Math::Random::OO::Uniform (uniform distribution over a range)</li> <li>&quot;UniformInt&quot; -- Math::Random::OO::UniformInt (uniform distribution of integers over a range)</li> <li>&quot;Normal&quot; -- Math::Random::OO::Normal (normal distribution with specified mean and standard deviation)</li> <li>&quot;Bootstrap&quot; -- Math::Random::OO::Bootstrap (bootstrap resampling from a non-parameteric distribution)</li>
</ul> <h2>INTERFACE</h2>
<p>All Math::Random::OO subclasses must follow a standard interface. They must provide a &quot;new&quot; method, a &quot;seed&quot; method, and a &quot;next&quot; method. Specific details are left to each interface.</p> <h3>&quot;new&quot;</h3>
<p>This is the standard constructor. Each subclass will define parameters specific to the subclass.</p> <h3>&quot;seed&quot;</h3>
<pre> $prng-&gt;seed( @seeds );
</pre>
<p>This method takes seed (or list of seeds) and uses it to set the initial state of the random number generator. As some subclasses may optionally use/require a list of seeds, the interface mandates that a list must be acceptable. Generators requiring a single seed must use the first value in the list.</p>
<p>As seeds may be passed to the built-in &quot;srand()&quot; function, they may be truncated as integers, so 0.12 and 0.34 would be the same seed. Only positive integers should be used.</p> <h3>&quot;next&quot;</h3>
<pre> $rnd = $prng-&gt;next();
</pre>
<p>This method returns the next random number from the random number generator. It does not take (and must not use) any parameters.</p> <h2>SEE ALSO</h2>
<p>This is not an exhaustive list -- search CPAN for that -- but represents some of the more common or established random number generators that I've come across.</p>
<dl> 
<dt>Math::Random -- multiple random number generators for different distributions (a port of the C randlib)</dt> 
 
<dt>Math::Rand48 -- perl bindings for the drand48 library (according to perl56delta, this may already be the default after perl 5.005_52 if available)</dt> 
 
<dt>Math::Random::MT -- The Mersenne Twister PRNG (good and fast)</dt> 
 
<dt>Math::TrulyRandom -- an interface to random numbers from interrupt timing discrepancies</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/math-random-oo/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/math-random-oo&gt;</p>

<pre>  git clone git://github.com/dagolden/math-random-oo.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
