---
title: "Math::Random::MT(3)"
name: "math-random-mt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-mt/"
description: "Math::Random::MT – The Mersenne Twister PRNG"
---

<p>Math::Random::MT – The Mersenne Twister PRNG</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Object-oriented interface:
  use Math::Random::MT;
  $gen = Math::Random::MT-&gt;new()        # or...
  $gen = Math::Random::MT-&gt;new($seed);  # or...
  $gen = Math::Random::MT-&gt;new(@seeds);
  $seed = $gen-&gt;get_seed();             # seed used to generate the random numbers
  $rand = $gen-&gt;rand(42);               # random number in the interval [0, 42)
  $dice = int($gen-&gt;rand(6)+1);         # random integer between 1 and 6
  $coin = $gen-&gt;rand() &lt; 0.5 ?          # flip a coin
    "heads" : "tails"
  $int = $gen-&gt;irand();                 # random integer in [0, 2^32-1]
  ## Function-oriented interface:
  use Math::Random::MT qw(srand rand irand);
  # now use srand() and rand() as you usually do in Perl</code></pre><h2>DESCRIPTION</h2>
<p>The Mersenne Twister is a pseudorandom number generator developed by Makoto Matsumoto and Takuji Nishimura. It is described in their paper at &lt;URL:http://www.math.keio.ac.jp/~nisimura/random/doc/mt.ps&gt;. This algorithm has a very uniform distribution and is good for modelling purposes but do not use it for cryptography.</p>
<p>This module implements two interfaces:</p> <h3>Object-oriented interface</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new generator that is automatically seeded based on gettimeofday.</dd> 
<dt>new($seed)</dt> 
<dd>Creates a new generator seeded with an unsigned 32-bit integer.</dd> 
<dt>new(@seeds)</dt> 
<dd>Creates a new generator seeded with an array of (up to 624) unsigned 32-bit integers.</dd> 
<dt><b>set_seed()</b></dt> 
<dd>Seeds the generator and returns the seed used. It takes the same arguments as <b><i>new()</i></b><i></i>.</dd> 
<dt><b>get_seed()</b></dt> 
<dd>Retrieves the value of the seed used.</dd> 
<dt>rand($num)</dt> 
<dd>Behaves exactly like Perl's builtin <b>rand()</b>, returning a number uniformly distributed in [0, $num) ($num defaults to 1).</dd> 
<dt><b>irand()</b></dt> 
<dd>Returns a 32-bit integer, i.e. an integer uniformly distributed in [0, 2^32-1].</dd>
</dl> <h3>Function-oriented interface</h3>
<dl> 
<dt>srand($seed)</dt> 
<dd>Behaves just like Perl's builtin <b>srand()</b>. As in Perl &gt;= 5.14, the seed is returned. If you use this interface, it is strongly recommended that you call <b><i>srand()</i></b><i></i> explicitly, rather than relying on <i></i><b><i>rand()</i></b><i></i> to call it the first time it is used.</dd> 
<dt>rand($num)</dt> 
<dd>Behaves exactly like Perl's builtin <b>rand()</b>, returning a number uniformly distributed in [0, $num) ($num defaults to 1).</dd> 
<dt><b>irand()</b></dt> 
<dd>Returns a 32-bit integer, i.e. an integer uniformly distributed in [0, 2^32-1].</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;URL:http://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/emt.html&gt;</p>
<p>Data::Entropy</p> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Sean M. Burke</dt> 
<dd>For giving me the idea to write this module.</dd> 
<dt>Philip Newton</dt> 
<dd>For several useful patches.</dd> 
<dt>Florent Angly</dt> 
<dd>For implementing seed generation and retrieval.</dd>
</dl> <h2>AUTHOR</h2>
<p>Abhijit Menon-Sen &lt;ams@toroid.org&gt;</p>
<p>Copyright 2001 Abhijit Menon-Sen. All rights reserved.</p>
<p>Based on the C implementation of MT19937 Copyright (C) 1997 - 2002, Makoto Matsumoto and Takuji Nishimura</p>
<p>This software is distributed under a (three-clause) BSD-style license. See the LICENSE file in the distribution for details.</p>
