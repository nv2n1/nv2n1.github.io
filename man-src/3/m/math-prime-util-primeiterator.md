---
title: "Math::Prime::Util::PrimeIterator(3)"
name: "math-prime-util-primeiterator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-primeiterator/"
description: "Math::Prime::Util::PrimeIterator – An object iterator for primes"
---

<p>Math::Prime::Util::PrimeIterator – An object iterator for primes</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Prime::Util::PrimeIterator;
  my $it = Math::Prime::Util::PrimeIterator-&gt;new();
  # Simple use: return current value and move forward.
  my $sum = 0;  $sum += $it-&gt;iterate() for 1..10000;
  # Methods
  my $v = $it-&gt;value();     # Return current value
  $it-&gt;next();              # Move to next prime (returns self)
  $it-&gt;prev();              # Move to prev prime (returns self)
  $v = $it-&gt;iterate();      # Returns current value; moves to next prime
  $it-&gt;rewind();            # Resets position to 2
  $it-&gt;rewind($n);          # Resets position to next_prime($n-1)
  # Methods similar to Math::NumSeq, do not change iterator
  $it-&gt;tell_i();            # Returns the index of the current position
  $it-&gt;pred($n);            # Returns true if $n is prime
  $it-&gt;ith($i);             # Returns the $ith prime
  $it-&gt;value_to_i($n);      # Returns the index of the first prime &gt;= $n
  $it-&gt;value_to_i_estimate($n);  # Approx index of value $n
  # Methods similar to Math::NumSeq, changes iterator
  $it-&gt;seek_to_i($i);       # Resets position to the $ith prime
  $it-&gt;seek_to_value($i);   # Resets position to next_prime($i-1)</code></pre><h2>DESCRIPTION</h2>
<p>An iterator over the primes. &quot;new&quot; returns an iterator object and takes an optional starting position (the initial value will be the least prime greater than or equal to the argument). BigInt objects will be returned if the value overflows a Perl unsigned integer value.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates an iterator object with initial value of 2. If an argument is given, the initial value will be the least prime greater than or equal to the argument.</p> <h3>value</h3>
<p>Returns the value at the current position. Will always be a prime. If the value is greater than ~0, it will be a Math::BigInt object.</p> <h3>next</h3>
<p>Moves the current position to the next prime. Returns self so calls can be chained.</p> <h3>prev</h3>
<p>Moves the current position to the previous prime, unless the current value is 2, in which case the value remains 2. Returns self so calls can be chained.</p> <h3>iterate</h3>
<p>Returns the value at the current position and also moves the position to the next prime.</p> <h3>rewind</h3>
<p>Resets the current position to either 2 or, if given an integer argument, the least prime not less than the argument.</p> <h3>peek</h3>
<p>Returns the value at the next position without moving the iterator.</p> <h3>tell_i</h3>
<p>Returns the index of the current position, starting at 1 (corresponding to the value 2). The iterator is unchanged after this call.</p> <h3>pred</h3>
<p>Returns true if the argument is a prime, false otherwise. The iterator is unchanged after this call.</p> <h3>ith</h3>
<p>Returns the i'th prime, where the first prime is 2. The iterator is unchanged after this call.</p> <h3>value_to_i_estimate</h3>
<p>Returns an estimate of the index corresponding to the argument. That is, given a value &quot;n&quot;, we expect a prime approximately equal to &quot;n&quot; to occur at this index.</p>
<p>The estimate is performed using &quot;prime_count_approx&quot; in Math::Prime::Util, which uses the estimates of Dusart 2010 (or better for small values).</p> <h3>value_to_i</h3>
<p>If the argument is prime, returns the corresponding index, such that:</p>

<pre>  ith( value_to_i( $n ) ) == $n
</pre>
<p>Returns &quot;undef&quot; if the argument is not prime.</p> <h3>value_to_i_floor</h3> <h3>value_to_i_ceil</h3>
<p>Returns the index corresponding to the first prime less than or equal to the argument, or greater than or equal to the argument, respectively.</p> <h3>seek_to_i</h3>
<p>Resets the position to the prime corresponding to the given index.</p> <h3>seek_to_value</h3>
<p>An alias for &quot;rewind&quot;.</p> <h3>i_start =head2 description =head2 values_min =head2 values_max =head2 oeis_anum</h3>
<p>Methods to match Math::NumSeq::Primes.</p> <h2>SEE ALSO</h2>
<p>Math::Prime::Util</p>
<p>&quot;forprimes&quot; in Math::Prime::Util</p>
<p>&quot;prime_iterator&quot; in Math::Prime::Util</p>
<p>&quot;prime_iterator_object&quot; in Math::Prime::Util</p>
<p>Math::Prime::Util::PrimeArray</p>
<p>Math::NumSeq::Primes</p>
<p>List::Gen</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
