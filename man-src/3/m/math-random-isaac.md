---
title: "Math::Random::ISAAC(3)"
name: "math-random-isaac"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-isaac/"
description: "Math::Random::ISAAC – Perl interface to the ISAAC PRNG algorithm"
---

<p>Math::Random::ISAAC – Perl interface to the ISAAC PRNG algorithm</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Random::ISAAC;
  my $rng = Math::Random::ISAAC-&gt;new(@seeds);
  for (0..30) {
    print 'Result: ' . $rng-&gt;irand() . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>As with other Pseudo-Random Number Generator (PRNG) algorithms like the Mersenne Twister (see Math::Random::MT), this algorithm is designed to take some seed information and produce seemingly random results as output.</p>
<p>However, ISAAC (Indirection, Shift, Accumulate, Add, and Count) has different goals than these commonly used algorithms. In particular, it's really fast - on average, it requires only 18.75 machine cycles to generate a 32-bit value. This makes it suitable for applications where a significant amount of random data needs to be produced quickly, such solving using the Monte Carlo method or for games.</p>
<p>The results are uniformly distributed, unbiased, and unpredictable unless you know the seed. The algorithm was published by Bob Jenkins in the late 90s and despite the best efforts of many security researchers, no feasible attacks have been found to date.</p> <h3>USAGE WARNING</h3>
<p>There was no method supplied to provide the initial seed data by the author. On his web site, Bob Jenkins writes:</p>

<pre>  Seeding a random number generator is essentially the same problem as
  encrypting the seed with a block cipher.
</pre>
<p>In the same spirit, by default, this module does not seed the algorithm at all -- it simply fills the state with zeroes -- if no seed is provided. The idea is to remind users that selecting good seed data for their purpose is important, and for the module to conveniently set it to something like &quot;localtime&quot; behind-the-scenes hurts users in the long run, since they don't understand the limitations of doing so.</p>
<p>The type of seed you might want to use depends entirely on the purpose of using this algorithm in your program in the first place. Here are some possible seeding methods:</p>
<dl> 
<dt>1 Math::TrulyRandom</dt> 
<dd>The Math::TrulyRandom module provides a way of obtaining truly random data by using timing interrupts. This is probably one of the better ways to seed the algorithm.</dd> 
<dt>2 /dev/random</dt> 
<dd>Using the system random device is, in principle, the best idea, since it gathers entropy from various sources including interrupt timing, other device interrupts, etc. However, it's not portable to anything other than Unix-like platforms, and might not produce good data on some systems.</dd> 
<dt>3 <b>localtime()</b></dt> 
<dd>This works for basic things like simulations, but results in not-so-random output, especially if you create new instances quickly (as the seeds would be the same within per-second resolution).</dd> 
<dt>4 Time::HiRes</dt> 
<dd>In theory, using Time::HiRes is the same as option (2), but you get a higher resolution time so you're less likely to have the same seed twice. Note that you need to transform the output into an integer somehow, perhaps by taking the least significant bits or using a hash function. This would be less prone to duplicate instances, but it's still not ideal.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>  Math::Random::ISAAC-&gt;new( @seeds )
</pre>
<p>Creates a &quot;Math::Random::ISAAC&quot; object, based upon either the optimized C/XS version of the algorithm, Math::Random::ISAAC::XS, or falls back to the included Pure Perl module, Math::Random::ISAAC::PP.</p>
<p>Example code:</p>

<pre>  my $rng = Math::Random::ISAAC-&gt;new(time);
</pre>
<p>This method will return an appropriate <b>Math::Random::ISAAC</b> object or throw an exception on error.</p> <h3>rand</h3>
<pre>  $rng-&gt;rand()
</pre>
<p>Returns a random double-precision floating point number which is normalized between 0 and 1 (inclusive; it's a closed interval).</p>
<p>Internally, this simply takes the uniformly distributed unsigned integer from &quot;$rng-&gt;irand()&quot; and divides it by &quot;2**32-1&quot; (maximum unsigned integer size)</p>
<p>Example code:</p>

<pre>  my $next = $rng-&gt;rand();
</pre>
<p>This method will return a double-precision floating point number or throw an exception on error.</p> <h3>irand</h3>
<pre>  $rng-&gt;irand()
</pre>
<p>Returns the next unsigned 32-bit random integer. It will return a value with a value such that: <b>0 &lt;= x &lt;= 2**32-1</b>.</p>
<p>Example code:</p>

<pre>  my $next = $rng-&gt;irand();
</pre>
<p>This method will return a 32-bit unsigned integer or throw an exception on error.</p> <h2>PURPOSE</h2>
<p>The intent of this module is to provide single simple interface to the two compatible implementations of this module, namely, Math::Random::ISAAC::XS and Math::Random::ISAAC::PP.</p>
<p>If, for some reason, you need to determine what version of the module is actually being included by &quot;Math::Random::ISAAC&quot;, then:</p>

<pre>  print 'Backend type: ', $Math::Random::ISAAC::DRIVER, &quot;\n&quot;;
</pre>
<p>In order to force use of one or the other, simply load the appropriate module:</p>

<pre>  use Math::Random::ISAAC::XS;
  my $rng = Math::Random::ISAAC::XS-&gt;new();
  # or
  use Math::Random::ISAAC::PP;
  my $rng = Math::Random::ISAAC::PP-&gt;new();
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Special thanks to Bob Jenkins &lt;bob_jenkins@burtleburtle.net&gt; for devising this very clever algorithm and releasing it into the public domain.</li> <li>Thanks to John L. Allen (contact unknown) for providing a Perl port of the original ISAAC code, upon which &quot;Math::Random::ISAAC::PP&quot; is heavily based. His version is available on Bob's web site, in the SEE ALSO section.</li>
</ul> <h2>SEE ALSO</h2>
<p>Math::Random::ISAAC::XS, the C/XS optimized version of this module, which will be used automatically if available.</p>
<p>&lt;http://burtleburtle.net/bob/rand/isaacafa.html&gt;, Bob Jenkins' page about ISAAC, which explains the algorithm as well as potential attacks.</p>
<p>&lt;http://eprint.iacr.org/2006/438.pdf&gt;, a paper entitled &quot;On the pseudo-random generator ISAAC,&quot; which claims there are many seeds which will produce non-uniform results. The author, Jean-Philippe Aumasson, argues ISAAC should be using rotations (circular shifts) instead of normal shifts to increase diffusion of the state, among other things.</p>
<p>&lt;http://eprint.iacr.org/2001/049.pdf&gt;, a paper by Marina Pudovkina discussing plaintext attacks on the ISAAC keystream generator. Among other things, it notes that the time complexity is <b>Tmet = 4.67*10^1240</b>, so it remains a secure cipher for practical applications.</p> <h2>CAVEATS</h2>
<ul> <li>There is no method that allows re-seeding of algorithms. This is not really necessary because one can simply call &quot;new&quot; again with the new seed data periodically. <p>But he also provides a simple workaround:</p>  <pre>  As ISAAC is intended to be a secure cipher, if you want to reseed it,
  one way is to use some other cipher to seed some initial version of ISAAC,
  then use ISAAC's output as a seed for other instances of ISAAC whenever
  they need to be reseeded.
    </pre> </li> <li>There is no way to clone a PRNG instance. I'm not sure why this is might even be necessary or useful. File a bug report with an explanation why and I'll consider adding it to the next release.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website http://rt.cpan.org/NoAuth/Bugs.html?Dist=Math-Random-ISAAC</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Jonathan Yu &lt;jawnsy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Legally speaking, this package and its contents are:</p>

<pre>  Copyright (c) 2011 by Jonathan Yu &lt;jawnsy@cpan.org&gt;.
</pre>
<p>But this is really just a legal technicality that allows the author to offer this package under the public domain and also a variety of licensing options. For all intents and purposes, this is public domain software, which means you can do whatever you want with it.</p>
<p>The software is provided &quot;AS IS&quot;, without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement. In no event shall the authors or copyright holders be liable for any claim, damages or other liability, whether in an action of contract, tort or otherwise, arising from, out of or in connection with the software or the use or other dealings in the software.</p>
