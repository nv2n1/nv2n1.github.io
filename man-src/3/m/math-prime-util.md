---
title: "Math::Prime::Util(3)"
name: "math-prime-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util/"
description: "Math::Prime::Util – Utilities related to prime numbers, including fast sieves and factoring"
---

<p>Math::Prime::Util – Utilities related to prime numbers, including fast sieves and factoring</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<pre><code>  # Nothing is exported by default.  List the functions, or use :all.
  use Math::Prime::Util ':all';  # import all functions
  # The ':rand' tag replaces srand and rand (not done by default)
  use Math::Prime::Util ':rand';  # import srand, rand, irand, irand64
  # Get a big array reference of many primes
  my $aref = primes( 100_000_000 );
  # All the primes between 5k and 10k inclusive
  $aref = primes( 5_000, 10_000 );
  # If you want them in an array instead
  my @primes = @{primes( 500 )};
  # You can do something for every prime in a range.  Twin primes to 10k:
  forprimes { say if is_prime($_+2) } 10000;
  # Or for the composites in a range
  forcomposites { say if is_strong_pseudoprime($_,2) } 10000, 10**6;
  # For non-bigints, is_prime and is_prob_prime will always be 0 or 2.
  # They return 0 (composite), 2 (prime), or 1 (probably prime)
  my $n = 1000003;  # for example
  say "$n is prime"  if is_prime($n);
  say "$n is ", (qw(composite maybe_prime? prime))[is_prob_prime($n)];
  # Strong pseudoprime test with multiple bases, using Miller-Rabin
  say "$n is a prime or 2/7/61-psp" if is_strong_pseudoprime($n, 2, 7, 61);
  # Standard and strong Lucas-Selfridge, and extra strong Lucas tests
  say "$n is a prime or lpsp"   if is_lucas_pseudoprime($n);
  say "$n is a prime or slpsp"  if is_strong_lucas_pseudoprime($n);
  say "$n is a prime or eslpsp" if is_extra_strong_lucas_pseudoprime($n);
  # step to the next prime (returns 0 if not using bigints and we'd overflow)
  $n = next_prime($n);
  # step back (returns undef if given input 2 or less)
  $n = prev_prime($n);
  # Return Pi(n) -- the number of primes E&lt;lt&gt;= n.
  my $primepi = prime_count( 1_000_000 );
  $primepi = prime_count( 10**14, 10**14+1000 );  # also does ranges
  # Quickly return an approximation to Pi(n)
  my $approx_number_of_primes = prime_count_approx( 10**17 );
  # Lower and upper bounds.  lower &lt;= Pi(n) &lt;= upper for all n
  die unless prime_count_lower($n) &lt;= prime_count($n);
  die unless prime_count_upper($n) &gt;= prime_count($n);
  # Return p_n, the nth prime
  say "The ten thousandth prime is ", nth_prime(10_000);
  # Return a quick approximation to the nth prime
  say "The one trillionth prime is ~ ", nth_prime_approx(10**12);
  # Lower and upper bounds.   lower &lt;= nth_prime(n) &lt;= upper for all n
  die unless nth_prime_lower($n) &lt;= nth_prime($n);
  die unless nth_prime_upper($n) &gt;= nth_prime($n);
  # Get the prime factors of a number
  my @prime_factors = factor( $n );
  # Return ([p1,e1],[p2,e2], ...) for $n = p1^e1 * p2^e2 * ...
  my @pe = factor_exp( $n );
  # Get all divisors including 1 and n
  my @divisors = divisors( $n );
  # Or just apply a block for each one
  my $sum = 0; fordivisors  { $sum += $_ + $_*$_ }  $n;
  # Euler phi (Euler's totient) on a large number
  use bigint;  say euler_phi( 801294088771394680000412 );
  say jordan_totient(5, 1234);  # Jordan's totient
  # Moebius function used to calculate Mertens
  $sum += moebius($_) for (1..200); say "Mertens(200) = $sum";
  # Mertens function directly (more efficient for large values)
  say mertens(10_000_000);
  # Exponential of Mangoldt function
  say "lamba(49) = ", log(exp_mangoldt(49));
  # Some more number theoretical functions
  say liouville(4292384);
  say chebyshev_psi(234984);
  say chebyshev_theta(92384234);
  say partitions(1000);
  # Show all prime partitions of 25
  forpart { say "@_" unless scalar grep { !is_prime($_) } @_ } 25;
  # List all 3-way combinations of an array
  my @cdata = qw/apple bread curry donut eagle/;
  forcomb { say "@cdata[@_]" } @cdata, 3;
  # or all permutations
  forperm { say "@cdata[@_]" } @cdata;
  # divisor sum
  my $sigma  = divisor_sum( $n );       # sum of divisors
  my $sigma0 = divisor_sum( $n, 0 );    # count of divisors
  my $sigmak = divisor_sum( $n, $k );
  my $sigmaf = divisor_sum( $n, sub { log($_[0]) } ); # arbitrary func
  # primorial n#, primorial p(n)#, and lcm
  say "The product of primes below 47 is ",     primorial(47);
  say "The product of the first 47 primes is ", pn_primorial(47);
  say "lcm(1..1000) is ", consecutive_integer_lcm(1000);
  # Ei, li, and Riemann R functions
  my $ei   = ExponentialIntegral($x);   # $x a real: $x != 0
  my $li   = LogarithmicIntegral($x);   # $x a real: $x &gt;= 0
  my $R    = RiemannR($x);              # $x a real: $x &gt; 0
  my $Zeta = RiemannZeta($x);           # $x a real: $x &gt;= 0
  # Precalculate a sieve, possibly speeding up later work.
  prime_precalc( 1_000_000_000 );
  # Free any memory used by the module.
  prime_memfree;
  # Alternate way to free.  When this leaves scope, memory is freed.
  use Math::Prime::Util::MemFree;
  my $mf = Math::Prime::Util::MemFree-&gt;new;
  # Random primes
  my($rand_prime);
  $rand_prime = random_prime(1000);        # random prime &lt;= limit
  $rand_prime = random_prime(100, 10000);  # random prime within a range
  $rand_prime = random_ndigit_prime(6);    # random 6-digit prime
  $rand_prime = random_nbit_prime(128);    # random 128-bit prime
  $rand_prime = random_safe_prime(192);    # random 192-bit safe prime
  $rand_prime = random_strong_prime(256);  # random 256-bit strong prime
  $rand_prime = random_maurer_prime(256);  # random 256-bit provable prime
  $rand_prime = random_shawe_taylor_prime(256);  # as above</code></pre><h2>DESCRIPTION</h2>
<p>A module for number theory in Perl. This includes prime sieving, primality tests, primality proofs, integer factoring, counts / bounds / approximations for primes, nth primes, and twin primes, random prime generation, and much more.</p>
<p>This module is the fastest on CPAN for almost all operations it supports. This includes Math::Prime::XS, Math::Prime::FastSieve, Math::Factor::XS, Math::Prime::TiedArray, Math::Big::Factors, Math::Factoring, and Math::Primality (when the GMP module is available). For numbers in the 10-20 digit range, it is often orders of magnitude faster. Typically it is faster than Math::Pari for 64-bit operations.</p>
<p>All operations support both Perl UV's (32-bit or 64-bit) and bignums. If you want high performance with big numbers (larger than Perl's native 32-bit or 64-bit size), you should install Math::Prime::Util::GMP and Math::BigInt::GMP. This will be a recurring theme throughout this documentation -- while all bignum operations are supported in pure Perl, most methods will be much slower than the C+GMP alternative.</p>
<p>The module is thread-safe and allows concurrency between Perl threads while still sharing a prime cache. It is not itself multi-threaded. See the Limitations section if you are using Win32 and threads in your program. Also note that Math::Pari is not thread-safe (and will crash as soon as it is loaded in threads), so if you use Math::BigInt::Pari rather than Math::BigInt::GMP or the default backend, things will go pear-shaped.</p>
<p>Two scripts are also included and installed by default:</p>
<ul> <li>primes.pl displays primes between start and end values or expressions, with many options for filtering (e.g. twin, safe, circular, good, lucky, etc.). Use &quot;--help&quot; to see all the options.</li> <li>factor.pl operates similarly to the GNU &quot;factor&quot; program. It supports bigint and expression inputs.</li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>
<p>There are two environment variables that affect operation. These are typically used for validation of the different methods or to simulate systems that have different support.</p> <h3>MPU_NO_XS</h3>
<p>If set to 1, everything is run in pure Perl. No C functions are loaded or used, as XSLoader is not even called. All top-level XS functions are replaced by a pure Perl layer (the PPFE.pm module that supplies a &quot;Pure Perl Front End&quot;).</p>
<p>Caveat: This does not change whether the GMP backend is used. For as much pure Perl as possible, you will need to set both variables.</p>
<p>If this variable is not set or set to anything other than 1, the module operates normally.</p> <h3>MPU_NO_GMP</h3>
<p>If set to 1, the Math::Prime::Util::GMP backend is not loaded, and operation will be exactly as if it was not installed.</p>
<p>If this variable is not set or set to anything other than 1, the module operates normally.</p> <h3>MPU_DEVNAMES</h3>
<p>If set to 1, the PP package will be loaded on startup rather than on demand, and the package aliases &quot;MPU&quot;, &quot;PP&quot;, &quot;GMP&quot; will be used for the main, Perl, and GMP packages respectively. Normally you wouldn't want this both for aggressive namespace pollution and for performance (there is often no need to load the huge PP module). But it is convenient if one wants to call the different paths explicitly.</p>
<p>Regarding performance, on a 2020 Macbook M1, normal startup time is about 10 milliseconds. With this option set it becomes 45 milliseconds. This is the reason the PP code is only loaded if needed. For many purposes this amount of time is trivial, but slower computers or more time critical short applications will care.</p> <h2>BIGNUM SUPPORT</h2>
<p>By default all functions support bigints. For performance, you should install Math::Prime::Util::GMP which will be automatically used as a backend.</p>
<p>The default bigint class is Math::BigInt, which is not particularly speedy but is available by default in all Perl distributions, and is well tested. If you want to try something different, you can install and use Math::GMPz or Math::GMP which will be <b>much</b> faster. You can have this module use and return them using, for example:</p>

<pre>  prime_set_config(bigint =&gt; Math::GMPz);
  my $n = next_prime(~0);
  say &quot;$n &quot;,ref($n);
  # 18446744073709551629 Math::GMPz
</pre>
<p>If you use Math::BigInt, I highly recommend also installing one of Math::BigInt::GMPz, Math::BigInt::GMP, or Math::BigInt::LTM.</p>
<p>If you are using bigints, here are some performance suggestions:</p>
<ul> <li>Install a recent version of Math::Prime::Util::GMP, as that will vastly increase the speed of many of the functions. This does require the GMP &lt;http://gmplib.org&gt; library be installed on your system, but this increasingly comes pre-installed or easily available using the OS vendor package installation tool.</li> <li>Install and use Math::BigInt::GMP (or &quot;GMPz&quot; or &quot;LTM&quot;), then use &quot;use bigint try =&gt; 'GMP,GMPz,LTM,Pari'&quot; in your script, or on the command line e.g. &quot;-Mbigint=lib,GMP&quot;. Large modular exponentiation is much faster using the better backends, as are the math and approximation functions when called with very large inputs.</li> <li>I have run these functions on many versions of Perl, and my experience is that if you're using anything older than Perl 5.14, I would recommend you upgrade if you are using bignums a lot. There are some brittle behaviors on 5.12.4 and earlier with bignums. For example, the default BigInt backend in older versions of Perl will sometimes convert small results to doubles, resulting in corrupted output.</li>
</ul> <h2>PRIMALITY TESTING</h2>
<p>This module provides three functions for general primality testing, as well as numerous specialized functions. The three main functions are: &quot;is_prob_prime&quot; and &quot;is_prime&quot; for general use, and &quot;is_provable_prime&quot; for proofs. For inputs below &quot;2^64&quot; the functions are identical and fast deterministic testing is performed. That is, the results will always be correct and should take at most a few microseconds for any input. This is hundreds to thousands of times faster than other CPAN modules. For inputs larger than &quot;2^64&quot;, an extra-strong BPSW test &lt;http://en.wikipedia.org/wiki/Baillie-PSW_primality_test&gt; is used. See the &quot;PRIMALITY TESTING NOTES&quot; section for more discussion.</p>
<p>Following the semantics used by Pari/GP, all primality test functions allow a negative primary argument, but will return false. All inputs must be integers or an error is raised.</p> <h2>FUNCTIONS</h2> <h3>is_prime</h3>
<pre>  print &quot;$n is prime&quot; if is_prime($n);
</pre>
<p>Given an integer &quot;n&quot;, returns 0 if the number is composite, 1 if it is probably prime, and 2 if it is definitely prime. For numbers smaller than &quot;2^64&quot; it will only return 0 (composite) or 2 (definitely prime), as this range has been exhaustively tested and has no counterexamples. For larger numbers, an extra-strong BPSW test is used. If Math::Prime::Util::GMP is installed, some additional primality tests are also performed, and a quick attempt is made to perform a primality proof, so it will return 2 for many other inputs.</p>
<p>Also see the &quot;is_prob_prime&quot; function, which will never do additional tests, and the &quot;is_provable_prime&quot; function which will construct a proof that the input is prime and returns 2 for almost all primes (at the expense of speed).</p>
<p>For native precision numbers (anything smaller than &quot;2^64&quot;, all three functions are identical and use a deterministic set of tests (selected Miller-Rabin bases or BPSW). For larger inputs both &quot;is_prob_prime&quot; and &quot;is_prime&quot; return probable prime results using the extra-strong Baillie-PSW test, which has had no counterexample found since it was published in 1980.</p>
<p>For cryptographic key generation, you may want even more testing for probable primes (NIST recommends some additional M-R tests). This can be done using a different test (e.g. &quot;is_frobenius_underwood_pseudoprime&quot;) or using additional M-R tests with random bases with &quot;miller_rabin_random&quot;. Even better, make sure Math::Prime::Util::GMP is installed and use &quot;is_provable_prime&quot; which should be reasonably fast for sizes under 2048 bits. Another possibility is to use &quot;random_maurer_prime&quot; in Math::Prime::Util or &quot;random_shawe_taylor_prime&quot; in Math::Prime::Util which construct random provable primes.</p> <h3>primes</h3>
<p>Returns all the primes between the lower and upper limits (inclusive), with a lower limit of 2 if none is given.</p>
<p>An array reference is returned (with large lists this is much faster and uses less memory than returning an array directly).</p>

<pre>  my $aref1 = primes( 1_000_000 );
  my $aref2 = primes( 1_000_000_000_000, 1_000_000_001_000 );
  my @primes = @{ primes( 500 ) };
  print &quot;$_\n&quot; for @{primes(20,100)};
</pre>
<p>Sieving will be done if required. The algorithm used will depend on the range and whether a sieve result already exists. Possibilities include primality testing (for very small ranges), a Sieve of Eratosthenes using wheel factorization, or a segmented sieve.</p> <h3>next_prime</h3>
<pre>  $n = next_prime($n);
</pre>
<p>Returns the next prime greater than the input number. The result will be a bigint if it can not be exactly represented in the native int type (larger than &quot;4,294,967,291&quot; in 32-bit Perl; larger than &quot;18,446,744,073,709,551,557&quot; in 64-bit).</p> <h3>prev_prime</h3>
<pre>  $n = prev_prime($n);
</pre>
<p>Returns the prime preceding the input number (i.e. the largest prime that is strictly less than the input). &quot;undef&quot; is returned if the input is 2 or lower.</p>
<p>The behavior in various programs of the <i>previous prime</i> function is varied. Pari/GP and Math::Pari returns the input if it is prime, as does &quot;nearest_le&quot; in Math::Prime::FastSieve. When given an input such that the return value will be the first prime less than 2, Math::Prime::FastSieve, Math::Pari, Pari/GP, and older versions of MPU will return 0. Math::Primality and the current MPU will return &quot;undef&quot;. WolframAlpha returns -2. Maple gives a range error.</p> <h3>forprimes</h3>
<pre>  forprimes { say } 100,200;                  # print primes from 100 to 200
  $sum=0;  forprimes { $sum += $_ } 100000;   # sum primes to 100k
  forprimes { say if is_prime($_+2) } 10000;  # print twin primes to 10k
</pre>
<p>Given a block and either an end count or a start and end pair, calls the block for each prime in the range. Compared to getting a big array of primes and iterating through it, this is more memory efficient and perhaps more convenient. This will almost always be the fastest way to loop over a range of primes. Nesting and use in threads are allowed.</p>
<p>Math::BigInt objects may be used for the range.</p>
<p>For some uses an iterator (&quot;prime_iterator&quot;, &quot;prime_iterator_object&quot;) or a tied array (Math::Prime::Util::PrimeArray) may be more convenient. Objects can be passed to functions, and allow early loop exits.</p> <h3>forcomposites</h3>
<pre>  forcomposites { say } 1000;
  forcomposites { say } 2000,2020;
</pre>
<p>Given a block and either an end number or a start and end pair, calls the block for each composite in the inclusive range. The composites, OEIS A002808 &lt;http://oeis.org/A002808&gt;, are the numbers greater than 1 which are not prime: &quot;4, 6, 8, 9, 10, 12, 14, 15, ...&quot;.</p> <h3>foroddcomposites</h3>
<p>Similar to &quot;forcomposites&quot;, but skipping all even numbers. The odd composites, OEIS A071904 &lt;http://oeis.org/A071904&gt;, are the numbers greater than 1 which are not prime and not divisible by two: &quot;9, 15, 21, 25, 27, 33, 35, ...&quot;.</p> <h3>forsemiprimes</h3>
<p>Similar to &quot;forcomposites&quot;, but only giving composites with exactly two factors. The semiprimes, OEIS A001358 &lt;http://oeis.org/A001358&gt;, are the products of two primes: &quot;4, 6, 9, 10, 14, 15, 21, 22, 25, ...&quot;.</p>
<p>This is essentially equivalent to:</p>

<pre>  forcomposites { if (is_semiprime($_)) { ... } }
</pre> <h3>foralmostprimes</h3>
<pre>  foralmostprimes  { say }  3,  1000,2000;  # 3-almost-primes in [1000,2000]
</pre>
<p>Similar to &quot;forprimes&quot;, &quot;forsemiprimes&quot;, etc. but takes an additional first argument &quot;k&quot; and loops through the inclusive range for only those numbers with exactly &quot;k&quot; factors. If &quot;k=1&quot; these are the primes, if &quot;k=2&quot; these are the semiprimes, if &quot;k=3&quot; these are the integers in the range with exactly 3 prime factors, etc.</p>
<p>This is functionally equivalent to:</p>

<pre>  for ($a .. $b) { if (is_almost_prime($k,$_)) { ... } }
  # or
  for ($a .. $b) { if (prime_bigomega($_) == $k) { ... } }
</pre>
<p>though <b>significantly</b> faster and avoids issues with large loop variables.</p> <h3>forfactored</h3>
<pre>  forfactored { say &quot;$_: @_&quot;; } 100;
</pre>
<p>Given a block and either an end number or start/end pair, calls the block for each number in the inclusive range. $_ is set to the number while @_ holds the factors. Especially for small inputs or large ranges, this can be faster than calling &quot;factor&quot; on each sequential value.</p>
<p>Similar to the arrays returned by similar functions such as &quot;forpart&quot;, the values in @_ are read-only. Any attempt to modify them will result in undefined behavior.</p>
<p>This corresponds to the Pari/GP 2.10 &quot;forfactored&quot; function.</p> <h3>forsquarefree</h3>
<p>Similar to &quot;forfactored&quot;, but skipping numbers in the range that have a repeated factor. Inside the block, the moebius function can be cheaply computed as &quot;((scalar(@_) &amp; 1) ? -1 : 1)&quot; or similar.</p>
<p>This corresponds to the Pari/GP 2.10 &quot;forsquarefree&quot; function.</p> <h3>forsquarefreeint</h3>
<p>Similar to &quot;forsquarefree&quot;, but only sieves for square-free integers in the range (in segments so very large ranges still use little memory). No factoring information is returned: the @_ variable is not set. In return it is 2 to 20 times faster.</p>
<p>As with range functions such as &quot;foralmostprimes&quot; this can be <b>much</b> faster than calling &quot;is_square_free&quot; for each integer in a large range.</p> <h3>fordivisors</h3>
<pre>  fordivisors { $prod *= $_ } $n;
</pre>
<p>Given a block and a non-negative number &quot;n&quot;, the block is called with $_ set to each divisor in sorted order. Also see &quot;divisor_sum&quot;.</p> <h3>forpart</h3>
<pre>  forpart { say &quot;@_&quot; } 25;           # unrestricted partitions
  forpart { say &quot;@_&quot; } 25,{n=&gt;5}     # ... with exactly 5 values
  forpart { say &quot;@_&quot; } 25,{nmax=&gt;5}  # ... with &lt;=5 values
</pre>
<p>Given a non-negative number &quot;n&quot;, the block is called with @_ set to the array of additive integer partitions. The operation is very similar to the &quot;forpart&quot; function in Pari/GP 2.6.x, though the ordering is different. The ordering is lexicographic. Use &quot;partitions&quot; to get just the count of unrestricted partitions.</p>
<p>An optional hash reference may be given to produce restricted partitions. Each value must be a non-negative integer. The allowable keys are:</p>

<pre>  n       restrict to exactly this many values
  amin    all elements must be at least this value
  amax    all elements must be at most this value
  nmin    the array must have at least this many values
  nmax    the array must have at most this many values
  prime   all elements must be prime (non-zero) or non-prime (zero)
</pre>
<p>Like forcomb and forperm, the partition return values are read-only. Any attempt to modify them will result in undefined behavior.</p> <h3>forcomp</h3>
<p>Similar to &quot;forpart&quot;, but iterates over integer compositions rather than partitions. This can be thought of as all orderings of partitions, or alternately partitions may be viewed as an ordered subset of compositions. The ordering is lexicographic. All options from &quot;forpart&quot; may be used.</p>
<p>The number of unrestricted compositions of &quot;n&quot; is &quot;2^(n-1)&quot;.</p> <h3>forcomb</h3>
<p>Given non-negative arguments &quot;n&quot; and &quot;k&quot;, the block is called with @_ set to the &quot;k&quot; element array of values from 0 to &quot;n-1&quot; representing the combinations in lexicographical order. While the &quot;binomial&quot; function gives the total number, this function can be used to enumerate the choices.</p>
<p>Rather than give a data array as input, an integer is used for &quot;n&quot;. A convenient way to map to array elements is:</p>

<pre>  forcomb { say &quot;@data[@_]&quot; } @data, 3;
</pre>
<p>where the block maps the combination array @_ to array values, the argument for &quot;n&quot; is given the array since it will be evaluated as a scalar and hence give the size, and the argument for &quot;k&quot; is the desired size of the combinations.</p>
<p>Like forpart and forperm, the index return values are read-only. Any attempt to modify them will result in undefined behavior.</p>
<p>If the second argument &quot;k&quot; is not supplied, then all k-subsets are returned starting with the smallest set &quot;k=0&quot; and continuing to &quot;k=n&quot;. Each k-subset is in lexicographical order. This is the power set of &quot;n&quot;.</p>
<p>This corresponds to the Pari/GP 2.10 &quot;forsubset&quot; function.</p> <h3>forperm</h3>
<p>Given non-negative argument &quot;n&quot;, the block is called with @_ set to the &quot;k&quot; element array of values from 0 to &quot;n-1&quot; representing permutations in lexicographical order. The total number of calls will be &quot;n!&quot;.</p>
<p>Rather than give a data array as input, an integer is used for &quot;n&quot;. A convenient way to map to array elements is:</p>

<pre>  forperm { say &quot;@data[@_]&quot; } @data;
</pre>
<p>where the block maps the permutation array @_ to array values, and the argument for &quot;n&quot; is given the array since it will be evaluated as a scalar and hence give the size.</p>
<p>Like forpart and forcomb, the index return values are read-only. Any attempt to modify them will result in undefined behavior.</p> <h3>forderange</h3>
<p>Similar to forperm, but iterates over derangements. This is the set of permutations skipping any which maps an element to its original position.</p> <h3>formultiperm</h3>
<pre>  # Show all anagrams of 'serpent':
  formultiperm { say join(&quot;&quot;,@_) } [split(//,&quot;serpent&quot;)];
</pre>
<p>Similar to &quot;forperm&quot; but takes an array reference as an argument. This is treated as a multiset, and the block will be called with each multiset permutation. While the standard permutation iterator takes a scalar and returns index permutations, this takes the set itself.</p>
<p>If all values are unique, then the results will be the same as a standard permutation. Otherwise, the results will be similar to a standard permutation removing duplicate entries. While generating all permutations and filtering out duplicates works, it is very slow for large sets. This iterator will be much more efficient.</p>
<p>There is no ordering requirement for the input array reference. The results will be in lexicographic order.</p> <h3>forsetproduct</h3>
<pre>  forsetproduct { say &quot;@_&quot; } [1,2,3],[qw/a b c/],[qw/@ $ !/];
</pre>
<p>Takes zero or more array references as arguments and iterates over the set product (i.e. Cartesian product or cross product) of the lists. The given subroutine is repeatedly called with @_ set to the current list. Since no de-duplication is done, this is not literally a &quot;set&quot; product.</p>
<p>While zero or one array references are valid, the result is not very interesting. If any array reference is empty, the product is empty, so no subroutine calls are performed.</p>
<p>The subroutine is given an array whose values are aliased to the inputs, and are <i>not</i> set to read-only. Hence modifying the array inside the subroutine will cause side-effects.</p>
<p>As with other iterators, the &quot;lastfor&quot; function will cause an early exit.</p> <h3>lastfor</h3>
<pre>  forprimes { lastfor,return if $_ &gt; 1000; $sum += $_; } 1e9;
</pre>
<p>Calling lastfor requests that the current for... loop stop after this call. Ideally this would act exactly like a &quot;last&quot; inside a loop, but technical reasons mean it does not exit the block early, hence one typically adds a &quot;return&quot; if needed.</p> <h3>prime_iterator</h3>
<pre>  my $it = prime_iterator;
  $sum += $it-&gt;() for 1..100000;
</pre>
<p>Returns a closure-style iterator. The start value defaults to the first prime (2) but an initial value may be given as an argument, which will result in the first value returned being the next prime greater than or equal to the argument. For example, this:</p>

<pre>  my $it = prime_iterator(200);  say $it-&gt;();  say $it-&gt;();
</pre>
<p>will return 211 followed by 223, as those are the next primes &gt;= 200. On each call, the iterator returns the current value and increments to the next prime.</p>
<p>Other options include &quot;forprimes&quot; (more efficiency, less flexibility), Math::Prime::Util::PrimeIterator (an iterator with more functionality), or Math::Prime::Util::PrimeArray (a tied array).</p> <h3>prime_iterator_object</h3>
<pre>  my $it = prime_iterator_object;
  while ($it-&gt;value &lt; 100) { say $it-&gt;value; $it-&gt;next; }
  $sum += $it-&gt;iterate for 1..100000;
</pre>
<p>Returns a Math::Prime::Util::PrimeIterator object. A shortcut that loads the package if needed, calls new, and returns the object. See the documentation for that package for details. This object has more features than the simple one above (e.g. the iterator is bi-directional), and also handles iterating across bigints.</p> <h3>prime_count</h3>
<pre>  my $primepi = prime_count( 1_000 );
  my $pirange = prime_count( 1_000, 10_000 );
</pre>
<p>Returns the Prime Count function Pi(n), also called &quot;primepi&quot; in some math packages. When given two arguments, it returns the inclusive count of primes between the ranges. E.g. &quot;(13,17)&quot; returns 2, &quot;(14,17)&quot; and &quot;(13,16)&quot; return 1, &quot;(14,16)&quot; returns 0.</p>
<p>The current implementation decides based on the ranges whether to use a segmented sieve with a fast bit count, or the extended LMO algorithm. The former is preferred for small sizes as well as small ranges. The latter is much faster for large ranges.</p>
<p>The segmented sieve is very memory efficient and is quite fast even with large base values. Its complexity is approximately &quot;O(sqrt(a) + (b-a))&quot;, where the first term is typically negligible below &quot;~ 10^11&quot;. Memory use is proportional only to sqrt(a), with total memory use under 1MB for any base under &quot;10^14&quot;.</p>
<p>The extended LMO method has complexity approximately &quot;O(b^(2/3)) + O(a^(2/3))&quot;, and also uses low memory. A calculation of Pi(10^14) completes in a few seconds, Pi(10^15) in well under a minute, and Pi(10^16) in about one minute. In contrast, even parallel primesieve would take over a week on a similar machine to determine Pi(10^16).</p>
<p>Also see the function &quot;prime_count_approx&quot; which gives a very good approximation to the prime count, and &quot;prime_count_lower&quot; and &quot;prime_count_upper&quot; which give tight bounds to the actual prime count. These functions return quickly for any input, including bigints.</p> <h3>prime_count_upper</h3>
<p>Returns a proven upper bound on the number of primes up to &quot;n&quot;. See &quot;prime_count_lower&quot; for details common to both functions.</p> <h3>prime_count_lower</h3>
<pre>  my $lower_limit = prime_count_lower($n);
  my $upper_limit = prime_count_upper($n);
  #   $lower_limit  &lt;=  prime_count(n)  &lt;=  $upper_limit
</pre>
<p>Returns a proven lower bound on the number of primes up to &quot;n&quot;. These are analytical routines, so will take a fixed amount of time and no memory. The actual &quot;prime_count&quot; will always be equal to or between these numbers.</p>
<p>A common place these would be used is sizing an array to hold the first $n primes. It may be desirable to use a bit more memory than is necessary, to avoid calling &quot;prime_count&quot;.</p>
<p>These routines use verified tight limits below a range at least &quot;2^35&quot;. For larger inputs various methods are used including Dusart (2010), Büthe (2014,2015), and Axler (2014). These bounds do not assume the Riemann Hypothesis. If the configuration option &quot;assume_rh&quot; has been set (it is off by default), then the Schoenfeld (1976) bounds can be used for very large values.</p> <h3>prime_count_approx</h3>
<pre>  print &quot;there are about &quot;,
        prime_count_approx( 10 ** 18 ),
        &quot; primes below one quintillion.\n&quot;;
</pre>
<p>Returns an approximation to the &quot;prime_count&quot; function, without having to generate any primes. For values under &quot;10^36&quot; this uses the Riemann R function, which is quite accurate: an error of less than &quot;0.0005%&quot; is typical for input values over &quot;2^32&quot;, and decreases as the input gets larger.</p>
<p>A slightly faster but much less accurate answer can be obtained by averaging the upper and lower bounds.</p> <h3>is_prime_power</h3>
<p>Given an integer &quot;n&quot;, returns &quot;k&quot; if &quot;n = p^k&quot; for some prime p, and zero otherwise.</p>
<p>If a second argument is present, it must be a scalar reference. If the return value is non-zero, then it will be set to &quot;p&quot;.</p>
<p>This corresponds to Pari/GP's &quot;isprimepower&quot; function. It is related to Mathematica's &quot;PrimePowerQ[n]&quot; function. These all return zero/false for &quot;n=1&quot;.</p>
<p>This is the OEIS series A246655 &lt;http://oeis.org/A246655&gt;.</p> <h3>prime_powers</h3>
<pre>  my $aref = prime_powers( 10**4 );
</pre>
<p>Given either two non-negative limits &quot;lo&quot;, &quot;hi&quot;, or one non-negative limit &quot;hi&quot;, returns an array reference with all prime powers between the limits (inclusive). With only one input, the lower limit is 2.</p>
<p>The array reference values will be all &quot;p^e&quot; where &quot;lo &lt;= p^e &lt;= hi&quot; with &quot;p&quot; prime and &quot;e &gt;= 1&quot;. Hence this includes the primes as well as higher powers of primes.</p>
<p>See also &quot;primes&quot; and &quot;prime_power_count&quot;.</p> <h3>next_prime_power</h3>
<p>Given an integer &quot;n&quot;, returns the smallest prime power greater than &quot;|n|&quot;. Similar to &quot;next_prime&quot;, but also includes powers of primes.</p> <h3>prev_prime_power</h3>
<p>Given an integer &quot;n&quot;, returns the greatest prime power less than &quot;|n|&quot;. Similar to &quot;prev_prime&quot;, but also includes powers of primes. If given &quot;|n|&quot; less than 3, &quot;undef&quot; will be returned.</p> <h3>prime_power_count</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns the count of prime powers less than or equal to &quot;n&quot;. If given two non-negative integers &quot;lo&quot; and &quot;hi&quot;, returns the count of prime powers between &quot;lo&quot; and &quot;hi&quot; inclusive.</p>
<p>These are prime powers with exponent greater than 0. I.e. the prime powers not including 1. This is OEIS series A025528 &lt;http://oeis.org/A025528&gt;.</p> <h3>prime_power_count_approx</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a good estimate of the count of prime powers less than or equal to &quot;n&quot;.</p> <h3>prime_power_count_lower</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a lower bound of the count of prime powers less than or equal to &quot;n&quot;. The actual count will always be greater than or equal to the result.</p> <h3>prime_power_count_upper</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns an upper bound of the count of prime powers less than or equal to &quot;n&quot;. The actual count will always be less than or equal to the result.</p> <h3>nth_prime_power</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the &quot;n&quot;-th prime power.</p> <h3>nth_prime_power_approx</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a good estimate of the &quot;n&quot;-th prime power.</p> <h3>nth_prime_power_lower</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a lower bound of the &quot;n&quot;-th prime power. The actual value will always be greater than or equal to the result.</p> <h3>nth_prime_power_upper</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns an upper bound of the &quot;n&quot;-th prime power. The actual value will always be less than or equal to the result.</p> <h3>twin_primes</h3>
<p>Returns the lesser of twin primes between the lower and upper limits (inclusive), with a lower limit of 2 if none is given. This is OEIS A001359 &lt;http://oeis.org/A001359&gt;. Given a twin prime pair &quot;(p,q)&quot; with &quot;q = p + 2&quot;, &quot;p&quot; prime, and &quot;q&quot; prime, this function uses &quot;p&quot; to represent the pair. Hence the bounds need to include &quot;p&quot;, and the returned list will have &quot;p&quot; but not &quot;q&quot;.</p>
<p>This works just like the &quot;primes&quot; function, though only the first primes of twin prime pairs are returned. Like that function, an array reference is returned.</p> <h3>twin_prime_count</h3>
<p>Similar to prime count, but returns the count of twin primes (primes &quot;p&quot; where &quot;p+2&quot; is also prime). Takes either a single number indicating a count from 2 to the argument, or two numbers indicating a range.</p>
<p>The primes being counted are the first value, so a range of &quot;(3,5)&quot; will return a count of two, because both 3 and 5 are counted as twin primes. A range of &quot;(12,13)&quot; will return a count of zero, because neither &quot;12+2&quot; nor &quot;13+2&quot; are prime. In contrast, &quot;primesieve&quot; requires all elements of a constellation to be within the range to be counted, so would return one for the first example (5 is not counted because its pair 7 is not in the range).</p>
<p>There is no useful formula known for this, unlike prime counts. We sieve for the answer, using some small table acceleration.</p> <h3>twin_prime_count_approx</h3>
<p>Returns an approximation to the twin prime count of &quot;n&quot;. This returns quickly and has a very small error for large values. The method used is conjecture B of Hardy and Littlewood 1922, as stated in Sebah and Gourdon 2002. For inputs under 10M, a correction factor is additionally applied to reduce the mean squared error.</p> <h3>semi_primes</h3>
<p>Returns an array reference to semiprimes between the lower and upper limits (inclusive), with a lower limit of 4 if none is given. This is OEIS A001358 &lt;http://oeis.org/A001358&gt;. The semiprimes are composite integers which are products of exactly two primes.</p>
<p>This works just like the &quot;primes&quot; function. Like that function, an array reference is returned.</p> <h3>semiprime_count</h3>
<p>Similar to prime count, but returns the count of semiprimes (composites with exactly two factors). Takes either a single number indicating a count from 2 to the argument, or two numbers indicating a range.</p>
<p>A fast method that requires computation only to the square root of the range end is used, unless the range is so small that walking it is faster.</p> <h3>semiprime_count_approx</h3>
<p>Returns an approximation to the semiprime count of &quot;n&quot;. This returns quickly and is square root accurate for native size inputs.</p>
<p>The series of Crisan and Erban (2020) is used with a maximum of 19 terms. Truncation is performed at empirical good crossovers. Clamping is done as needed at crossovers to ensure monotonic results.</p> <h3>almost_primes</h3>
<pre>  my $ref_to_3_almost_primes = almost_primes(3, 1000, 2000);
</pre>
<p>Takes a non-negative integer argument &quot;k&quot; and either one or two additional non-negative integer arguments indicating the upper limit or lower and upper limits. The limits are inclusive. The k-almost-primes are integers which have exactly &quot;k&quot; prime factors.</p>
<p>This works just like the &quot;primes&quot; function. Like that function, an array reference is returned.</p>
<p>With &quot;k=1&quot; these are the primes (OEIS A000040 &lt;http://oeis.org/A000040&gt;). With &quot;k=2&quot; these are the semiprimes (OEIS A001358 &lt;http://oeis.org/A001358&gt;). With &quot;k=3&quot; these are the 3-almost-primes (OEIS A014612 &lt;http://oeis.org/A014612&gt;). With &quot;k=4&quot; these are the 4-almost-primes (OEIS A014613 &lt;http://oeis.org/A014613&gt;). OEIS sequences can be found through &quot;k=20&quot;.</p> <h3>almost_prime_count</h3>
<pre>  say almost_prime_count(3,10000); # number of 3-almost-primes &lt;= 10000
</pre>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns the count of &quot;k&quot;-almost-prime numbers up to and including &quot;n&quot;. With &quot;k=1&quot; this is the standard prime count. With &quot;k=2&quot; this is the semiprime count. In general, this is the count of all integers through &quot;n&quot; that have exactly &quot;k&quot; prime factors.</p>
<p>The implementation uses nested prime count sums, and caching along with LMO prime counts to get quite reasonable speeds.</p> <h3>almost_prime_count_approx</h3>
<p>A fast approximation of the &quot;k&quot;-almost-prime count of &quot;n&quot;.</p>
<p>The current implementation for &quot;n&quot; greater than 64-bit is not well tested.</p> <h3>almost_prime_count_lower</h3>
<p>Quickly returns a lower bound for the &quot;k&quot;-almost-prime count of &quot;n&quot;. The actual count will be greater than or equal to this result.</p>
<p>The current implementation for &quot;n&quot; greater than 64-bit is not well tested.</p> <h3>almost_prime_count_upper</h3>
<p>Quickly returns an upper bound for the &quot;k&quot;-almost-prime count of &quot;n&quot;. The actual count will be less than or equal to this result.</p>
<p>The current implementation for &quot;n&quot; greater than 64-bit is not well tested.</p> <h3>omega_primes</h3>
<p>Takes a non-negative integer argument &quot;k&quot; and either one or two additional non-negative integer arguments indicating the upper limit or lower and upper limits. The limits are inclusive. The k-omega-primes are positive integers which have exactly &quot;k&quot; distinct prime factors, with possible multiplicity. Hence these numbers are divisible by exactly &quot;k&quot; different primes.</p>
<p>The k-omega-primes (not a common term) are exactly those integers where &quot;prime_omega(n) == k&quot;. Compare to k-almost-primes where &quot;prime_bigomega(n) == k&quot;.</p>
<p>With &quot;k=1&quot; these are the prime powers. With &quot;k=2&quot; these are OEIS A007774 &lt;http://oeis.org/A007774&gt;. With &quot;k=3&quot; these are OEIS A033992 &lt;http://oeis.org/A033992&gt;.</p> <h3>omega_prime_count</h3>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns the count of &quot;k&quot;-omega-prime numbers from 1 up to and including &quot;n&quot;. This is the count of all positive integers through &quot;n&quot; that are divisible by exactly &quot;k&quot; different primes.</p>
<p>The implementation uses nested loops over prime powers.</p>
<p>Though we have defined &quot;prime_omega(0) = 1&quot;, it is not included.</p> <h3>ramanujan_primes</h3>
<p>Returns the Ramanujan primes R_n between the upper and lower limits (inclusive), with a lower limit of 2 if none is given. This is OEIS A104272 &lt;http://oeis.org/A104272&gt;. These are the Rn such that if &quot;x &gt; Rn&quot; then &quot;prime_count&quot;(n) - &quot;prime_count&quot;(n/2) &quot;&gt;= n&quot;.</p>
<p>This has a similar API to the &quot;primes&quot; and &quot;twin_primes&quot; functions, and like them, returns an array reference.</p>
<p>Generating Ramanujan primes takes some effort, including overhead to cover a range. This will be substantially slower than generating standard primes.</p> <h3>ramanujan_prime_count</h3>
<p>Similar to prime count, but returns the count of Ramanujan primes. Takes either a single number indicating a count from 2 to the argument, or two numbers indicating a range.</p>
<p>While not nearly as efficient as &quot;prime_count&quot;, this does use a number of speedups that result in it being much more efficient than generating all the Ramanujan primes.</p> <h3>ramanujan_prime_count_approx</h3>
<p>A fast approximation of the count of Ramanujan primes under &quot;n&quot;.</p> <h3>ramanujan_prime_count_lower</h3>
<p>A fast lower limit on the count of Ramanujan primes under &quot;n&quot;.</p> <h3>ramanujan_prime_count_upper</h3>
<p>A fast upper limit on the count of Ramanujan primes under &quot;n&quot;.</p> <h3>sieve_range</h3>
<pre>  my @candidates = sieve_range(2**1000, 10000, 40000);
</pre>
<p>Given a start value &quot;n&quot;, and native unsigned integers &quot;width&quot; and &quot;depth&quot;, a sieve of maximum depth &quot;depth&quot; is done for the &quot;width&quot; consecutive numbers beginning with &quot;n&quot;. An array of offsets from the start is returned.</p>
<p>The returned list contains those offsets in the range &quot;n&quot; to &quot;n+width-1&quot; where &quot;n + offset&quot; has no prime factors smaller than itself and less than or equal to &quot;depth&quot;. Hence a depth of 2 will remove all even numbers (other than 2 itself if it is in the range). A depth of 3 will remove all numbers divisible by 2 or 3 other than those primes themselves.</p> <h3>sieve_prime_cluster</h3>
<pre>  my @s = sieve_prime_cluster(1, 1e9, 2,6,8,12,18,20);
</pre>
<p>Efficiently finds prime clusters between the first two arguments &quot;low&quot; and &quot;high&quot;. The remaining arguments describe the cluster. The cluster values must be even, less than 31 bits, and strictly increasing. Given a cluster set &quot;C&quot;, the returned values are all primes in the range where &quot;p+c&quot; is prime for each &quot;c&quot; in the cluster set &quot;C&quot;. For returned values under &quot;2^64&quot;, all cluster values are definitely prime. Above this range, all cluster values are BPSW probable primes (no counterexamples known).</p>
<p>This function returns an array rather than an array reference. Typically the number of returned values is much lower than for other primes functions, so this uses the more convenient array return. This function has an identical signature to the function of the same name in Math::Prime::Util:GMP.</p>
<p>The cluster is described as offsets from 0, with the implicit prime at 0. Hence an empty list is asking for all primes (the cluster &quot;p+0&quot;). A list with the single value 2 will find all twin primes (the cluster where &quot;p+0&quot; and &quot;p+2&quot; are prime). The list &quot;2,6,8&quot; will find prime quadruplets. Note that there is no requirement that the list denote a constellation (a cluster with minimal distance) -- the list &quot;42,92,606&quot; is just fine.</p> <h3>sum_primes</h3>
<p>Returns the summation of primes between the lower and upper limits (inclusive), with a lower limit of 2 if none is given. This is essentially similar to either of:</p>

<pre>    $sum = 0; forprimes { $sum += $_ } $low,$high;  $sum;
    # or
    vecsum( @{ primes($low,$high) } );
</pre>
<p>but is much more efficient.</p>
<p>The current implementation is a mix of small-table-enhanced sieve count for sums that fit in a UV, an efficient sieve count for small ranges, and a Legendre sum method, including XS support for 128-bit results.</p>
<p>While this is fairly efficient, the state of the art is Kim Walisch's primesum &lt;https://github.com/kimwalisch/primesum&gt;. It is recommended for very large values, as it can be hundreds of times faster.</p> <h3>print_primes</h3>
<pre>  print_primes(1_000_000);             # print the first 1 million primes
  print_primes(1000, 2000);            # print primes in range
  print_primes(2,1000,fileno(STDERR))  # print to a different descriptor
</pre>
<p>With a single argument this prints all primes from 2 to &quot;n&quot; to standard out. With two arguments it prints primes between &quot;low&quot; and &quot;high&quot; to standard output. With three arguments it prints primes between &quot;low&quot; and &quot;high&quot; to the file descriptor given. If the file descriptor cannot be written to, this will croak with &quot;print_primes write error&quot;. It will produce identical output to:</p>

<pre>    forprimes { say } $low,$high;
</pre>
<p>The point of this function is just efficiency. It is over 10x faster than using &quot;say&quot;, &quot;print&quot;, or &quot;printf&quot;, though much more limited in functionality. A later version may allow a file handle as the third argument.</p> <h3>nth_prime</h3>
<pre>  say &quot;The ten thousandth prime is &quot;, nth_prime(10_000);
</pre>
<p>Returns the prime that lies in index &quot;n&quot; in the array of prime numbers. Put another way, this returns the smallest &quot;p&quot; such that &quot;Pi(p) &gt;= n&quot;.</p>
<p>Like most programs with similar functionality, this is one-based. nth_prime(0) returns &quot;undef&quot;, nth_prime(1) returns 2.</p>
<p>For relatively small inputs (below 1 million or so), this does a sieve over a range containing the nth prime, then counts up to the number. This is fairly efficient in time and memory. For larger values, create a low-biased estimate using the inverse logarithmic integral, use a fast prime count, then sieve in the small difference.</p>
<p>While this method is thousands of times faster than generating primes, and doesn't involve big tables of precomputed values, it still can take a fair amount of time for large inputs. Calculating the &quot;10^12th&quot; prime takes about 1 second, the &quot;10^13th&quot; prime takes under 10 seconds, and the &quot;10^14th&quot; prime (3475385758524527) takes under 30 seconds. Think about whether a bound or approximation would be acceptable, as they can be computed analytically.</p>
<p>If the result is larger than a native integer size (32-bit or 64-bit), the result will take a very long time. A later version of Math::Prime::Util::GMP may include this functionality which would help for 32-bit machines.</p> <h3>nth_prime_upper</h3>
<p>Returns a proven upper bound on the Nth prime. See &quot;nth_prime_lower&quot; for details common to both functions.</p> <h3>nth_prime_lower</h3>
<pre>  my $lower_limit = nth_prime_lower($n);
  my $upper_limit = nth_prime_upper($n);
  # For all $n:   $lower_limit  &lt;=  nth_prime($n)  &lt;=  $upper_limit
</pre>
<p>Returns a proven lower bound on the Nth prime. No sieving is done, so these are fast even for large inputs.</p>
<p>For tiny values of &quot;n&quot;. exact answers are returned. For small inputs, an inverse of the opposite prime count bound is used. For larger values, the Dusart (2010) and Axler (2013) bounds are used.</p> <h3>nth_prime_approx</h3>
<pre>  say &quot;The one trillionth prime is ~ &quot;, nth_prime_approx(10**12);
</pre>
<p>Returns an approximation to the &quot;nth_prime&quot; function, without having to generate any primes. For values where the nth prime is smaller than &quot;2^64&quot;, the inverse Riemann R function is used. For larger values, the inverse logarithmic integral is used.</p>
<p>The value returned will not necessarily be prime. This applies to all the following nth prime approximations, where the returned value is close to the real value, but no effort is made to coerce the result to the nearest set element.</p> <h3>nth_twin_prime</h3>
<p>Returns the Nth twin prime. This is done via sieving and counting, so is not very fast for large values.</p> <h3>nth_twin_prime_approx</h3>
<p>Returns an approximation to the Nth twin prime. A curve fit is used for small inputs (under 1200), while for larger inputs a binary search is done on the approximate twin prime count.</p> <h3>nth_semiprime</h3>
<p>Returns the Nth semiprime, similar to where a &quot;forsemiprimes&quot; loop would end after &quot;N&quot; iterations, but much more efficiently.</p> <h3>nth_semiprime_approx</h3>
<p>Returns an approximation to the Nth semiprime. The approximation is orders of magnitude better than the simple &quot;n log n / log log n&quot; approximation for large &quot;n&quot;. E.g. for &quot;n=10^12&quot; the simple estimate is within 3.6%, but this function is within 0.000012%.</p> <h3>nth_almost_prime</h3>
<pre>  say &quot;500th number with exactly 3 factors: &quot;, nth_almost_prime(3,500);
</pre>
<p>A &quot;k&quot;-almost prime is a product of &quot;k&quot; prime numbers, counted with multiplicity. That is, there are exactly &quot;k&quot; prime factors (which do not have to be distinct from each other).</p>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns the &quot;n&quot;-th &quot;k&quot;-almost prime. With &quot;k=1&quot; this is the nth prime. With &quot;k=2&quot; this is the nth semiprime.</p>
<p>The implementation does a binary search lookup with &quot;almost_prime_count&quot; so is reasonably efficient for large values.</p>
<p>&quot;undef&quot; is returned for &quot;n == 0&quot; and for all &quot;k == 0&quot; other than &quot;n == 1&quot;.</p> <h3>nth_almost_prime_approx</h3>
<p>A fast approximation of the &quot;n&quot;-th &quot;k&quot;-almost prime.</p> <h3>nth_almost_prime_lower</h3>
<p>Quickly returns a lower bound for the &quot;n&quot;-th &quot;k&quot;-almost prime. The actual nth k-almost-prime will be greater than or equal to this result.</p> <h3>nth_almost_prime_upper</h3>
<p>Quickly returns an upper bound for the &quot;n&quot;-th &quot;k&quot;-almost prime. The actual nth k-almost-prime will be less than or equal to this result.</p> <h3>nth_omega_prime</h3>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns the &quot;n&quot;-th &quot;k&quot;-omega prime. This is the &quot;n&quot;-th integer divisible by exactly &quot;k&quot; different primes.</p>
<p>The implementation does a binary search lookup with &quot;omega_prime_count&quot; so is reasonably efficient for large values.</p>
<p>&quot;undef&quot; is returned for &quot;n == 0&quot; and for all &quot;k == 0&quot; other than &quot;n == 1&quot;.</p> <h3>nth_ramanujan_prime</h3>
<p>Returns the Nth Ramanujan prime. For reasonable size values of &quot;n&quot;, e.g. under &quot;10^8&quot; or so, this is relatively efficient for single calls. If multiple calls are being made, it will be much more efficient to get the list once.</p> <h3>nth_ramanujan_prime_approx</h3>
<p>A fast approximation of the Nth Ramanujan prime.</p> <h3>nth_ramanujan_prime_lower</h3>
<p>A fast lower limit on the Nth Ramanujan prime.</p> <h3>nth_ramanujan_prime_upper</h3>
<p>A fast upper limit on the Nth Ramanujan prime.</p> <h3>is_pseudoprime</h3>
<p>Given an integer &quot;n&quot; and zero or more positive bases, returns 1 if &quot;n&quot; is positive and a probable prime to each base, and returns 0 otherwise. This is the simple Fermat primality test. Removing primes, given base 2 this produces the sequence OEIS A001567 &lt;http://oeis.org/A001567&gt;.</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>For practical use, &quot;is_strong_pseudoprime&quot; is a much stronger test with similar or better performance.</p>
<p>Note that there is a set of composites (the Carmichael numbers) that will pass this test for all bases. This downside is not shared by the Euler and strong probable prime tests (also called the Solovay-Strassen and Miller-Rabin tests).</p> <h3>is_euler_pseudoprime</h3>
<p>Given an integer &quot;n&quot; and zero or more positive bases, returns 1 if &quot;n&quot; is positive and an Euler probable prime to each base, and returns 0 otherwise. This is the Euler test, sometimes called the Euler-Jacobi test. Removing primes, given base 2 this produces the sequence OEIS A047713 &lt;http://oeis.org/A047713&gt;.</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>If 0 is returned, then the number really is a composite (for bases less than n). If 1 is returned, then it is either a prime or an Euler pseudoprime to all the given bases. Given enough distinct bases, the chances become very high that the number is actually prime.</p>
<p>This test forms the basis of the Solovay-Strassen test, which is a precursor to the Miller-Rabin test (which uses the strong probable prime test). There are no analogies to the Carmichael numbers for this test. For the Euler test, at <i>most</i> 1/2 of witnesses pass for a composite, while at most 1/4 pass for the strong pseudoprime test.</p> <h3>is_strong_pseudoprime</h3>
<pre>  my $maybe_prime = is_strong_pseudoprime($n);
  my $probably_prime = is_strong_pseudoprime($n, 2, 3, 5, 7, 11, 13, 17);
</pre>
<p>Given an integer &quot;n&quot; and zero or more positive bases, returns 1 if &quot;n&quot; is positive and a strong probable prime to each base, and returns 0 otherwise.</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>If 0 is returned, then the number really is a composite (for any base). If 1 is returned, then it is either a prime or a strong pseudoprime to all the given bases. Given enough distinct bases, the chances become very high that the number is actually prime.</p>
<p>This is usually used in combination with other tests to make either stronger tests (e.g. the strong BPSW test) or deterministic results for numbers less than some verified limit (e.g. it has long been known that no more than three selected bases are required to give correct primality test results for any 32-bit number). Given the small chances of passing multiple bases, there are some math packages that just use multiple MR tests for primality testing.</p>
<p>Even inputs other than 2 will always return 0 (composite). While the algorithm does run with even input, most sources define it only on odd input. Returning composite for all non-2 even input makes the function match most other implementations including Math::Primality's &quot;is_strong_pseudoprime&quot; function.</p>
<p>Generally, bases of interest are between 2 and &quot;n-2&quot;. Bases 1 and &quot;n-1&quot; will return 1 for any odd composites. Most sources do not define the test for bases equal to &quot;0 mod n&quot;, and many do not for any bases larger than &quot;n&quot;. We allow all bases, noting that the case &quot;base = 0 mod n&quot; is defined as 1. This allows primes to return 1 regardless of the base.</p> <h3>is_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and a standard Lucas probable prime using the Selfridge method of choosing D, P, and Q (some sources call this a Lucas-Selfridge pseudoprime). Removing primes, this produces the sequence OEIS A217120 &lt;http://oeis.org/A217120&gt;.</p> <h3>is_strong_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and a strong Lucas probable prime using the Selfridge method of choosing D, P, and Q (some sources call this a strong Lucas-Selfridge pseudoprime). This is one half of the BPSW primality test (the Miller-Rabin strong pseudoprime test with base 2 being the other half). Removing primes, this produces the sequence OEIS A217255 &lt;http://oeis.org/A217255&gt;.</p> <h3>is_extra_strong_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and an extra strong Lucas probable prime as defined in Grantham 2000 &lt;http://www.ams.org/mathscinet-getitem?mr=1680879&gt;. This test has more stringent conditions than the strong Lucas test, and produces about 60% fewer pseudoprimes. Performance is typically 20-30% <i>faster</i> than the strong Lucas test.</p>
<p>The parameters are selected using the Baillie-OEIS method &lt;http://oeis.org/A217719&gt;: increment &quot;P&quot; from 3 until &quot;jacobi(D,n) = -1&quot;. Removing primes, this produces the sequence OEIS A217719 &lt;http://oeis.org/A217719&gt;.</p> <h3>is_almost_extra_strong_lucas_pseudoprime</h3>
<p>This is similar to the &quot;is_extra_strong_lucas_pseudoprime&quot; function, but does not calculate &quot;U&quot;, so is a little faster, but also weaker. With the current implementations, there is little reason to prefer this unless trying to reproduce specific results. The extra-strong implementation has been optimized to use similar features, removing most of the performance advantage.</p>
<p>An optional second argument (an integer between 1 and 256) indicates the increment amount for &quot;P&quot; parameter selection. The default value of 1 yields the parameter selection described in &quot;is_extra_strong_lucas_pseudoprime&quot;, creating a pseudoprime sequence which is a superset of the latter's pseudoprime sequence OEIS A217719 &lt;http://oeis.org/A217719&gt;. A value of 2 yields the method used by Pari &lt;http://pari.math.u-bordeaux.fr/faq.html#primetest&gt;.</p>
<p>Because the &quot;U = 0&quot; condition is ignored, this produces about 5% more pseudoprimes than the extra-strong Lucas test. However this is still only 66% of the number produced by the strong Lucas-Selfridge test. No BPSW counterexamples have been found with any of the Lucas tests described.</p> <h3>is_euler_plumb_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes Colin Plumb's Euler Criterion primality test, and returns 0 otherwise. Pseudoprimes to this test are a subset of the base 2 Fermat and Euler tests, but a superset of the base 2 strong pseudoprime (Miller-Rabin) test.</p>
<p>The main reason for this test is that it is slightly more efficient than other probable prime tests.</p> <h3>is_perrin_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and &quot;n&quot; divides P(n) where P(n) is the Perrin number of &quot;n&quot;, and returns 0 otherwise. The Perrin sequence is defined by &quot;P(n) = P(n-2) + P(n-3)&quot; with &quot;P(0) = 3, <a href="/docs/linux/man/1-p/">P</a>(1) = 0, P(2) = 2&quot;.</p>
<p>While pseudoprimes are relatively rare (the first two are 271441 and 904631), infinitely many exist. They have significant overlap with the base-2 pseudoprimes and strong pseudoprimes, making the test inferior to the Lucas or Frobenius tests for combined testing. The pseudoprime sequence is OEIS A013998 &lt;http://oeis.org/A013998&gt;.</p>
<p>The implementation uses modular pre-filters, Montgomery math, and the Adams/Shanks doubling method. This is significantly more efficient than other known implementations.</p>
<p>An optional second argument &quot;r&quot; indicates whether to run additional tests. With &quot;r=1&quot;, &quot;P(-n) = -1 mod n&quot; is also verified, creating the &quot;minimal restricted&quot; test. With &quot;r=2&quot;, the full signature is also tested using the Adams and Shanks (1982) rules (without the quadratic form test). With &quot;r=3&quot;, the full signature is tested using the Grantham (2000) test, which additionally does not allow pseudoprimes to be divisible by 2 or 23. The minimal restricted pseudoprime sequence is OEIS A018187 &lt;http://oeis.org/A018187&gt;.</p> <h3>is_catalan_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and &quot;(-1)^{(n-1)/2} * C_{(n-1)/2}&quot; is congruent to 2 mod &quot;n&quot;, where &quot;C_n&quot; is the nth Catalan number, and returns 0 otherwise. The nth Catalan number is equal to &quot;binomial(2n,n)/(n+1)&quot;. All odd primes satisfy this condition, and only three known composites.</p>
<p>The pseudoprime sequence is OEIS A163209 &lt;http://oeis.org/A163209&gt;.</p>
<p>There is no known efficient method to perform the Catalan primality test, so it is a curiosity rather than a practical test. The implementation uses a method from Charles Greathouse IV (2015) and results from Aebi and Cairns (2008) to produce results many orders of magnitude faster than other known implementations, but it is still vastly slower than other compositeness tests.</p> <h3>is_frobenius_pseudoprime</h3>
<p>Given an integer &quot;n&quot; and two optional integer parameters &quot;a&quot; and &quot;b&quot;, returns 1 if &quot;n&quot; is positive and a Frobenius probable prime with respect to the polynomial &quot;x^2 - ax + b&quot;, and returns 0 otherwise. Without the parameters, &quot;b = 2&quot; and &quot;a&quot; is the least positive odd number such that &quot;(a^2-4b|n) = -1&quot;. This selection has no pseudoprimes below &quot;2^64&quot; and none known. In any case, the discriminant &quot;a^2-4b&quot; must not be a perfect square.</p>
<p>Some authors use the Fibonacci polynomial &quot;x^2-x-1&quot; corresponding to &quot;(1,-1)&quot; as the default method for a Frobenius probable prime test. This creates a weaker test than most other parameter choices (e.g. over twenty times more pseudoprimes than &quot;(3,-5)&quot;), so is not used as the default here. With the &quot;(1,-1)&quot; parameters the pseudoprime sequence is OEIS A212424 &lt;http://oeis.org/A212424&gt;.</p>
<p>The Frobenius test is a stronger test than the Lucas test. Any Frobenius &quot;(a,b)&quot; pseudoprime is also a Lucas &quot;(a,b)&quot; pseudoprime but the converse is not true, as any Frobenius &quot;(a,b)&quot; pseudoprime is also a Fermat pseudoprime to the base &quot;|b|&quot;. We can see that with the default parameters this is similar to, but somewhat weaker than, the BPSW test used by this module (which uses the strong and extra-strong versions of the probable prime and Lucas tests respectively).</p>
<p>Also see the more efficient &quot;is_frobenius_khashin_pseudoprime&quot; and &quot;is_frobenius_underwood_pseudoprime&quot; which have no known counterexamples and run quite a bit faster.</p> <h3>is_frobenius_underwood_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes the efficient Frobenius test of Paul Underwood, and returns 0 otherwise. This selects a parameter &quot;a&quot; as the least non-negative integer such that &quot;(a^2-4|n)=-1&quot;, then verifies that &quot;(x+2)^(n+1) = 2a + 5 mod (x^2-ax+1,n)&quot;. This combines a Fermat and Lucas test with a cost of only slightly more than 2 strong pseudoprime tests. This makes it similar to, but faster than, a regular Frobenius test.</p>
<p>There are no known pseudoprimes to this test and extensive computation has shown no counterexamples under &quot;2^50&quot;. This test also has no overlap with the BPSW test, making it a very effective method for adding additional certainty. Performance at 1e12 is about 60% slower than BPSW.</p> <h3>is_frobenius_khashin_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes the Frobenius test of Sergey Khashin, and returns 0 otherwise. The test verifies &quot;n&quot; is not a perfect square, selects the parameter &quot;c&quot; as the smallest odd prime such that &quot;(c|n)=-1&quot;, then verifies that &quot;(1+D)^n = (1-D) mod n&quot; where &quot;D = sqrt(c) mod n&quot;.</p>
<p>There are no known pseudoprimes to this test and Khashin (2018) shows there are no counterexamples under &quot;2^64&quot;. Performance at 1e12 is about 40% slower than BPSW.</p> <h3>miller_rabin_random</h3>
<p>Given an integer &quot;n&quot; and a positive integer &quot;k&quot;, returns 1 if &quot;n&quot; is positive and passes &quot;k&quot; Miller-Rabin tests using uniform random bases selected between 2 and &quot;n-2&quot;.</p>
<p>This should not be used in place of &quot;is_prob_prime&quot;, &quot;is_prime&quot;, or &quot;is_provable_prime&quot;. Those functions will be faster and provide better results than running &quot;k&quot; Miller-Rabin tests. This function can be used if one wants more assurances for non-proven primes, such as for cryptographic uses where the size is large enough that proven primes are not desired.</p> <h3>is_prob_prime</h3>
<pre>  my $prob_prime = is_prob_prime($n);
  # Returns 0 (composite), 2 (prime), or 1 (probably prime)
</pre>
<p>Given an integer &quot;n&quot;, returns 0 (composite), 2 (definitely prime), or 1 (probably prime).</p>
<p>For 64-bit input (native or bignum), this uses either a deterministic set of Miller-Rabin tests (1, 2, or 3 tests) or a strong BPSW test consisting of a single base-2 strong probable prime test followed by a strong Lucas test. This has been verified with Jan Feitsma's 2-PSP database to produce no false results for 64-bit inputs. Hence the result will always be 0 (composite) or 2 (prime).</p>
<p>For inputs larger than &quot;2^64&quot;, an extra-strong Baillie-PSW primality test is performed (also called BPSW or BSW). This is a probabilistic test, so only 0 (composite) and 1 (probably prime) are returned. There is a possibility that composites may be returned marked prime, but since the test was published in 1980, not a single BPSW pseudoprime has been found, so it is extremely likely to be prime. While we believe (Pomerance 1984) that an infinite number of counterexamples exist, there is a weak conjecture (Martin) that none exist under 10000 digits.</p> <h3>is_bpsw_prime</h3>
<p>Given an integer &quot;n&quot;, returns 0 (composite), 2 (definitely prime), or 1 (probably prime), using the BPSW primality test (extra-strong variant). Normally one of the &quot;is_prime&quot; in Math::Prime::Util or &quot;is_prob_prime&quot; in Math::Prime::Util functions will suffice, but those functions do pre-tests to find easy composites. If you know this is not necessary, then calling &quot;is_bpsw_prime&quot; may save a small amount of time.</p> <h3>is_provable_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_provable_prime($n) == 2;
</pre>
<p>Given an integer &quot;n&quot;, returns 0 (composite), 2 (definitely prime), or 1 (probably prime). This gives it the same return values as &quot;is_prime&quot; and &quot;is_prob_prime&quot;. Note that numbers below 2^64 are considered proven by the deterministic set of Miller-Rabin bases or the BPSW test. Both of these have been tested for all small (64-bit) composites and do not return false positives.</p>
<p>Using the Math::Prime::Util::GMP module is <b>highly recommended</b> for doing primality proofs, as it is much, much faster. The pure Perl code is just not fast for this type of operation, nor does it have the best algorithms. It should suffice for proofs of up to 40 digit primes, while the latest MPU::GMP works for primes of hundreds of digits (thousands with an optional larger polynomial set).</p>
<p>The pure Perl implementation uses theorem 5 of BLS75 (Brillhart, Lehmer, and Selfridge's 1975 paper), an improvement on the Pocklington-Lehmer test. This requires &quot;n-1&quot; to be factored to &quot;(n/2)^(1/3))&quot;. This is often fast, but as &quot;n&quot; gets larger, it takes exponentially longer to find factors.</p>
<p>Math::Prime::Util::GMP implements both the BLS75 theorem 5 test as well as ECPP (elliptic curve primality proving). It will typically try a quick &quot;n-1&quot; proof before using ECPP. Certificates are available with either method. This results in proofs of 200-digit primes in under 1 second on average, and many hundreds of digits are possible. This makes it significantly faster than Pari 2.1.7's &quot;is_prime(n,1)&quot; which is the default for Math::Pari.</p> <h3>prime_certificate</h3>
<pre>  my $cert = prime_certificate($n);
  say verify_prime($cert) ? &quot;proven prime&quot; : &quot;not prime&quot;;
</pre>
<p>Given an integer &quot;n&quot;, returns a primality certificate as a multi-line string. If we could not prove &quot;n&quot; prime, an empty string is returned (&quot;n&quot; may or may not be composite). This may be examined or given to &quot;verify_prime&quot; for verification. The latter function contains the description of the format.</p> <h3>is_provable_prime_with_cert</h3>
<p>Given an integer &quot;n&quot;, returns a two element array containing the result of &quot;is_provable_prime&quot;: <br/> 0 definitely composite <br/> 1 probably prime <br/> 2 definitely prime and a primality certificate like &quot;prime_certificate&quot;. The certificate will be an empty string if the first element is not 2.</p> <h3>verify_prime</h3>
<pre>  my $cert = prime_certificate($n);
  say verify_prime($cert) ? &quot;proven prime&quot; : &quot;not prime&quot;;
</pre>
<p>Given a primality certificate, returns either 0 (not verified) or 1 (verified). Most computations are done using pure Perl with Math::BigInt, so you probably want to install and use Math::BigInt::GMP, and ECPP certificates will be faster with Math::Prime::Util::GMP for its elliptic curve computations.</p>
<p>If the certificate is malformed, the routine will carp a warning in addition to returning 0. If the &quot;verbose&quot; option is set (see &quot;prime_set_config&quot;) then if the validation fails, the reason for the failure is printed in addition to returning 0. If the &quot;verbose&quot; option is set to 2 or higher, then a message indicating success and the certificate type is also printed.</p>
<p>A certificate may have arbitrary text before the beginning (the primality routines from this module will not have any extra text, but this way verbose output from the prover can be safely stored in a certificate). The certificate begins with the line:</p>

<pre>  [MPU - Primality Certificate]
</pre>
<p>All lines in the certificate beginning with &quot;#&quot; are treated as comments and ignored, as are blank lines. A version number may follow, such as:</p>

<pre>  Version 1.0
</pre>
<p>For all inputs, base 10 is the default, but at any point this may be changed with a line like:</p>

<pre>  Base 16
</pre>
<p>where allowed bases are 10, 16, and 62. This module will only use base 10, so its routines will not output Base commands.</p>
<p>Next, we look for (using &quot;100003&quot; as an example):</p>

<pre>  Proof for:
  N 100003
</pre>
<p>where the text &quot;Proof for:&quot; indicates we will read an &quot;N&quot; value. Skipping comments and blank lines, the next line should be &quot;N &quot; followed by the number.</p>
<p>After this, we read one or more blocks. Each block is a proof of the form:</p>

<pre>  If Q is prime, then N is prime.
</pre>
<p>Some of the blocks have more than one Q value associated with them, but most only have one. Each block has its own set of conditions which must be verified, and this can be done completely self-contained. That is, each block is independent of the other blocks and may be processed in any order. To be a complete proof, each block must successfully verify. The block types and their conditions are shown below.</p>
<p>Finally, when all blocks have been read and verified, we must ensure we can construct a proof tree from the set of blocks. The root of the tree is the initial &quot;N&quot;, and for each node (block), all &quot;Q&quot; values must either have a block using that value as its &quot;N&quot; or &quot;Q&quot; must be less than &quot;2^64&quot; and pass BPSW.</p>
<p>Some other certificate formats (e.g. Primo) use an ordered chain, where the first block must be for the initial &quot;N&quot;, a single &quot;Q&quot; is given which is the implied &quot;N&quot; for the next block, and so on. This simplifies validation implementation somewhat, and removes some redundant information from the certificate, but has no obvious way to add proof types such as Lucas or the various BLS75 theorems that use multiple factors. I decided that the most general solution was to have the certificate contain the set in any order, and let the verifier do the work of constructing the tree.</p>
<p>The blocks begin with the text &quot;Type ...&quot; where ... is the type. One or more values follow. The defined types are:</p>
<dl> 
<dt>&quot;Small&quot;</dt> 
<dd> <pre>  Type Small
  N 5791
    </pre> <p>N must be less than 2^64 and be prime (use BPSW or deterministic M-R).</p> </dd> 
<dt>&quot;BLS3&quot;</dt> 
<dd> <pre>  Type BLS3
  N  2297612322987260054928384863
  Q  16501461106821092981
  A  5
    </pre> <p>A simple n-1 style proof using BLS75 theorem 3. This block verifies if: <br/> a Q is odd <br/> b Q &gt; 2 <br/> c Q divides N-1 <br/> . Let M = (N-1)/Q <br/> d MQ+1 = N <br/> e M &gt; 0 <br/> f 2Q+1 &gt; sqrt(N) <br/> g A^((N-1)/2) mod N = N-1 <br/> h A^(M/2) mod N != N-1</p> </dd> 
<dt>&quot;Pocklington&quot;</dt> 
<dd> <pre>  Type Pocklington
  N  2297612322987260054928384863
  Q  16501461106821092981
  A  5
    </pre> <p>A simple n-1 style proof using generalized Pocklington. This is more restrictive than BLS3 and much more than BLS5. This is Primo's type 1, and this module does not currently generate these blocks. This block verifies if: <br/> a Q divides N-1 <br/> . Let M = (N-1)/Q <br/> b M &gt; 0 <br/> c M &lt; Q <br/> d MQ+1 = N <br/> e A &gt; 1 <br/> f A^(N-1) mod N = 1 <br/> g gcd(A^M - 1, N) = 1</p> </dd> 
<dt>&quot;BLS15&quot;</dt> 
<dd> <pre>  Type BLS15
  N  8087094497428743437627091507362881
  Q  175806402118016161687545467551367
  LP 1
  LQ 22
    </pre> <p>A simple n+1 style proof using BLS75 theorem 15. This block verifies if: <br/> a Q is odd <br/> b Q &gt; 2 <br/> c Q divides N+1 <br/> . Let M = (N+1)/Q <br/> d MQ-1 = N <br/> e M &gt; 0 <br/> f 2Q-1 &gt; sqrt(N) <br/> . Let D = LP*LP - 4*LQ <br/> g D != 0 <br/> h Jacobi(D,N) = -1 <br/> . Note: V_{k} indicates the Lucas V sequence with LP,LQ <br/> i V_{m/2} mod N != 0 <br/> j V_{(N+1)/2} mod N == 0</p> </dd> 
<dt>&quot;BLS5&quot;</dt> 
<dd> <pre>  Type BLS5
  N  8087094497428743437627091507362881
  Q[1]  98277749
  Q[2]  3631
  A[0]  11
  ----
    </pre> <p>A more sophisticated n-1 proof using BLS theorem 5. This requires N-1 to be factored only to &quot;(N/2)^(1/3)&quot;. While this looks much more complicated, it really isn't much more work. The biggest drawback is just that we have multiple Q values to chain rather than a single one. This block verifies if:</p>  <pre>  a  N &gt; 2
  b  N is odd
  .  Note: the block terminates on the first line starting with a C&lt;-&gt;.
  .  Let Q[0] = 2
  .  Let A[i] = 2 if Q[i] exists and A[i] does not
  c  For each i (0 .. maxi):
  c1   Q[i] &gt; 1
  c2   Q[i] &lt; N-1
  c3   A[i] &gt; 1
  c4   A[i] &lt; N
  c5   Q[i] divides N-1
  . Let F = N-1 divided by each Q[i] as many times as evenly possible
  . Let R = (N-1)/F
  d  F is even
  e  gcd(F, R) = 1
  . Let s = integer    part of R / 2F
  . Let f = fractional part of R / 2F
  . Let P = (F+1) * (2*F*F + (r-1)*F + 1)
  f  n &lt; P
  g  s = 0  OR  r^2-8s is not a perfect square
  h  For each i (0 .. maxi):
  h1   A[i]^(N-1) mod N = 1
  h2   gcd(A[i]^((N-1)/Q[i])-1, N) = 1
    </pre> </dd> 
<dt>&quot;ECPP&quot;</dt> 
<dd> <pre>  Type ECPP
  N  175806402118016161687545467551367
  A  96642115784172626892568853507766
  B  111378324928567743759166231879523
  M  175806402118016177622955224562171
  Q  2297612322987260054928384863
  X  3273750212
  Y  82061726986387565872737368000504
    </pre> <p>An elliptic curve primality block, typically generated with an Atkin/Morain ECPP implementation, but this should be adequate for anything using the Atkin-Goldwasser-Kilian-Morain style certificates. Some basic elliptic curve math is needed for these. This block verifies if:</p>  <pre>  .  Note: A and B are allowed to be negative, with -1 not uncommon.
  .  Let A = A % N
  .  Let B = B % N
  a  N &gt; 0
  b  gcd(N, 6) = 1
  c  gcd(4*A^3 + 27*B^2, N) = 1
  d  Y^2 mod N = X^3 + A*X + B mod N
  e  M &gt;= N - 2*sqrt(N) + 1
  f  M &lt;= N + 2*sqrt(N) + 1
  g  Q &gt; (N^(1/4)+1)^2
  h  Q &lt; N
  i  M != Q
  j  Q divides M
  .  Note: EC(A,B,N,X,Y) is the point (X,Y) on Y^2 = X^3 + A*X + B, mod N
  .        All values work in affine coordinates, but in theory other
  .        representations work just as well.
  .  Let POINT1 = (M/Q) * EC(A,B,N,X,Y)
  .  Let POINT2 = M * EC(A,B,N,X,Y)  [ = Q * POINT1 ]
  k  POINT1 is not the identity
  l  POINT2 is the identity
    </pre> </dd>
</dl> <h3>is_aks_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_aks_prime($n);
</pre>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes the Agrawal-Kayal-Saxena (AKS) primality test, and returns 0 otherwise. This is a deterministic unconditional primality test which runs in polynomial time for general input.</p>
<p>While this is an important theoretical algorithm, and makes an interesting example, it is hard to overstate just how impractically slow it is in practice. It is not used for any purpose in non-theoretical work, as it is literally <b>millions</b> of times slower than other algorithms. From R.P. Brent, 2010: &quot;AKS is not a practical algorithm. ECPP is much faster.&quot; This module also has ECPP, and indeed it is much faster.</p>
<p>This implementation uses theorem 4.1 from Bernstein (2003). It runs substantially faster than the original, v6 revised paper with Lenstra improvements, or the late 2002 improvements of Voloch and Bornemann. The GMP implementation uses a binary segmentation method for modular polynomial multiplication (see Bernstein's 2007 Quartic paper), which reduces to a single scalar multiplication, at which GMP excels. Because of this, the GMP implementation is likely to be faster once the input is larger than &quot;2^33&quot;.</p> <h3>is_mersenne_prime</h3>
<pre>  say &quot;2^607-1 (M607) is a Mersenne prime&quot; if is_mersenne_prime(607);
</pre>
<p>Given an integer &quot;p&quot;, returns 1 if &quot;p&quot; is positive and the Mersenne number &quot;2^p-1&quot; is prime, and returns 0 otherwise. Since an enormous effort has gone into testing these, a list of known Mersenne primes is used to accelerate this. Beyond the highest sequential Mersenne prime (currently 37,156,667) this performs pretesting followed by the Lucas-Lehmer test.</p>
<p>The Lucas-Lehmer test is a deterministic unconditional test that runs very fast compared to other primality methods for numbers of comparable size, and vastly faster than any known general-form primality proof methods. While this test is fast, the GMP implementation is not nearly as fast as specialized programs such as &quot;prime95&quot;. Additionally, since we use the table for &quot;small&quot; numbers, testing via this function call will only occur for numbers with over 9.8 million digits. At this size, tools such as &quot;prime95&quot; are greatly preferred.</p> <h3>is_ramanujan_prime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and is a Ramanujan prime, and returns 0 otherwise. Therefore, numbers that can be produced by the functions &quot;ramanujan_primes&quot; and &quot;nth_ramanujan_prime&quot; will return 1, while all other numbers will return 0.</p>
<p>There is no simple function for this predicate, so Ramanujan primes through at least &quot;n&quot; are generated, then a search is performed for &quot;n&quot;. This is not efficient for multiple calls.</p> <h3>is_gaussian_prime</h3>
<pre>  say is_gaussian_prime(3,0);  # &quot;2&quot;  :  3   =&gt; 3 mod 4 =&gt; prime
  say is_gaussian_prime(1,1);  # &quot;2&quot;  :  1+i =&gt; norm 2  =&gt; prime
  say is_gaussian_prime(5,0);  # &quot;0&quot;  :  5   =&gt; 1 mod 4 =&gt; (2+i)(2-i)
</pre>
<p>Given two integers &quot;a&quot; and &quot;b&quot;, returns either 0, 1, or 2 to indicate whether &quot;n = a+bi&quot; is, respectively, a Gaussian composite, probable Gaussian prime, or definite Gaussian prime. This is true if and only if one of:</p>
<dl> 
<dt>&quot;a = 0&quot; and |b| is a prime congruent to 3 modulo 4.</dt> 
 
<dt>&quot;b = 0&quot; and |a| is a prime congruent to 3 modulo 4.</dt> 
 
<dt>&quot;a&quot; and &quot;b&quot; are nonzero and &quot;a^2 + b^2&quot; is prime.</dt> 

</dl> <h3>is_delicate_prime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and is a digitally delicate prime, and returns 0 otherwise. These are numbers which are prime, but changing any single base-10 digit always produces a composite number.</p>
<p>An optional second argument is the base &quot;base&quot; which must be at least 2. This is the base used for changing digits to check for compositeness.</p>
<p>These are variously called &quot;weakly prime&quot; or &quot;digitally delicate prime&quot; numbers. Note that the first digit can be changed to a zero.</p>
<p>Variations not considered here include making changing the first digit restricted to non-zero (OEIS A158124) and allowing leading zero digits to be changed (&quot;widely DDPs&quot;).</p>
<p>This is the OEIS series A050249 &lt;http://oeis.org/A050249&gt;. With different bases, this is OEIS series A186995 &lt;http://oeis.org/A186995&gt;.</p> <h3>is_odd</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is odd and 0 otherwise.</p> <h3>is_even</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is even and 0 otherwise.</p> <h3>is_divisible</h3>
<p>Given integers &quot;n&quot; and &quot;d&quot;, returns 1 if &quot;|n|&quot; is exactly divisible by &quot;|d|&quot;, and 0 otherwise.</p>
<p>This corresponds to the GMP function &quot;mpz_divisible_p&quot;. This includes its semantics with &quot;d=0&quot; which returns 0 unless &quot;n=0&quot;.</p>
<p>More than one divisor can be given, e.g. &quot;is_divisible(1001,2,3,5,7)&quot;, allowing one to test multiple divisors with one call. The result is 1 if &quot;n&quot; is exactly divisible by any of the &quot;d&quot; values, and 0 if it is divisible by none of them.</p> <h3>is_congruent</h3>
<p>Given integers &quot;n&quot;, &quot;c&quot;, and &quot;d&quot;, returns 1 if &quot;n&quot; is congruent to &quot;c&quot; modulo &quot;|d|&quot;, and 0 otherwise.</p>
<p>This corresponds to the GMP function &quot;mpz_congruent_p&quot;. This includes its semantics with &quot;d=0&quot; which returns 0 unless &quot;n=c&quot;.</p> <h3>is_perfect_number</h3>
<p>Given integer &quot;n&quot;, returns 1 if &quot;n&quot; is a positive integer that is the sum of its divisors excluding the number itself, or equivalently a number that is equal to its aliquot sum.</p> <h3>is_power</h3>
<pre>  say &quot;$n is a perfect square&quot; if is_power($n, 2);
  say &quot;$n is a perfect cube&quot; if is_power($n, 3);
  say &quot;$n is a &quot;, is_power($n), &quot;-th power&quot;;
</pre>
<p>Given a single integer input &quot;n&quot;, returns k if &quot;n = r^k&quot; for some integer &quot;r &gt; 1, k &gt; 1&quot;, and 0 otherwise. The k returned is the largest possible. This can be used in a boolean statement to determine if &quot;n&quot; is a perfect power.</p>
<p>If given an integer &quot;n&quot; and a non-negative integer &quot;k&quot;, returns 1 if &quot;n&quot; is a &quot;k-th&quot; power, and 0 otherwise. For example, if &quot;k=2&quot; then this detects perfect squares. Setting &quot;k=0&quot; gives behavior like the first case (the largest root is found and its value is returned).</p>
<p>If a third argument is given, it must be a scalar reference. If &quot;n&quot; is a k-th power, then this will be set to the k-th root of &quot;n&quot;. For example:</p>

<pre>  my $n = 222657534574035968;
  if (my $pow = is_power($n, 0, \my $root)) { say &quot;$n = $root^$pow&quot; }
  # prints:  222657534574035968 = 2948^5
</pre>
<p>This corresponds to Pari/GP's &quot;ispower&quot; function with integer arguments.</p> <h3>is_square</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is a perfect square, and returns 0 otherwise. This is identical to &quot;is_power(n,2)&quot;.</p>
<p>This corresponds to Pari/GP's &quot;issquare&quot; function.</p> <h3>is_sum_of_squares</h3>
<p>Given an integer &quot;n&quot; and an optional positive integer number of squares &quot;k&quot;, returns 1 if &quot;|n|&quot; can be represented as the sum of exactly &quot;k&quot; squares. &quot;k&quot; defaults to 2. All positive integers can be represented by 4 or more squares, so only &quot;k == 2&quot; and &quot;k == 3&quot; are interesting cases.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A001481 &lt;http://oeis.org/A001481&gt;. With &quot;k == 3&quot; this produces the sequence OEIS A000378 &lt;http://oeis.org/A000378&gt;.</p> <h3>is_powerfree</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns 1 if &quot;|n|&quot; has no divisor &quot;d^k&quot;, and returns 0 otherwise. This determines if &quot;|n|&quot; has any k-th (or higher) powers in the prime factorization. &quot;k&quot; defaults to 2.</p>
<p>With &quot;k == 2&quot; this produces the sequence of square-free integers OEIS A005117 &lt;http://oeis.org/A005117&gt;. With &quot;k == 3&quot; this produces the sequence of cube-free integers OEIS A004709 &lt;http://oeis.org/A004709&gt;. With &quot;k == 4&quot; this produces the sequence of biquadrate-free integers OEIS A046100 &lt;http://oeis.org/A046100&gt;.</p> <h3>powerfree_count</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the number of k-powerfree positive integers less than or equal to &quot;n&quot;. &quot;k&quot; defaults to 2.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A013928 &lt;http://oeis.org/A013928&gt;. With &quot;k == 3&quot; this produces the sequence OEIS A060431 &lt;http://oeis.org/A060431&gt;.</p> <h3>nth_powerfree</h3>
<p>Given a non-negative integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the &quot;n&quot;-th k-powerfree number. If &quot;k&quot; is omitted, &quot;k=2&quot; is used. Returns undef if &quot;k&quot; is less than 2 or &quot;n=0&quot;. Returns 1 for &quot;n=1&quot;.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A005117 &lt;http://oeis.org/A005117&gt;. With &quot;k == 3&quot; this produces the sequence OEIS A004709 &lt;http://oeis.org/A004709&gt;.</p> <h3>powerfree_sum</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the sum of k-powerfree positive integers less than or equal to &quot;n&quot;. &quot;k&quot; defaults to 2.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A066779 &lt;http://oeis.org/A066779&gt;.</p> <h3>powerfree_part</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the k-powerfree part of &quot;n&quot;. This is done via removing &quot;excess&quot; powers, i.e. in the prime factorization of &quot;n&quot;, we reduce any exponents &quot;E&quot; from &quot;P^E&quot; to &quot;P^(E % k)&quot;. Alternately we can say all k-th powers are divided out. &quot;k&quot; defaults to 2.</p>
<p>When &quot;k == 2&quot;, this is also sometimes called core(n). It is the unique square-free integer &quot;d&quot; such that &quot;n/d&quot; is a square.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A007913 &lt;http://oeis.org/A007913&gt;. With &quot;k == 3&quot; this produces the sequence OEIS A050985 &lt;http://oeis.org/A050985&gt;.</p>
<p>With &quot;k == 2&quot; (the default), this corresponds to Pari/GP's &quot;core&quot; function and Sage's &quot;squarefree_part&quot; function.</p> <h3>powerfree_part_sum</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the sum of k-powerfree parts of all positive integers &quot;&lt;= n&quot;. This is equivalent to</p>

<pre>    vecsum(map { powerfree_part($_,$k) } 1..$n)
</pre>
<p>but substantially faster.</p>
<p>With &quot;k == 2&quot; this produces the sequence OEIS A069891 &lt;http://oeis.org/A069891&gt;.</p> <h3>squarefree_kernel</h3>
<p>Given an integer &quot;n&quot;, returns the square-free kernel of &quot;n&quot;. This is also known as the integer radical. It is the largest square-free divisor of &quot;n&quot;, which is also the product of the distinct primes dividing &quot;n&quot;.</p>
<p>We choose to accept negative inputs, with the result matching the input sign.</p>
<p>This is the OEIS series A007947 &lt;http://oeis.org/A007947&gt;.</p> <h3>sqrtint</h3>
<p>Given a non-negative integer input &quot;n&quot;, returns the integer square root. For native integers, this is equal to &quot;int(sqrt(n))&quot;.</p>
<p>This corresponds to Pari/GP's &quot;sqrtint&quot; function.</p> <h3>rootint</h3>
<p>Given a non-negative integer &quot;n&quot; and positive exponent &quot;k&quot;, return the integer k-th root of &quot;n&quot;. This is the largest integer &quot;r&quot; such that &quot;r^k &lt;= n&quot;.</p>
<p>If a third argument is present, it must be a scalar reference. It will be set to &quot;r^k&quot;.</p>
<p>Technically if &quot;n&quot; is negative and &quot;k&quot; is odd, the root exists and is equal to &quot;sign(n) * |rootint(abs(n),k)&quot;. It was decided to follow the behavior of Pari/GP and Math::BigInt and disallow negative &quot;n&quot;.</p>
<p>This corresponds to Pari/GP's &quot;sqrtnint&quot; function.</p> <h3>logint</h3>
<pre>  say &quot;decimal digits: &quot;, 1+logint($n, 10);
  say &quot;digits in base 12: &quot;, 1+logint($n, 12);
  my $be; my $e = logint(1000, 2, \$be);
  say &quot;largest power of 2 less than or equal to 1000:  2^$e = $be&quot;;
</pre>
<p>Given a non-zero positive integer &quot;n&quot; and an integer base &quot;b&quot; greater than 1, returns the largest integer &quot;e&quot; such that &quot;b^e &lt;= n&quot;.</p>
<p>If a third argument is present, it must be a scalar reference. It will be set to &quot;b^e&quot;.</p>
<p>This corresponds to Pari/GP's &quot;logint&quot; function.</p> <h3>lshiftint</h3>
<p>Given an integer &quot;n&quot; and an optional integer number of bits &quot;k&quot;, perform a left shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to multiplying by &quot;2^k&quot;.</p>
<p>With negative &quot;n&quot;, this behaves as described above. This is similar to how Perl behaves with &quot;use integer&quot; or &quot;use bigint&quot;, but raw Perl coerces the argument into an unsigned before left shifting, which is unlikely to ever be what is wanted.</p>
<p>If &quot;k&quot; is negative, a right shift is performed by &quot;|k|&quot; bits.</p>
<p>This corresponds to Pari/GP's &quot;shift&quot; function with a positive number of bits, and Mathematica's &quot;BitShiftLeft&quot; function.</p> <h3>rshiftint</h3>
<p>Given an integer &quot;n&quot; and an optional integer number of bits &quot;k&quot;, perform a right shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to truncated division by &quot;2^k&quot;.</p>
<p>With a negative &quot;n&quot;, the result is equal to &quot;-rshiftint(-n,k)&quot;. This means it is not &quot;arithmetic right shift&quot; or &quot;logical right shift&quot; as commonly used with fixed-width registers in a particular bit format, but instead treated as sign and magnitude, where the magnitude is right shifted.</p>
<p>If &quot;k&quot; is negative, a left shift is performed by &quot;|k|&quot; bits.</p>
<p>For an interesting discussion of arithmetic right shift, see Guy Steele's 1977 article &quot;Arithmetic Shift Considered Harmful&quot;.</p>
<p>This corresponds to Pari/GP's &quot;shift&quot; function with a negative number of bits, and Mathematica's &quot;BitShiftRight&quot; function. The result is equal to dividing by the power of 2 using &quot;tdivrem&quot; or GMP's &quot;mpz_tdiv_q_2exp&quot;.</p> <h3>rashiftint</h3>
<p>Given an integer &quot;n&quot; and an optional integer number of bits &quot;k&quot;, perform a signed arithmetic right shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to floor division by &quot;2^k&quot;.</p>
<p>If &quot;k&quot; is negative, a left shift is performed by &quot;|k|&quot; bits.</p>
<p>For non-negative &quot;n&quot;, this is always equal to &quot;rshiftint&quot;. With negative arguments it is similar to Math::BigInt#brsft, Python, and Java's BigInteger, which use floor division by &quot;2^k&quot;. The result is equal to dividing by the power of 2 using &quot;divint&quot; or GMP's &quot;mpz_fdiv_q_2exp&quot;.</p> <h3>signint</h3>
<p>Given an integer &quot;n&quot;, returns the sign of &quot;n&quot;. Returns -1, 0, or 1 if &quot;n&quot; is negative, zero, or positive respectively.</p>
<p>This corresponds to Pari/GP's &quot;sign&quot; function, GMP's &quot;mpz_sgn&quot; function, Raku's &quot;sign&quot; method, and Math::BigInt's &quot;sign&quot; method. Some of those extend to non-integers.</p> <h3>cmpint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns -1, 0, or 1 if &quot;a&quot; is respectively less than, equal to, or greater than &quot;b&quot;.</p>
<p>The main value of this is to ensure Perl never silently converts the values to floating point, which can give wrong results, and also avoid having to manually convert everything to bigints.</p>
<p>This corresponds to Pari/GP's &quot;cmp&quot; function, GMP's &quot;mpz_cmp&quot; function, Math::BigInt's &quot;bcmp&quot; method, and Perl's &lt;&lt; &lt;=&gt; &gt;&gt; operator. Prior to version 6.2, GMP could return negative or positive values other than -1 and 1.</p> <h3>addint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a + b&quot;.</p>
<p>These integer arithmetic functions (&quot;addint&quot;, &quot;subint&quot;, &quot;mulint&quot;, &quot;add1int&quot;, &quot;sub1int&quot;, &quot;absint&quot;, &quot;negint&quot;) exist to offer exact integer arithmetic without overflow or NV conversion, while returning native integers when they fit, and bigints only when needed. Other choices include:</p>
<ul> <li><b>Perl native operations.</b> This is fine with small numbers, but once large enough, values will be converted to floating point (NV). This means incorrect results. Values larger than 64-bit are completely unsupported. One might expect &quot;2^53&quot; to be the usual point for &quot;large enough&quot;, but not only is the NV type platform dependent, but very old 64-bit Perl will aggressively convert values to NV starting at &quot;2^49&quot; even with NV being a IEEE-754 double.</li> <li><b>use integer.</b> Gives exact integer math as if we were using &quot;IV&quot; types in C. We are still left with 32-bit versus 64-bit platform differences, being restricted to signed type, and no support for larger values.</li> <li><b>Math::BigInt, Math::GMPz, etc.</b> If one knows large values will be used, this is a good idea. Use bigint objects for all values, and all operations are methods on the objects and give correct results. This is functionally a good solution, but it will be 10 to <b>500</b> times slower as well as more memory.</li>
</ul>
<p>All these functions accept native integers (IV/UV), bigints, and string representations of integers. Results will be in native types if possible, and as objects of the chosen bigint class otherwise. Best performance will still be had by native operations within range, or by using fast classes like Math::GMPz if most operations need it. We give correct behavior while only paying the performance penalty when needed, although there is still some overhead since we are not built into the language like Raku or Python.</p> <h3>subint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a - b&quot;.</p> <h3>add1int</h3>
<p>Given integer &quot;n&quot;, returns &quot;n + 1&quot;.</p> <h3>sub1int</h3>
<p>Given integer &quot;n&quot;, returns &quot;n - 1&quot;.</p> <h3>mulint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a * b&quot;.</p> <h3>powint</h3>
<p>Given an integer &quot;a&quot; and a non-negative integer &quot;b&quot;, returns &quot;a^b&quot;. &quot;0^0&quot; will return 1.</p>
<p>The exponent &quot;b&quot; is converted into an unsigned long.</p> <h3>divint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the quotient &quot;a / b&quot;.</p>
<p>Floor division is used, so q is rounded towards &quot;-inf&quot; and the remainder has the same sign as the divisor &quot;b&quot;. This is the same as modern &quot;bdiv&quot; in Math::BigInt, GMP &quot;fdiv&quot; functions, and Python's integer division.</p>
<p>For negative inputs, this will not be identical to native Perl division, which oddly uses a truncated quotient and floored remainder. More importantly, consistent and correct 64-bit integer division in Perl is problematic.</p>
<p>Pari/GP's &quot;\\&quot; integer division operator uses Euclidean division, which matches their &quot;divrem&quot; function. Our &quot;divint&quot; and &quot;modint&quot; operators both use floor division, which matches Raku and Python. We also have Euclidean, truncated, and ceiling division available via &quot;divrem&quot;, &quot;tdivrem&quot;, and &quot;cdivrem&quot; respectively.</p> <h3>modint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the modulo &quot;a % b&quot;.</p>

<pre>    r = a - b * floor(a / b)
</pre>
<p>Floor division is used, so q is rounded towards &quot;-inf&quot; and r has the same sign as the divisor &quot;b&quot;. This is the same as modern &quot;bmod&quot; in Math::BigInt and the GMP &quot;fdiv&quot; functions.</p>
<p>Like with &quot;divint&quot;, we use floor division, while Pari/GP uses Euclidean for their &quot;%&quot; integer remainder operator.</p> <h3>cdivint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the quotient &quot;a / b&quot;.</p>
<p>Ceiling division is used, so q is rounded towards &quot;+inf&quot; and the remainder has the opposite sign as the divisor &quot;b&quot;.</p> <h3>divrem</h3>
<pre>    my($quo, $rem) = divrem($a, $b);
</pre>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the Euclidean quotient and the Euclidean remainder. The remainder is always non-negative (&quot;0 &lt;= r &lt; |b|&quot;), and the quotient is chosen to satisfy &quot;a = b*q + r&quot;.</p>
<p>This corresponds to Pari/GP's &quot;divrem&quot; function. There is no explicit function in Math::BigInt that gives this division method for signed inputs.</p> <h3>tdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the truncated quotient and the truncated remainder.</p>
<p>The resulting pair will match &quot;btdiv&quot; in Math::BigInt and &quot;btmod&quot; in Math::BigInt. This matches C99 &quot;truncation toward zero&quot; semantics as well.</p> <h3>fdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the floored quotient and the floored remainder. The results will match the individual &quot;divint&quot; and &quot;modint&quot; functions, since they also use floored division.</p>
<p>This corresponds to Python's builtin &quot;divmod&quot; function, and Raku's builtin &quot;div&quot; and &quot;mod&quot; functions. The resulting pair will match &quot;bdiv&quot; in Math::BigInt and &quot;bmod&quot; in Math::BigInt.</p> <h3>cdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the ceiling quotient (rounded towards &quot;+inf&quot;) and the ceiling remainder. The remainder has the opposite sign from the divisor &quot;b&quot;. This allows one to perform division with rounding up.</p> <h3>absint</h3>
<p>Given integer &quot;n&quot;, return &quot;|n|&quot;, i.e. the absolute value of &quot;n&quot;.</p> <h3>negint</h3>
<p>Given integer &quot;n&quot;, return &quot;-n&quot;.</p> <h3>lucasu</h3>
<pre>  say &quot;Fibonacci($_) = &quot;, lucasu(1,-1,$_) for 0..100;
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, computes &quot;U_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;. These include the Fibonacci numbers (&quot;1,-1&quot;), the Pell numbers (&quot;2,-1&quot;), the Jacobsthal numbers (&quot;1,-2&quot;), the Mersenne numbers (&quot;3,2&quot;), and more.</p>
<p>Also see &quot;lucasumod&quot; for fast computation mod n.</p>
<p>This corresponds to OpenPFGW's &quot;lucasU&quot; function and gmpy2's &quot;lucasu&quot; function.</p> <h3>lucasv</h3>
<pre>  say &quot;Lucas($_) = &quot;, lucasv(1,-1,$_) for 0..100;
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, computes &quot;V_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;. These include the Lucas numbers (&quot;1,-1&quot;).</p>
<p>Also see &quot;lucasvmod&quot; for fast computation mod n.</p>
<p>This corresponds to OpenPFGW's &quot;lucasV&quot; function and gmpy2's &quot;lucasv&quot; function.</p> <h3>lucasuv</h3>
<pre>  ($U, $V) = lucasuv(1,-2,17); # 17-th Jacobsthal, Jacobsthal-Lucas.
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, computes both &quot;U_k&quot; and &quot;V_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;. Generating both values is typically not much more time than one.</p>
<p>Also see &quot;lucasuvmod&quot; for fast computation mod n.</p> <h3>gcd</h3>
<p>Given a list of integers, returns the greatest common divisor. This is often used to test for coprimality &lt;https://oeis.org/wiki/Coprimality&gt;.</p>
<p>Each input &quot;n&quot; is treated as &quot;|n|&quot;.</p> <h3>lcm</h3>
<p>Given a list of integers, returns the least common multiple. Note that we follow the semantics of Mathematica, Pari, and Raku, re:</p>

<pre>  lcm(0, n) = 0              Any zero in list results in zero return
  lcm(n,-m) = lcm(n, m)      We use the absolute values
  lcm() = 1                  lcm of empty list returns 1
</pre> <h3>gcdext</h3>
<p>Given two integers &quot;x&quot; and &quot;y&quot;, returns &quot;u,v,d&quot; such that &quot;d = gcd(x,y)&quot; and &quot;u*x + v*y = d&quot;. This uses the extended Euclidean algorithm to compute the values satisfying Bézout's Identity.</p>
<p>This corresponds to Pari's &quot;gcdext&quot; function, which was renamed from &quot;bezout&quot; in Pari 2.6. The results will hence match &quot;bezout&quot; in Math::Pari.</p> <h3>chinese</h3>
<pre>  say chinese( [14,643], [254,419], [87,733] );  # 87041638
</pre>
<p>Solves a system of simultaneous congruences using the Chinese Remainder Theorem (with extension to non-coprime moduli). A list of &quot;[a,n]&quot; pairs are taken as input, each representing an equation &quot;x ≡ a mod |n|&quot;. If no solution exists, &quot;undef&quot; is returned. If a solution is returned, the modulus is equal to the lcm of all the given moduli (see &quot;lcm&quot;). In the standard case where all values of &quot;n&quot; are coprime, this is just the product. The &quot;a&quot; values must be integers, while the &quot;n&quot; values must be non-zero integers. Like other mod functions, we use abs(n).</p>
<p>Comparison to similar functions in other software:</p>

<pre>  Math::ModInt::ChineseRemainder:
    cr_combine( mod(a1,m1), mod(a2,m2), ... )
  Pari/GP:
    chinese( [Mod(a1,m1), Mod(a2,m2), ...] )
  Mathematica:
    ChineseRemainder[{a1, a2, ...}, {m1, m2, ...}]
  SAGE:
    crt( [a1,m1], [a2,m2], ... )
    crt(a1,m1,a2,m2,...)
    CRT_list( [a1,a2,...], [m1,m2,...] )
</pre> <h3>chinese2</h3>
<p>Functions like &quot;chinese&quot; but returns two items: the remainder and the modulus. If a solution exists, the second value (the final modulus) is equal to the lcm of the absolute values of all the given moduli.</p>
<p>If no solution exists, both return values will be &quot;undef&quot;.</p> <h3>frobenius_number</h3>
<p>Finds the Frobenius number of a set of positive integers. This is the largest positive integer that cannot be represented as a non-negative linear combination of the input set. Each set element must be positive (all elements greater than zero) and setwise coprime: &quot;gcd(a1,a2,...,an) = 1&quot;.</p>
<p>This is sometimes called the &quot;coin problem&quot;.</p>
<p>This corresponds to Mathematica's &quot;FrobeniusNumber&quot; function. Matching their API, we return -1 if any set element is 1.</p> <h3>vecsum</h3>
<pre>  say &quot;Totient sum 500,000: &quot;, vecsum(euler_phi(0,500_000));
</pre>
<p>Returns the sum of all arguments, each of which must be an integer. This is similar to List::Util's &quot;sum0&quot; in List::Util function, but has a very important difference. List::Util turns all inputs into doubles and returns a double, which will mean incorrect results with large integers. &quot;vecsum&quot; sums (signed) integers and returns the untruncated result.</p>
<p>Processing is done on native integers while possible, including using a 128-bit running sum in the C code.</p> <h3>vecprod</h3>
<pre>  say &quot;Totient product 5,000: &quot;, vecprod(euler_phi(1,5_000));
</pre>
<p>Returns the product of all arguments, each of which must be an integer. This is similar to List::Util's &quot;product&quot; in List::Util function, but keeps all results as integers and automatically switches to bigints if needed.</p> <h3>vecmin</h3>
<pre>  say &quot;Smallest Totient 100k-200k: &quot;, vecmin(euler_phi(100_000,200_000));
</pre>
<p>Returns the minimum of all arguments, each of which must be an integer. This is similar to List::Util's &quot;min&quot; in List::Util function, but has a very important difference. List::Util turns all inputs into doubles and returns a double, which gives incorrect results with large integers. &quot;vecmin&quot; validates and compares all results as integers. The validation step will make it a little slower than &quot;min&quot; in List::Util but this prevents accidental and unintentional use of floats.</p> <h3>vecmax</h3>
<pre>  say &quot;Largest Totient 100k-200k: &quot;, vecmax(euler_phi(100_000,200_000));
</pre>
<p>Returns the maximum of all arguments, each of which must be an integer. This is similar to List::Util's &quot;max&quot; in List::Util function, but has a very important difference. List::Util turns all inputs into doubles and returns a double, which gives incorrect results with large integers. &quot;vecmax&quot; validates and compares all results as integers. The validation step will make it a little slower than &quot;max&quot; in List::Util but this prevents accidental and unintentional use of floats.</p> <h3>vecreduce</h3>
<pre>  say &quot;Count of non-zero elements: &quot;, vecreduce { $a + !!$b } (0,@v);
  my $checksum = vecreduce { $a ^ $b } @{twin_primes(1000000)};
</pre>
<p>Does a reduce operation via left fold. Takes a block and a list as arguments. The block uses the special local variables &quot;a&quot; and &quot;b&quot; representing the accumulation and next element respectively, with the result of the block being used for the new accumulation. No initial element is used, so &quot;undef&quot; will be returned with an empty list.</p>
<p>The interface is exactly the same as &quot;reduce&quot; in List::Util. This was done to increase portability and minimize confusion. See chapter 7 of Higher Order Perl (or many other references) for a discussion of reduce with empty or singular-element lists. It is often a good idea to give an identity element as the first list argument.</p>
<p>While operations like &quot;vecmin&quot;, &quot;vecmax&quot;, &quot;vecsum&quot;, &quot;vecprod&quot;, etc. can be fairly easily done with this function, it will not be as efficient. There are a wide variety of other functions that can be easily made with reduce, making it a useful tool.</p> <h3>vecany</h3>
<p>Returns true if any element of a list satisfies a block. See &quot;vecfirst&quot;.</p> <h3>vecall</h3>
<p>Returns true if all elements of a list satisfy a block. See &quot;vecfirst&quot;.</p> <h3>vecnone</h3>
<p>Returns true if no element of a list satisfies a block. See &quot;vecfirst&quot;.</p> <h3>vecnotall</h3>
<p>Returns true if not all elements of a list satisfy a block. See &quot;vecfirst&quot;.</p> <h3>vecfirst</h3>
<pre>  say &quot;all values are Carmichael&quot; if vecall { is_carmichael($_) } @n;
</pre>
<p>Short circuit evaluations of a block over a list. Takes a block and a list as arguments. The block is called with $_ set to each list element, and evaluation on list elements is done until either all list values have been evaluated or the result condition can be determined. For instance, in the example of &quot;vecall&quot; above, evaluation stops as soon as any value returns false.</p>
<p>The interface is exactly the same as the &quot;any&quot;, &quot;all&quot;, &quot;none&quot;, &quot;notall&quot;, and &quot;first&quot; functions in List::Util. This was done to increase portability and minimize confusion. Unlike other vector functions like &quot;vecmin&quot;, &quot;vecmax&quot;, &quot;vecsum&quot;, etc. there is no added value to using these versus the ones from List::Util. They are here for convenience.</p>
<p>These operations can fairly easily be mapped to &quot;scalar(grep {...} @n)&quot;, but that does not short-circuit and is less obvious.</p> <h3>vecfirstidx</h3>
<pre>  say &quot;first Carmichael is index &quot;, vecfirstidx { is_carmichael($_) } @n;
</pre>
<p>Returns the index of the first element in a list that evaluates to true. Just like vecfirst, but returns the index instead of the value. Returns -1 if the item could not be found.</p>
<p>This interface matches &quot;firstidx&quot; and &quot;first_index&quot; from List::MoreUtils.</p> <h3>vecextract</h3>
<pre>  say &quot;Power set: &quot;, join(&quot; &quot;,vecextract(\@v,$_)) for 0..2**scalar(@v)-1;
  @word = vecextract([&quot;a&quot;..&quot;z&quot;], [15, 17, 8, 12, 4]);
</pre>
<p>Extracts elements from an array reference based on a mask, with the result returned as an array. The mask is either an unsigned integer which is treated as a bit mask, or an array reference containing integer indices.</p>
<p>If the second argument is an integer, each bit set in the mask results in the corresponding element from the array reference to be returned. Bits are read from the right, so a mask of 1 returns the first element, while 5 will return the first and third. The mask may be a bigint.</p>
<p>If the second argument is an array reference, then its elements will be used as zero-based indices into the first array. Duplicate values are allowed and the ordering is preserved. Given that Perl has fully functional array slices in the language, this is for completeness with Pari/GP. These are equivalent:</p>

<pre>    vecextract($aref, $iref);
    @$aref[@$iref];
</pre> <h3>vecuniq</h3>
<pre>  my @vec = vecuniq(1,2,3,2,-10,-100,1);  # returns (1,2,3,-10,-100)
</pre>
<p>Given an array of integers, returns an array with all duplicate entries removed. The original ordering is preserved. All values <b>must</b> be defined.</p>
<p>This is similar to List::Util::uniqint (the integer comparison version of List::Util::uniq). Unlike the more generic List::Util::uniq and List::MoreUtils::XS::uniq, all inputs must be integers. With native integers, our function is 2-10x faster.</p> <h3>vecfreq</h3>
<pre>  # Produce frequency hash:
  my %h = vecfreq(1,2,2,2,3,1,4);   #  (1=&gt;2, 2=&gt;3, 3=&gt;1, 4=&gt;1)
  # Print most common value:
  say vecreduce { $h{$a} &gt; $h{$b} ? $a : $b } keys %h;
</pre>
<p>Given an array of items, returns a hash with each key containing the unique items, with the associated value being the occurrence count in the array.</p>
<p>This is identical to List::MoreUtils::frequency. It is typically faster when given only native integers.</p>
<p>This is very similar to the Pari/GP function &quot;matreduce&quot; for vectors, and to Python's &quot;Counter&quot;.</p> <h3>vecsingleton</h3>
<pre>  my @solo = vecsingleton(1,4,17,1,17,-8);  # (4,-8)
  # Same but slower:
  my %h = vecfreq(@n);
  my @onlyuniqs = grep { $h{$_} == 1 } @n;
</pre>
<p>Given an array of items, returns an array with all entries removed that appear more than once in the list. The original ordering is preserved.</p>
<p>This is identical to List::MoreUtils::singleton. When given only native integers, it is typically 2 to 10x faster.</p> <h3>vecsort</h3>
<pre>  my @sorted = vecsort(1,2,3,2,-10,-100,1);   # returns (-100,-10,1,1,2,2,3)
  my @sorted = vecsort([1,2,3,2,-10,-100,1]); # same
</pre>
<p>Numerically (ascending) sort a list of integers. The input is either a list or a single array reference which holds the list.</p>
<p>All values must be defined and integers. They may be any mix of native IV, native UV, strings, bigints.</p>
<p>Perl's built-in numerical sort can sometimes give incorrect results for typical cases we encounter. Prior to version 5.26 (2017), large 64-bit integers were turned into NV (floating point) types. With all current versions of Perl, strings are turned into NV types even if they are the text of a 64-bit integer.</p>
<p>In scalar context, &quot;vecsort&quot; returns the number of items without sorting (but after input validation). This should be expected and what we typically want. E.g. if we only want the number of divisors, we call in scalar context and get the number without requiring actual sorting. Having the same results from &quot;$x = vecsort(5,6,7)&quot; and &quot;@v = vecsort(5,6,7); $x=@v;&quot; is what we want. This contrasts with Perl's built-in &quot;sort&quot; which in scalar context has <b>undefined</b> behaviour (in all current versions of &quot;perl&quot; it returns undef). In particular this forces all programs to use a workaround if they want to return the results of sorting an array. See Perl 5 issue 12803 &lt;https://github.com/Perl/perl5/issues/12803&gt; for some discussion with no resolution.</p>
<p>Using an array reference as input is slightly faster.</p>
<p>This is almost always faster than Perl's built-in numerical sort: &quot;@a = sort { $a &lt;=&gt; $b } @a&quot;. See the performance section for more information.</p> <h3>vecsorti</h3>
<pre>  my @arr = map { irand } 1..100000;
  vecsorti \@arr;
</pre>
<p>Given an array reference of integers, numerically (ascending) sorts the integers in-place. The array reference is also returned for convenience.</p>
<p>This is more efficient than &quot;vecsort&quot;. Perl's &quot;sort&quot; has this optimization built-in when doing straightforward sorting on non-references.</p> <h3>vecequal</h3>
<pre>  my $is_equal = vecequal( [1,2,-3,[4,5,undef]], [1,2,-3,[4,5,undef]] );
</pre>
<p>Compare two arrays for equality, including nested arrays. The values inside the two input array references must be either an array reference, a scalar, or undef. Simple integers are tested with integer comparison, while other scalars use string comparison.</p>
<p>This is a vector comparison, not set comparison, so ordering is important. For the sake of wider applicability, non-integers are allowed. Types other than integers and strings (e.g. floating point values) are not guaranteed to have consistent results.</p>
<p>No circular reference detection is performed.</p>
<p>Performance with XS is 3x to 100x faster than perl looping or modules like Array::Compare, Data::Cmp, match::smart, List::Compare, and Algorithm::Diff. Those modules have additional functionality so this is not a complete comparison.</p> <h3>vecmex</h3>
<pre>  my $minimum_excluded = vecmex(0,1,2,4,6);  # returns 3
</pre>
<p>Given a list of non-negative integers, returns the smallest non-negative integer that is not in the list. &quot;mex&quot; is short for &quot;minimum excluded&quot;. The list can be seen as a set, and the return value is the minimum of the set complement. Repeated values are allowed in the list.</p>
<p>&quot;vecmex&quot;() = 0. &quot;vecmex&quot;(0,1,2,...,<i>w</i>) = <i>w</i>+1.</p> <h3>vecpmex</h3>
<pre>  my $minimum_excluded = vecpmex(1,2,4,6);  # returns 3
</pre>
<p>Given a list of positive integers, returns the smallest positive integer that is not in the list. &quot;mex&quot; is short for &quot;minimum excluded&quot;. The list can be seen as a set, and the return value is the minimum of the set complement. Repeated values are allowed in the list.</p>
<p>&quot;vecpmex&quot;() = 1. &quot;vecpmex&quot;(1,2,...,<i>w</i>) = <i>w</i>+1.</p> <h3>vecslide</h3>
<pre>  @pairsum = vecslide {$a+$b} 1..5;  # returns (1+2,2+3,3+4,4+5)
  say for vecslide { &quot;$a-&gt;[0] $b-&gt;[1]&quot; }
      ([&quot;hello&quot;,&quot;world&quot;], [&quot;goodbye&quot;,&quot;friends&quot;], [&quot;love&quot;,&quot;hate&quot;]);
  # hello friends
  # goodbye hate
</pre>
<p>Given a code block and a list, calls the code block for each pair in the list, setting the local $a and $b to the values in each pair.</p>
<p>There is no restriction of what the list contains, as seen in the second example.</p>
<p>This is identical to List::MoreUtils::slide.</p> <h3>toset</h3>
<pre>   my $set = toset(52,-6,14,-6,0);  # $set = [-6,0,14,52]
   say &quot;number of elements in set: &quot;,scalar(@$set);
   say &quot;smallest value: &quot;,$set-&gt;[0];
   say &quot;largest value: &quot;,$set-&gt;[-1];
</pre>
<p>Given a list of integers, returns an array reference representing the integer set. The result is numerically sorted with duplicates removed. The input array must only contain integers (signed integers, bigints, objects that evaluate to integers, strings representing integers are all ok). This &quot;set form&quot; is optimal for the set operations.</p>
<p>After the set is in this form, the size of the set is simply the length. Similarly the set minimum and maximum are trivial. All values in the output will be typed as either native integers (IV or UV) or bigints.</p> <h3>setinsert</h3>
<pre>   my $s=[-10..-1,1..10];
   setinsert($s, 0);            # $s is now [-10..10]
   setinsert($s, [5,10,15,20]); # $s is now [-10..10,15,20]
</pre>
<p>Given two array references of integers in set form, inserts all elements of the second set into the first set and returns the number of elements that were inserted.</p>
<p>Given an array reference of integers in set form, followed by zero or more integer scalars (possibly unordered and containing duplicates), inserts all list values into the first set and returns the number of elements that were inserted. This is essentially the same as wrapping the list in &quot;toset&quot; but convenient and possibly more efficient.</p>
<p>This may be viewed as an in-place &quot;setunion&quot;.</p>
<p>The one or two sets (array references) must be in set form (numerically sorted with no duplicates) or the results are undefined.</p> <h3>setremove</h3>
<pre>   my $s=[-10..10];
   setremove($s, 0);            # $s is now [-10..-1,1..10]
   setremove($s, [5,10,15,20]); # $s is now [-10..-1,1..4,6..9]
</pre>
<p>Given two array references of integers in set form, removes all elements of the second set from the first set and returns the number of elements that were removed.</p>
<p>Given an array reference of integers in set form, followed by zero or more integer scalars (possibly unordered and containing duplicates), removes all list values from the first set and returns the number of elements that were removed. This is essentially the same as wrapping the list in &quot;toset&quot; but convenient and possibly more efficient.</p>
<p>This may be viewed as an in-place &quot;setminus&quot;.</p>
<p>The one or two sets (array references) must be in set form (numerically sorted with no duplicates) or the results are undefined.</p> <h3>setinvert</h3>
<pre>   my $s=[-10..10];
   setinvert($s, 0);            # $s is now [-10..-1,1..10]
   setinvert($s, [5,10,15,20]); # $s is now [-10..-1,1..4,6..9,15,20]
</pre>
<p>Given two array references of integers in set form, inverts the containment status in the first set for each element of the second set. That is, for each element of the second set, inserts into the first set if not an element, and removes from the first set if it is an element.</p>
<p>Given an array reference of integers in set form, followed by zero or more integer scalars (possibly unordered and containing duplicates), does the same as if the list was wrapped in &quot;toset&quot;.</p>
<p>An integer value is returned indicating how many values were inserted, minus the number of values deleted.</p>
<p>This may be viewed as an in-place &quot;setdelta&quot;.</p>
<p>The one or two sets (array references) must be in set form (numerically sorted with no duplicates) or the results are undefined.</p> <h3>setcontains</h3>
<pre>   my $has_element = setcontains( [-12,1..20], 15 );
   my $is_subset   = setcontains( [-12,1..20], [-12,5,10,15] );
</pre>
<p>Given two sets (array references of numerically sorted de-duplicated integers), returns either 1 or 0 indicating whether the second argument is a subset of the first set (i.e. if all elements from the second argument are members of the first set).</p>
<p>Given a set and zero or more integers in any form (possibly unordered and can contain duplicates), does the same as if the list was wrapped in &quot;toset&quot;.</p>
<p>If the first array reference is not in set form (numerically sorted with no duplicates, and no string forms), the result is undefined. It is unlikely to give a correct answer. Use &quot;toset&quot; to convert an arbitrary integer list into set form.</p> <h3>setcontainsany</h3>
<pre>  # True if there is any intersection between the two sets
  my $intersects = setcontainsany($set1,$set2);
  my $has_one_of = setcontainsany( [-12,1..20], -14,0,1,100 );  # true
</pre>
<p>Given two sets (array references of numerically sorted de-duplicated integers), returns either 1 or 0 indicating whether <b>any</b> element of the second set is an element of the first set.</p>
<p>Alternately, a set followed by a list of unordered integers will do the same, as if the list was wrapped in &quot;toset&quot;.</p>
<p>There is some functionality duplication, e.g. checking for disjoint sets can be done with any of these:</p>

<pre>  my $dj1 = set_is_disjoint($set1, $set2);
  my $dj2 = scalar(@{setintersect($set1, $set2)}) == 0;
  my $dj3 = !setcontainsany($set1, $set2);
</pre>
<p>This function <b>requires</b> the array reference inputs be in set form or the result is undefined. In return it can be thousands of times faster for large sets.</p> <h3>setbinop</h3>
<pre>  my $sumset = setbinop { $a + $b } [1,2,3], [2,3,4];  # [3,4,5,6,7]
  my $difset = setbinop { $a - $b } [1,2,3], [2,3,4];  # [-3,-2,-1,0,1]
  my $setsum = setbinop { $a + $b } [1,2,3];           # [2,3,4,5,6]
</pre>
<p>Given a code block and two array references containing integers, treats them as integer sets and constructs a new set from applying the cross product to the block. If only one array reference is given, it will be used with itself.</p>
<p>The result will be in set form (numerically sorted, no duplicates). The input sets are not aliased inside the block (modifying $a and $b has no effect outside the block).</p>
<p>This corresponds to Pari's &quot;setbinop&quot; function. Our function uses <b>much</b> less memory, as of Pari 2.18.1.</p> <h3>sumset</h3>
<p>Given two array references of integers, treats them as integer sets and returns the sumset as a set (a sorted de-duplicated array reference).</p>
<p>If only one array reference is given, it will be used for both. It is common to see sumset applied to a single set.</p>
<p>This is equivalent to:</p>

<pre>  my %r;  my @A=(2,4,6,8);  my @B=(3,5,7);
  forsetproduct { $r{vecsum(@_)}=undef; } \@A,\@B;
  my $sumset = [vecsort(keys %r)];
</pre>
<p>or</p>

<pre>  my $sumset1 = setbinop { addint($a,$b) } [1,2,3];
  my $sumset2 = setbinop { addint($a,$b) } [1,2,3], [2,3,4];
</pre>
<p>In Mathematica one can use &quot;Total[Tuples[A,B],{2}]&quot;. In Pari/GP one can use &quot;setbinop((a,b)-&quot;a+b,X,Y)&gt;.</p> <h3>setunion</h3>
<p>Given exactly two array references of integers, treats them as sets and returns the union as a set. The returned set will have all elements that appear in either input set.</p>
<p>This is more efficient if the input is in set form (numerically sorted, no duplicates). The result will be in set form.</p>
<p>This corresponds to Pari's &quot;setunion&quot; function, Mathematica's &quot;Union&quot; function, and Sage's &quot;union&quot; function on Set objects.</p> <h3>setintersect</h3>
<pre>  my $commonset = setintersect($set1,$set2);
  my $is_disjoint = 0 == @$commonset;  # scalar size of the intersection
</pre>
<p>Given exactly two array references of integers, treats them as sets and returns the intersection as a set. The returned set will have all elements that appear in both input sets.</p>
<p>This is more efficient if the input is in set form (numerically sorted, no duplicates). The result will be in set form.</p>
<p>This corresponds to Pari's &quot;setintersect&quot; function, Mathematica's &quot;Intersection&quot; function, and Sage's &quot;intersection&quot; function on Set objects.</p> <h3>setminus</h3>
<p>Given exactly two array references of integers, treats them as sets and returns the difference as a set. The returned set will have all elements that appear in the first set but not in the second.</p>
<p>This is more efficient if the input is in set form (numerically sorted, no duplicates). The result will be in set form.</p>
<p>This corresponds to Pari's &quot;setminus&quot; function, Mathematica's &quot;Complement&quot; function, and Sage's &quot;difference&quot; function on Set objects.</p> <h3>setdelta</h3>
<p>Given exactly two array references of integers, treats them as sets and returns the symmetric difference as a set. The returned set will have all elements that appear in only one of the two input sets.</p>
<p>This is more efficient if the input is in set form (numerically sorted, no duplicates). The result will be in set form.</p>
<p>This corresponds to Pari's &quot;setdelta&quot; function, Mathematica's &quot;SymmetricDifference&quot; function, and Sage's &quot;symmetric_difference&quot; function on Set objects.</p> <h3>is_sidon_set</h3>
<p>Given an array reference of integers, treats it as a set and returns 1 if it is a Sidon set (sometimes called Sidon sequence), and 0 otherwise. To be a Sidon set, all elements must be non-negative and all pair-wise sums a_i + a_j (i &gt;= j) are unique.</p>
<p>All finite Sidon sets are Golomb rulers, and all Golomb rulers are Sidon.</p> <h3>is_sumfree_set</h3>
<p>Given an array reference of integers, treats it as a set and returns 1 if it is a sum-free set, and 0 otherwise. A sum-free set is one where no sum of two elements from the set is equal to any element of the set. That is, the set and its sumset are disjoint.</p> <h3>set_is_disjoint</h3>
<p>Given two array references of integers, treats them as sets and returns 1 if the sets have no elements in common, 0 otherwise.</p>
<p>This corresponds to Mathematica's &quot;DisjointQ&quot; function.</p> <h3>set_is_equal</h3>
<p>Given two array references of integers in set form, returns 1 if the sets have all elements in common, 0 otherwise.</p>
<p>This function works even if the inputs are not sorted. If they are sorted (proper set form) then &quot;vecequal&quot; can be used and is typically much faster.</p> <h3>set_is_subset</h3>
<p>Given two array references of integers in set form, returns 1 if the first set also contains all elements of the second set, 0 otherwise.</p>
<p>The &quot;setcontains&quot; function can be used equivalently, and does not require the second list to be in set form.</p>
<p>This corresponds to Mathematica's &quot;SubsetQ&quot; function (is B a subset of A).</p> <h3>set_is_proper_subset</h3>
<p>Given two array references of integers in set form, returns 1 if the first set also contains all elements of the second set but are not equal, 0 otherwise. The size of the first set must be strictly larger than the second.</p> <h3>set_is_superset</h3>
<p>Given two array references of integers in set form, returns 1 if the second set also contains all elements of the first set, 0 otherwise.</p>
<p>The &quot;setcontains&quot; function can be used equivalently (with reversed arguments).</p> <h3>set_is_proper_superset</h3>
<p>Given two array references of integers in set form, returns 1 if the second set also contains all elements of the first set but are not equal, 0 otherwise. The size of the second set must be strictly larger than the first.</p> <h3>set_is_proper_intersection</h3>
<p>Given two array references of integers in set form, returns 1 if the two sets have at least one element in common, and each of the two sets have at least one element not present in the other set. Returns 0 otherwise.</p> <h3>todigits</h3>
<pre>  say &quot;product of digits of n: &quot;, vecprod(todigits($n));
</pre>
<p>Given an integer &quot;n&quot;, return an array of digits of &quot;|n|&quot;. An optional second integer argument specifies a base (default 10). For example, given a base of 2, this returns an array of binary digits of &quot;n&quot;. An optional third argument specifies a length for the returned array. The result will be either have upper digits truncated or have leading zeros added. This is most often used with base 2, 8, or 16.</p>
<p>The values returned may be read-only. todigits(0) returns an empty array. The base must be at least 2, and is limited to an int. Length must be at least zero and is limited to an int.</p>
<p>This corresponds to Pari's &quot;digits&quot; and &quot;binary&quot; functions, and Mathematica's &quot;IntegerDigits&quot; function.</p> <h3>todigitstring</h3>
<pre>  # arguments are:  input integer, base (optional), truncate (optional)
  say &quot;decimal 456 in hex is &quot;, todigitstring(456, 16);
  say &quot;last 4 bits of $n are: &quot;, todigitstring($n, 2, 4);
</pre>
<p>Similar to &quot;todigits&quot; but returns a string. For bases &lt;= 10, this is equivalent to joining the array returned by &quot;todigits&quot;.</p>
<p>The first argument &quot;n&quot; is the input integer. The sign is ignored. If no other arguments are given, this just returns the string of &quot;n&quot;. An optional second argument is the base &quot;base&quot; which must be between 2 and 36. No prefix such as &quot;0x&quot; will be added, and all bases over 9 use lower case &quot;a&quot; to &quot;z&quot;.</p>
<p>An optional third argument &quot;k&quot; requires the result to be exactly &quot;k&quot; digits. This truncates to the last &quot;k&quot; digits if the result has &quot;k&quot; or fewer digits, or zero extends if the result has more digits.</p>
<p>This corresponds to Mathematica's &quot;IntegerString&quot; function.</p> <h3>fromdigits</h3>
<pre>  say &quot;hex 1c8 in decimal is &quot;, fromdigits(&quot;1c8&quot;, 16);
  say &quot;Base 3 array to number is: &quot;, fromdigits([0,1,2,2,2,1,0],3);
</pre>
<p>This takes either a string or array reference, and an optional base (default 10). With a string, each character will be interpreted as a digit in the given base, with both upper and lower case denoting values 11 through 36. With an array reference, the values indicate the entries in that location, and values larger than the base are allowed (results are carried). The result is a number (either a native integer or a bigint).</p>
<p>This corresponds to Pari's &quot;fromdigits&quot; function and Mathematica's &quot;FromDigits&quot; function.</p> <h3>tozeckendorf</h3>
<pre>  say tozeckendorf(24);                     #  &quot;1000100&quot;
  say fromdigits(tozeckendorf(24),2);       #  68
</pre>
<p>Given a non-negative integer &quot;n&quot;, return the Zeckendorf representation as a binary string. This represents &quot;n&quot; as a sum of nonconsecutive Fibonacci numbers. Each set bit indicates summing the corresponding Fibonacci number, e.g. 24 = 21+3 = F(8)+F(4). F(0)=0 and F(1)=1 are not used. This is sometimes also called Fibbinary or the Fibonacci base.</p>
<p>The restriction that consecutive values are not used (&quot;11&quot; cannot appear) is required to create a unique mapping to the positive integers. A simple greedy algorithm suffices to construct the encoding.</p>

<pre>    say reverse(tozeckendorf($_)).'1'  for  1..20
</pre>
<p>shows the first twenty Fibonacci C1 codes (Fraenkel and Klein, 1996). This is an example of a self-synchronizing variable length code.</p>
<p>This corresponds to Mathematica's &quot;ZeckendorfRepresentation[n]&quot; function. Also see Math::NumSeq::Fibbinary and Data::BitStream::Code::Fibonacci.</p> <h3>fromzeckendorf</h3>
<pre>  say fromzeckendorf(&quot;1000100&quot;);            #  24
  say fromzeckendorf(todigitstring(68,2));  #  24
</pre>
<p>Given a binary string in Zeckendorf representation, return the corresponding integer. The string may not contain anything other than the characters 0 and 1, and must not contain 11. The resulting number is the sum of the Fibonacci numbers in the position starting from the right (The Fibonacci index is offset by two, as F(0)=0 and F(1)=1 are not used).</p> <h3>sumdigits</h3>
<pre>  # Sum digits of primes to 1 million.
  my $s=0; forprimes { $s += sumdigits($_); } 1e6; say $s;
</pre>
<p>Given an input &quot;n&quot;, return the sum of the digits of &quot;n&quot;. Any non-digit characters of &quot;n&quot; are ignored (including negative signs and decimal points). This is similar to the command &quot;vecsum(split(//,$n))&quot; but faster, allows non-positive-integer inputs, and can sum in other bases.</p>
<p>An optional second argument indicates the base of the input number. This defaults to 10, and must be between 2 and 36. Any character that is outside the range 0 to &quot;base-1&quot; will be ignored.</p>
<p>If no base is given and the input number &quot;n&quot; begins with &quot;0x&quot; or &quot;0b&quot; then it will be interpreted as a string in base 16 or 2 respectively.</p>
<p>Regardless of the base, the output sum is a decimal number.</p>
<p>This is similar but not identical to Pari's &quot;sumdigits&quot; function from version 2.8 and later. The Pari/GP function always takes the input as a decimal number, uses the optional base as a base to first convert to, then sums the digits. This can be done with either &quot;vecsum(todigits($n, $base))&quot; or &quot;sumdigits(todigitstring($n,$base))&quot;. &quot;Math::BigInt&quot; version 1.999818 has a similar &quot;digitsum&quot; function.</p> <h3>valuation</h3>
<pre>  say &quot;$n is divisible by 2 &quot;, valuation($n,2), &quot; times.&quot;;
</pre>
<p>Given integer &quot;n&quot; and non-negative integer &quot;k&quot;, returns the number of times &quot;n&quot; is divisible by &quot;k&quot;. This is a very limited version of the algebraic valuation -- here it is just applied to integers.</p>
<p>&quot;k&quot; must be greater than 1. &quot;|n|&quot; is used, &quot;|n| = 0&quot; returns undef, and &quot;|n| = 1&quot; returns zero.</p>
<p>This corresponds to Pari and SAGE's &quot;valuation&quot; function.</p> <h3>hammingweight</h3>
<p>Given an integer &quot;n&quot;, returns the binary Hamming weight of abs(n). This is also called the population count, and is the number of 1s in the binary representation. This corresponds to Pari's &quot;hammingweight&quot; function for &quot;t_INT&quot; arguments.</p> <h3>is_square_free</h3>
<pre>  say &quot;$n has no repeating factors&quot; if is_square_free($n);
</pre>
<p>Given integer &quot;n&quot;, returns 1 if &quot;|n|&quot; has no repeated factor.</p> <h3>is_cyclic</h3>
<p>Given integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and cyclic in the number theory sense, and returns 0 otherwise. A cyclic number &quot;n&quot; has only one group of order &quot;n&quot;. &quot;n&quot; and φ(n) are relatively prime.</p>
<p>This is the OEIS series A003277 &lt;http://oeis.org/A003277&gt;.</p> <h3>is_carmichael</h3>
<pre>  for (1..1e6) { say if is_carmichael($_) } # Carmichaels under 1,000,000
</pre>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and a Carmichael number, and returns 0 otherwise. These are composites that satisfy &quot;b^(n-1) ≡ 1 mod n&quot; for all &quot;1 &lt; b &lt; n&quot; relatively prime to &quot;n&quot;. Alternately Korselt's theorem says these are composites such that &quot;n&quot; is square-free and &quot;p-1&quot; divides &quot;n-1&quot; for all prime divisors &quot;p&quot; of &quot;n&quot;.</p>
<p>For inputs larger than 50 digits after removing very small factors, this uses a probabilistic test since factoring the number could take unreasonably long. The first 150 primes are used for testing. Any that divide &quot;n&quot; are checked for square-free-ness and the Korselt condition, while those that do not divide &quot;n&quot; are used as the pseudoprime base. The chances of a non-Carmichael passing this test are less than &quot;2^-150&quot;.</p>
<p>This is the OEIS series A002997 &lt;http://oeis.org/A002997&gt;.</p> <h3>is_quasi_carmichael</h3>
<p>Given an integer &quot;n&quot;, returns 0 if &quot;n&quot; is negative or not a quasi-Carmichael number, and returns the number of bases otherwise. These are square-free composites that satisfy &quot;p+b&quot; divides &quot;n+b&quot; for all prime factors &quot;p&quot; of &quot;n&quot; and for one or more non-zero integer &quot;b&quot;.</p>
<p>This is the OEIS series A257750 &lt;http://oeis.org/A257750&gt;.</p> <h3>is_semiprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and a semiprime, and returns 0 otherwise. A semiprime is the product of exactly two primes.</p>
<p>The boolean result is the same as &quot;scalar(factor(n)) == 2&quot;, but this function performs shortcuts that can greatly speed up the operation.</p> <h3>is_almost_prime</h3>
<pre>  say is_almost_prime(6,2169229601);  # True if n has exactly 6 factors
</pre>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns 1 if &quot;n&quot; has exactly &quot;k&quot; prime factors, and 0 otherwise. With &quot;k=1&quot;, this is a standard primality test. With &quot;k=2&quot;, this is the same as &quot;is_semiprime&quot;.</p>
<p>Functionally identical but possibly faster than &quot;prime_bigomega(n) == k&quot;.</p> <h3>is_omega_prime</h3>
<pre>  say is_omega_prime(6,2169229601);  # True if n has 6 distinct factors
</pre>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns 1 if &quot;n&quot; has exactly &quot;k&quot; distinct prime factors (not counting multiplicity), and 0 otherwise. With &quot;k=1&quot;, this is the same as &quot;is_prime_power&quot;.</p>
<p>Functionally identical but possibly faster than &quot;prime_omega(n) == k&quot;.</p> <h3>is_chen_prime</h3>
<p>Given non-negative integer &quot;n&quot; return 1 if &quot;n&quot; is a Chen prime. That is, if &quot;n&quot; is prime and &quot;n+2&quot; is either a prime or semi-prime.</p> <h3>is_fundamental</h3>
<p>Given an integer &quot;d&quot;, returns 1 if &quot;d&quot; is a fundamental discriminant, 0 otherwise. We consider 1 to be a fundamental discriminant.</p>
<p>This is the OEIS series A003658 &lt;http://oeis.org/A003658&gt; (positive) and OEIS series A003657 &lt;http://oeis.org/A003657&gt; (negative).</p>
<p>This corresponds to Pari's &quot;isfundamental&quot; function.</p> <h3>is_totient</h3>
<p>Given an integer &quot;n&quot;, returns 1 if there exists an integer &quot;x&quot; where &quot;euler_phi(x) == n&quot;.</p>
<p>This corresponds to Pari's &quot;istotient&quot; function, though without the optional second argument to return an &quot;x&quot;. Math::NumSeq::Totient also has a similar function.</p>
<p>Also see &quot;inverse_totient&quot; which gives the count or list of values that produce a given totient. This function is more efficient than getting the full count or list.</p> <h3>is_pillai</h3>
<p>Given a non-negative integer &quot;n&quot;, if there exists a &quot;v&quot; where &quot;v! % n == n-1&quot; and &quot;n % v != 1&quot;, then the least &quot;v&quot; is returned. Otherwise 0.</p>
<p>For n prime, non-zero return values give OEIS series A063980 &lt;http://oeis.org/A063980&gt;. The non-zero values returned produce OEIS series A063828 &lt;http://oeis.org/A063828&gt;.</p> <h3>is_polygonal</h3>
<p>Given an integer &quot;x&quot; and a positive integer &quot;s&quot; greater than 2, return 1 if x is an s-gonal number, and return 0 otherwise.</p>
<p>If a third argument is present, it must be a scalar reference. It will be set to n if x is the nth s-gonal number. If the function returns 0, then it will be unchanged.</p>
<p>This corresponds to Pari's &quot;ispolygonal&quot; function.</p> <h3>is_congruent_number</h3>
<p>Given a non-negative integer &quot;n&quot;, returns 1 if &quot;n&quot; is the area of a rational right triangle, and 0 otherwise.</p>
<p>This function answers the <b>congruent number problem</b> using Tunnell's theorem which relies on the Birch Swinnerton-Dyer conjecture. It uses an extensive filter for known non-congruent families, including the works of Bastien (1915), Lagrange (1974), Monsky (1990), Serf (1991), Iskra (1996), Feng (1996), Reinholz et al. (2013), Cheng and Guo (2018 and 2019), Das and Saikia (2020), and Evink (2021).</p> <h3>cornacchia</h3>
<p>Given non-negative integers &quot;d&quot; and &quot;n&quot;, finds solutions &quot;(x,y)&quot; to the equation &quot;x^2 + d y^2 = n&quot;. &quot;undef&quot; is returned if no solution exists.</p>
<p>In the case of &quot;n&quot; a prime, this is done using Cornacchia's algorithm.</p>
<p>For non-prime &quot;n&quot;, we use a combination of Cornacchia-Smith on all roots, as well as a loop to find solutions in the harder cases. This means we will always return a solution.</p>
<p>There will often be multiple solutions, but only one is returned.</p> <h3>contfrac</h3>
<pre>  my @CF = contfrac(415,93);
  # CF = (4,2,6,7)  =&gt;  4+(1/(2+1/(6+1/7))) = 415/93
  #                     ^     ^    ^   ^
</pre>
<p>Given an integer &quot;n&quot; and a positive integer &quot;d&quot;, returns a list with the simple continued fraction representation of the rational &quot;n / d&quot;.</p>
<p>This corresponds to a subset of Pari's &quot;contfrac&quot; function, Mathematica's &quot;ContinuedFraction[n/d]&quot; function, and Sage's &quot;continued_fraction&quot; function.</p> <h3>from_contfrac</h3>
<pre>  my($N,$D) = from_contfrac(4,2,6,7);  # N = 415, D = 93
</pre>
<p>Given an array of integers representing the simple continued fraction, returns the rational &quot;n / d&quot; as two integers.</p>
<p>The first input value represents the whole part, and may be zero or negative. All successive input values must be non-negative and non-zero.</p>
<p>This corresponds to a subset of Pari's &quot;contfracpnqn&quot; function, Mathematica's &quot;FromContinuedFraction[list]&quot; function, and one value of Sage's convergent(n) method.</p> <h3>next_calkin_wilf</h3>
<pre>  ($n,$d) = next_calkin_wilf($n,$d);
</pre>
<p>Given two positive coprime integers &quot;n&quot; and &quot;d&quot; representing the rational &quot;n / d&quot;, returns the next value in the breadth-first traversal of the Calkin-Wilf tree of rationals as a two-element list.</p>
<p>The Calkin-Wilf tree has an entry for all positive rationals in lowest form, with each one appearing only once. While it is not a binary search tree over the positive rationals like the Stern-Brocot tree, it is more efficient to traverse in both depth and breadth order.</p>
<p>This corresponds to Julia's Nemo &quot;next_calkin_wilf&quot; function.</p>
<p>This can efficiently iterate through OEIS series A002487 &lt;http://oeis.org/A002487&gt;.</p> <h3>next_stern_brocot</h3>
<pre>  ($n,$d) = next_stern_brocot($n,$d);
</pre>
<p>Given two positive coprime integers &quot;n&quot; and &quot;d&quot; representing the rational &quot;n / d&quot;, returns the next value in the breadth-first traversal of the Stern-Brocot tree of rationals as a two-element list.</p>
<p>The Stern-Brocot tree has an entry for all positive rationals in lowest form, with each one appearing only once. Read left-to-right on each row, the numbers appear in ascending order. It is a binary search tree over the positive rationals (this was exactly Brocot's motivation). It is not as efficient as &quot;next_calkin_wilf&quot;.</p>
<p>This produces OEIS series A007305 &lt;http://oeis.org/A007305&gt; (numerators) and OEIS series A047679 &lt;http://oeis.org/A047679&gt; (denominators).</p> <h3>calkin_wilf_n</h3>
<pre>  my $idx = calkin_wilf_n($n,$d);
</pre>
<p>Given two positive coprime integers &quot;n&quot; and &quot;d&quot; representing the rational &quot;n / d&quot;, returns the index in the breadth-first traversal of the Calkin-Wilf tree of rationals.</p>
<p>This corresponds to the &quot;xy_to_n&quot; method in Math::PlanePath::RationalsTree with &quot;tree_type =&quot; 'CW'&gt;.</p> <h3>stern_brocot_n</h3>
<pre>  my $idx = stern_brocot_n($n,$d);
</pre>
<p>Given two positive coprime integers &quot;n&quot; and &quot;d&quot; representing the rational &quot;n / d&quot;, returns the index in the breadth-first traversal of the Stern-Brocot tree of rationals.</p>
<p>This corresponds to the &quot;xy_to_n&quot; method in Math::PlanePath::RationalsTree with &quot;tree_type =&quot; 'SB'&gt;.</p> <h3>nth_calkin_wilf</h3>
<pre>  ($n,$d) = nth_calkin_wilf($idx);
</pre>
<p>Given a positive integer &quot;i&quot;, returns the rational in the corresponding index in the breadth-first traversal of the Calkin-Wilf tree of rationals.</p>
<p>This corresponds to the &quot;n_to_xy&quot; method in Math::PlanePath::RationalsTree with &quot;tree_type =&quot; 'CW'&gt;.</p> <h3>nth_stern_brocot</h3>
<pre>  ($n,$d) = nth_stern_brocot($idx);
</pre>
<p>Given a positive integer &quot;i&quot;, returns the rational in the corresponding index in the breadth-first traversal of the Stern-Brocot tree of rationals.</p>
<p>This corresponds to the &quot;n_to_xy&quot; method in Math::PlanePath::RationalsTree with &quot;tree_type =&quot; 'SB'&gt;.</p> <h3>nth_stern_diatomic</h3>
<pre>  $n = nth_stern_diatomic($idx);
</pre>
<p>Given a non-negative integer &quot;i&quot;, returns the &quot;i&quot;-th Stern diatomic number. This is sometimes called fusc(i) (Dijkstra), Stern's diatomic series, or the Stern-Brocot sequence. The latter can be easily confused with the Stern-Brocot tree.</p>
<p>This corresponds to Sidef's &quot;fusc&quot; function. See also &quot;next_calkin_wilf&quot; where the sequence of numerators generates this sequence.</p>
<p>This produces OEIS series A002487 &lt;http://oeis.org/A002487&gt;.</p> <h3>farey</h3>
<pre>  #    F[3] = 0/1  1/3  1/2  2/3  1/1
  #
  say scalar farey(3);   #  5
  my @F3 = farey(3);     #  ([0,1], [1,3], [1,2], [2,3], [1,1])
  my $F33 = farey(3,3);  #  [2/3] = $F3[3]
  # Print the list in readable form
  say join &quot; &quot;,map { join &quot;/&quot;,@$_ } farey(3);
</pre>
<p>Given a single positive integer &quot;n&quot; returns the Farey sequence of order &quot;n&quot;. In scalar context, returns the length without computing terms. In array context, returns a list with each rational as a 2-entry array reference.</p>
<p>Given two values: a positive integer &quot;n&quot; and a non-negative integer &quot;k&quot;, returns the &quot;k-th&quot; entry of the order &quot;n&quot; Farey sequence. The index starts at zero so it matches using the full list as an array. If &quot;k&quot; is larger than the number of entries, undef is returned.</p>
<p>This corresponds to Mathematica's &quot;FareySequence&quot; function (their two argument version is 1-based rather than 0-based).</p>
<p>The lengths are OEIS series A005728 &lt;http://oeis.org/A005728&gt;. The numerators are OEIS series A006842 &lt;http://oeis.org/A006842&gt;. The denominators are OEIS series A006843 &lt;http://oeis.org/A006843&gt;.</p> <h3>next_farey</h3>
<pre>  my $next = next_farey(9,[5,9]);  # returns [4,7]
</pre>
<p>Given a positive integer &quot;n&quot; and a 2-element array reference containing a non-negative integer &quot;p&quot; and a positive integer &quot;q&quot;, returns the next rational appearing after &quot;p/q&quot; in the order &quot;n&quot; Farey sequence. Returns undef if &quot;p/q&quot; is greater than or equal to one.</p> <h3>farey_rank</h3>
<pre>  my $rank = farey_rank(9,[5,9]);  # returns 15
</pre>
<p>Given a positive integer &quot;n&quot; and a 2-element array reference containing a non-negative integer &quot;p&quot; and a positive integer &quot;q&quot;, returns the number of rationals less than &quot;p/q&quot; in the order &quot;n&quot; Farey sequence. The given fraction does not need to be an entry in the sequence, nor does it need to be in reduced form.</p>
<p>A unit fraction will return the totient sum of &quot;n&quot;. Any fraction greater than one will return the length of the order &quot;n&quot; sequence, as expected.</p>
<p>Many OEIS sequences can be produced from this, including OEIS series A005728 &lt;http://oeis.org/A005728&gt; (&lt;= 1), OEIS series A049806 &lt;http://oeis.org/A049806&gt; (&lt;= 1/2), OEIS series A049807 &lt;http://oeis.org/A049807&gt; (&lt;= 1/3), OEIS series A049808 &lt;http://oeis.org/A049808&gt; (&lt;= 1/4), ..., OEIS series A049805 &lt;http://oeis.org/A049805&gt; (&lt;= 1/k),</p> <h3>prime_bigomega</h3>
<pre>  say &quot;$n has &quot;, prime_bigomega($n), &quot; total factors&quot;;
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns Ω(|n|), the prime Omega function. This is the total number of prime factors of &quot;n&quot; including multiplicities. The result is identical to &quot;scalar(factor($n))&quot;. The return value is a read-only constant.</p>
<p>This corresponds to Pari's &quot;bigomega&quot; function and Mathematica's &quot;PrimeOmega[n]&quot; function.</p> <h3>prime_omega</h3>
<pre>  say &quot;$n has &quot;, prime_omega($n), &quot; distinct factors&quot;;
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns ω(|n|), the prime omega function. This is the number of distinct prime factors of &quot;n&quot;. The result is identical to &quot;scalar(factor_exp($n))&quot;. The return value is a read-only constant.</p>
<p>This corresponds to Pari's &quot;omega&quot; function and Mathematica's &quot;PrimeNu[n]&quot; function.</p> <h3>moebius</h3>
<pre>  say &quot;$n is square free&quot; if moebius($n) != 0;
  $sum += moebius($_) for (1..200); say &quot;Mertens(200) = $sum&quot;;
  say &quot;Mertens(2000) = &quot;, vecsum(moebius(0,2000));
</pre>
<p>Given a single integer &quot;n&quot;, returns μ(|n|), the Möbius function (also known as the Moebius, Mobius, or MoebiusMu function). This function is 1 if &quot;n = 1&quot;, 0 if &quot;n&quot; is not square-free (i.e. &quot;n&quot; has a repeated factor), and &quot;(-1)^t&quot; if &quot;n&quot; is a product of &quot;t&quot; distinct primes. This is an important function in prime number theory. Like SAGE, we define &quot;moebius(0) = 0&quot; for convenience.</p>
<p>If given two integers &quot;low&quot; and &quot;high&quot;, they define a range, and the function returns an array with the value of the Möbius function for every &quot;|n|&quot; from &quot;low&quot; to &quot;high&quot; inclusive. Large values of &quot;high&quot; will result in a lot of memory use. The algorithm used for ranges is Deléglise and Rivat (1996) algorithm 4.1, which is a segmented version of Lioen and van de Lune (1994) algorithm 3.2.</p>
<p>Negative ranges are possible, e.g. &quot;moebius(-30,-20)&quot; will return moebius(|n|) for -30, -29, -28, ..., -20.</p>
<p>The return values are read-only constants. This should almost never come up, but it means trying to modify aliased return values will cause an exception (modifying the returned scalar or array is fine).</p> <h3>mertens</h3>
<pre>  say &quot;Mertens(10M) = &quot;, mertens(10_000_000);   # = 1037
</pre>
<p>Given a non-negative integer &quot;n&quot;, return M(n), the Mertens function. This function is defined as &quot;sum(moebius(1..n))&quot;, but calculated more efficiently for large inputs. For example, computing Mertens(100M) takes:</p>

<pre>   time    approx mem
     0.01s     0.1MB   mertens(100_000_000)
     1.3s    880MB     vecsum(moebius(1,100_000_000))
    16s        0MB     $sum += moebius($_) for 1..100_000_000
</pre>
<p>The summation of individual terms via factoring is quite expensive in time, though uses O(1) space. Using the range version of moebius is much faster, but returns a 100M element array which, even though they are shared constants, is not good for memory at this size. In comparison, this function will generate the equivalent output via a sieving method that is relatively memory frugal and very fast. The current method is a simple &quot;n^1/2&quot; version of Deléglise and Rivat (1996), which involves calculating all moebius values to &quot;n^1/2&quot;, which in turn will require prime sieving to &quot;n^1/4&quot;.</p>
<p>Various algorithms exist for this, using differing quantities of μ(n). The simplest way is to efficiently sum all &quot;n&quot; values. Benito and Varona (2008) show a clever and simple method that only requires &quot;n/3&quot; values. Deléglise and Rivat (1996) describe a segmented method using only &quot;n^1/3&quot; values. The current implementation does a simple non-segmented &quot;n^1/2&quot; version of their method. Kuznetsov (2011) gives an alternate method that he indicates is even faster. Helfgott and Thompson (2020) give a fast method based on advanced prime count algorithms.</p> <h3>euler_phi</h3>
<pre>  say &quot;The Euler totient of $n is &quot;, euler_phi($n);
</pre>
<p>Given a single integer &quot;n&quot;, returns φ(n), the Euler totient function (also called Euler's phi or phi function). This is an arithmetic function which counts the number of positive integers less than or equal to &quot;n&quot; that are relatively prime to &quot;n&quot;.</p>
<p>Given the definition used, &quot;euler_phi&quot; will return 0 for all &quot;n &lt; 1&quot;. This follows the logic used by SAGE. Mathematica and Pari return euler_phi(-n) for &quot;n &lt; 0&quot;. Mathematica returns 0 for &quot;n = 0&quot;, Pari pre-2.6.2 raises an exception, and Pari 2.6.2 and newer returns 2.</p>
<p>If called with two integer arguments &quot;low&quot; and &quot;high&quot;, they define an inclusive range. The function returns a list with the totient of every n from low to high inclusive.</p> <h3>inverse_totient</h3>
<p>In array context, given a non-negative integer &quot;n&quot;, returns the complete list of values &quot;x&quot; where &quot;euler_phi(x) = n&quot;. This can be a memory intensive operation if there are many values.</p>
<p>In scalar context, returns just the count of values. This is faster and uses substantially less memory. The list/scalar distinction is similar to &quot;factor&quot; and &quot;divisors&quot;.</p>
<p>This roughly corresponds to the Maple function &quot;InverseTotient&quot;, and the hidden Mathematica function &quot;EulerPhiInverse&quot;. The algorithm used is from Max Alekseyev (2016).</p> <h3>jordan_totient</h3>
<pre>  say &quot;Jordan's totient J_$k($n) is &quot;, jordan_totient($k, $n);
</pre>
<p>Given non-negative integers &quot;k&quot; and &quot;n&quot;, returns Jordan's k-th totient function for &quot;n&quot;. Jordan's totient is a generalization of Euler's totient, where <br/> &quot;jordan_totient(1,$n) == euler_phi($n)&quot; This counts the number of k-tuples less than or equal to n that form a coprime tuple with n. As with &quot;euler_phi&quot;, 0 is returned for all &quot;n &lt; 1&quot;. This function can be used to generate some other useful functions, such as the Dedekind psi function, where &quot;psi(n) = J(2,n) / J(1,n)&quot;.</p> <h3>sumtotient</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the summatory Euler totient function. This function is defined as &quot;sum(euler_phi(1..n))&quot;, but calculated much more efficiently.</p>
<p>A sub-linear time recursion is implemented, using O(n^2/3) memory. Memory use is restricted so growth becomes approximately linear above &quot;10^13&quot;.</p>
<p>This is OEIS series A002088 &lt;http://oeis.org/A002088&gt;.</p> <h3>ramanujan_sum</h3>
<p>Given two non-negative integers &quot;k&quot; and &quot;n&quot;, returns Ramanujan's sum. This is the sum of the nth powers of the primitive k-th roots of unity.</p>
<p>Note this is not related to Ramanujan summation for divergent series.</p> <h3>exp_mangoldt</h3>
<pre>  say &quot;exp(lambda($_)) = &quot;, exp_mangoldt($_) for 1 .. 100;
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns EXP(Λ(n)), the exponential of the Mangoldt function (also known as von Mangoldt's function). The Mangoldt function is equal to log p if n is prime or a power of a prime, and 0 otherwise. We return the exponential so all results are integers. Hence the return value for &quot;exp_mangoldt&quot; is:</p>

<pre>   p   if n = p^m for some prime p and integer m &gt;= 1
   1   otherwise.
</pre> <h3>liouville</h3>
<p>Given a non-negative integer &quot;n&quot;, returns λ(n), the Liouville function. This is -1 raised to Ω(n) (the total number of prime factors).</p>
<p>This corresponds to Mathematica's &quot;LiouvilleLambda[n]&quot; function. It can be computed in Pari/GP as &quot;(-1)^bigomega(n)&quot;.</p> <h3>sumliouville</h3>
<p>Given a non-negative integer &quot;n&quot;, returns L(n), the summatory Liouville function. This function is defined as &quot;sum(liouville(1..n))&quot;, but calculated much more efficiently.</p>
<p>There are a number of relations to the &quot;mertens&quot; function.</p>
<p>This is OEIS series A002819 &lt;http://oeis.org/A002819&gt;.</p> <h3>chebyshev_theta</h3>
<pre>  say chebyshev_theta(10000);
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns θ(n), the first Chebyshev function. This is the sum of the logarithm of each prime where &quot;p &lt;= n&quot;. Effectively:</p>

<pre>  my $s = 0;  forprimes { $s += log($_) } $n;  return $s;
</pre>
<p>but computed more efficiently and accurately.</p> <h3>chebyshev_psi</h3>
<pre>  say chebyshev_psi(10000);
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns ψ(n), the second Chebyshev function. This is the sum of the logarithm of each prime power where &quot;p^k &lt;= n&quot; for an integer k. Effectively:</p>

<pre>  my $s = 0;  for (1..$n) { $s += log(exp_mangoldt($_)) }  return $s;
</pre>
<p>but computed more efficiently and accurately. We compute it as a Neumaier sum from &quot;k = 1 .. floor(log2(n))&quot; of &quot;chebyshev_theta(n^(1/k))&quot;.</p> <h3>divisor_sum</h3>
<pre>  say &quot;Sum of divisors of $n:&quot;, divisor_sum( $n );
  say &quot;sigma_2($n) = &quot;, divisor_sum($n, 2);
  say &quot;Number of divisors: sigma_0($n) = &quot;, divisor_sum($n, 0);
</pre>
<p>Given a single non-negative integer &quot;n&quot;, returns the sum of the divisors of &quot;n&quot;, including 1 and itself. We return 0 for &quot;n=0&quot;.</p>
<p>An optional second non-negative integer &quot;k&quot; may be given, indicating the sum should use the &quot;k-th&quot; powers of the divisors.</p>
<p>This is known as the sigma function (see Hardy and Wright section 16.7). The API is identical to Pari/GP's &quot;sigma&quot; function, and not dissimilar to Mathematica's &quot;DivisorSigma[k,n]&quot; function. This function is useful for calculating things like aliquot sums, abundant numbers, perfect numbers, etc.</p>
<p>With various &quot;k&quot; values, the results are the OEIS sequences OEIS series A000005 &lt;http://oeis.org/A000005&gt; (&quot;k=0&quot;, number of divisors), OEIS series A000203 &lt;http://oeis.org/A000203&gt; (&quot;k=1&quot;, sum of divisors), OEIS series A001157 &lt;http://oeis.org/A001157&gt; (&quot;k=2&quot;, sum of squares of divisors), OEIS series A001158 &lt;http://oeis.org/A001158&gt; (&quot;k=3&quot;, sum of cubes of divisors), etc.</p>
<p>The second argument may also be a code reference, which is called for each divisor and the results are summed. This allows computation of other functions, but will be less efficient than using the numeric second argument. This corresponds to Pari/GP's &quot;sumdiv&quot; function.</p>
<p>An example of the 5th Jordan totient (OEIS A059378):</p>

<pre>  divisor_sum( $n, sub { my $d=shift; $d**5 * moebius($n/$d); } );
</pre>
<p>though we have a function &quot;jordan_totient&quot; which is more efficient.</p>
<p>For numeric second arguments (sigma computations), the result will be a bigint if necessary. For the code reference case, the user must take care to return bigints if overflow will be a concern.</p> <h3>ramanujan_tau</h3>
<p>Given an integer &quot;n&quot;, returns the value of Ramanujan's tau function. The result is a signed integer. Zero is returned for negative &quot;n&quot;. This corresponds to Pari v2.8's &quot;tauramanujan&quot; function and Mathematica's &quot;RamanujanTau&quot; function.</p>
<p>This currently uses a simple method based on divisor sums, which does not have a good computational growth rate. Pari's implementation uses Hurwitz class numbers and is more efficient for large inputs.</p> <h3>primorial</h3>
<pre>  $prim = primorial(11); #        11# = 2*3*5*7*11 = 2310
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns the primorial &quot;n#&quot;, defined as the product of the prime numbers less than or equal to &quot;n&quot;. This is the OEIS series A034386 &lt;http://oeis.org/A034386&gt;: primorial numbers second definition.</p>

<pre>  primorial(0)  == 1
  primorial($n) == pn_primorial( prime_count($n) )
</pre>
<p>The result will be a Math::BigInt object if it is larger than the native bit size.</p>
<p>Be careful about which version (&quot;primorial&quot; or &quot;pn_primorial&quot;) matches the definition you want to use. Not all sources agree on the terminology, though they often give a clear definition of which of the two versions they mean. OEIS, Wikipedia, and Mathworld are all consistent, and these functions should match that terminology. This function should return the same result as the &quot;mpz_primorial_ui&quot; function added in GMP 5.1.</p> <h3>pn_primorial</h3>
<pre>  $prim = pn_primorial(5); #      p_5# = 2*3*5*7*11 = 2310
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns the primorial number &quot;p_n#&quot;, defined as the product of the first &quot;n&quot; prime numbers (compare to the factorial, which is the product of the first &quot;n&quot; natural numbers). This is the OEIS series A002110 &lt;http://oeis.org/A002110&gt;: primorial numbers first definition.</p>

<pre>  pn_primorial(0)  == 1
  pn_primorial($n) == primorial( nth_prime($n) )
</pre>
<p>The result will be a Math::BigInt object if it is larger than the native bit size.</p> <h3>consecutive_integer_lcm</h3>
<pre>  $lcm = consecutive_integer_lcm($n);
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns the least common multiple of all integers from 1 to &quot;n&quot;. This can be done by manipulation of the primes up to &quot;n&quot;, resulting in much faster and memory-friendly results than using a factorial.</p>
<p>This is OEIS series A003418 &lt;http://oeis.org/A003418&gt;. Matching that series, we define &quot;consecutive_integer_lcm(0) = 1&quot;.</p> <h3>partitions</h3>
<p>Given an integer &quot;n&quot;, returns the partition function p(n). If &quot;n&quot; is negative, 0 is returned. This is the number of ways of writing the integer &quot;n&quot; as a sum of positive integers, without restrictions.</p>
<p>This corresponds to Pari's &quot;numbpart&quot; function and Mathematica's &quot;PartitionsP&quot; function. The values produced in order are OEIS series A000041 &lt;http://oeis.org/A000041&gt;.</p>
<p>This uses a combinatorial calculation, which means it will not be very fast compared to Pari, Mathematica, or FLINT which use the Rademacher formula using multi-precision floating point. In 10 seconds:</p>

<pre>            70    Integer::Partition
            90    MPU forpart { $n++ }
        15_000    MPU pure Perl partitions
       280_000    MPU GMP partitions
    35_000_000    Pari 2.6 numbpart
   500_000_000    Jonathan Bober's partitions_c.cc v0.6
 1_400_000_000    Pari 2.8 numbpart
</pre>
<p>If you want the enumerated partitions, see &quot;forpart&quot;.</p> <h3>lucky_numbers</h3>
<p>Given a single 32-/64-bit non-negative integer &quot;n&quot;, returns an array reference of values up to the input &quot;n&quot; (inclusive) which remain after the lucky number sieve originally defined by Gardiner, Lazarus, Metropolis, and Ulam. This is OEIS series A000959 &lt;http://oeis.org/A000959&gt;.</p>
<p>If given two non-negative integers &quot;lo&quot; and &quot;hi&quot;, returns sieve results between the two ranges inclusive. This is identical to the above but does not include any numbers less than &quot;lo&quot;. Currently there is very little time savings, but it does use less memory.</p>
<p>A surprising number of asymptotic properties of the primes are shared with this sieve, though the resulting sets are quite different.</p>
<p>There is no current algorithm for efficiently sieving a segment, though the method used here is orders of magnitude faster than those linked on OEIS as of early 2023. CPU time growth is similar to prime sieving, about &quot;n log n&quot;. Memory use is linear with size and uses about &quot;n/25&quot; bytes for the internal sieve.</p> <h3>is_lucky</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is included in the set of lucky numbers and returns 0 otherwise. The process used is analogous to trial division using the lucky numbers less than &quot;n/log(n)&quot;. For inputs not quickly discarded, the performance is essentially the same as generating the nth lucky number nearest to the input.</p> <h3>lucky_count</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns the count of lucky numbers less than or equal to &quot;n&quot;. If given two non-negative integers &quot;lo&quot; and &quot;hi&quot;, returns the count of lucky numbers between &quot;lo&quot; and &quot;hi&quot; inclusive.</p> <h3>lucky_count_approx</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns a good estimate of the count of lucky numbers less than or equal to &quot;n&quot;.</p> <h3>lucky_count_lower</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns a lower bound of the count of lucky numbers less than or equal to &quot;n&quot;. The actual count will always be greater than or equal to the result.</p> <h3>lucky_count_upper</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns an upper bound of the count of lucky numbers less than or equal to &quot;n&quot;. The actual count will always be less than or equal to the result.</p> <h3>nth_lucky</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the &quot;n&quot;-th lucky number. This is done by sieving lucky numbers to &quot;n&quot; then performing a reverse calculation to determine the value at the nth position. This is much more efficient than generating all the lucky numbers up to the nth position, but is much slower than &quot;nth_prime&quot;.</p> <h3>nth_lucky_approx</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns a good estimate of the &quot;n&quot;-th lucky number.</p> <h3>nth_lucky_lower</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns a lower bound of the &quot;n&quot;-th lucky number. The actual value will always be greater than or equal to the result.</p> <h3>nth_lucky_upper</h3>
<p>Given a single non-negative integer &quot;n&quot;, quickly returns an upper bound of the &quot;n&quot;-th lucky number. The actual value will always be less than or equal to the result.</p> <h3>minimal_goldbach_pair</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns the smallest prime &quot;p&quot; such that &quot;p + q = n&quot; and both &quot;p&quot; and &quot;q&quot; are primes. Only the single value &quot;p&quot; is returned, with &quot;q = n-p&quot; and &quot;p &lt;= q&quot;. Both &quot;p&quot; and &quot;q&quot; are prime.</p>
<p>&quot;undef&quot; is returned if no such &quot;p&quot; exists. This will happen for values less than 4 and for all odd &quot;n&quot; where &quot;n != 2+q&quot; for a prime &quot;q&quot;. The Goldbach Conjecture famously states that a &quot;p&quot; exists for all even &quot;n&quot; greater than 2.</p>
<p>This function is reasonably fast even for larger values of &quot;n&quot; as it can terminate after the first pair is found. On Macbook M1, average time is under 1 microsecond for 32-bit even inputs, under 10 microseconds for 64-bit even inputs, and 1 millisecond for 105 bit even inputs.</p> <h3>goldbach_pair_count</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns the number of pairs of primes &quot;p&quot; and &quot;q&quot; where &quot;p &lt;= q&quot; and &quot;p + q = n&quot;.</p>
<p>If no such pairs exist, 0 is returned.</p> <h3>goldbach_pairs</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns a list containing each &quot;p&quot; for all prime pairs &quot;p&quot; and &quot;q&quot; where &quot;p &lt;= q&quot; and &quot;p + q = n&quot;. The number of elements returned is the same as &quot;goldbach_pair_count&quot;.</p>
<p>If no such pairs exist, an empty list is returned.</p> <h3>is_happy</h3>
<p>Given a single non-negative integer &quot;n&quot;, returns the number of iterations required for the map of sum of squared base-10 digits to converge to 1, or 0 if it does not converge to the value 1.</p>
<p>This returns the height using the OEIS A090425 definition of height, which is zero for non-happy numbers, 1 for &quot;n=1&quot;, 2 for numbers that produce 1 after a single iteration, etc. This is one more than the definitions used in many papers (e.g. Cai and Zhou 2008) where &quot;n=1&quot; is considered to have height 0.</p>
<p>An optional base and exponent may be given (default base 10 exponent 2). The base must be between 2 and 36, and the exponent between 0 and 10. The input &quot;n&quot; is read as a decimal number, so giving input such as &quot;1001&quot; will be treated as the decimal 1001 regardless of base.</p>
<p>With base 10 and exponent 2, non-zero values produce OEIS series A007770 &lt;http://oeis.org/A007770&gt;. The values themselves produce OEIS series A090425 &lt;http://oeis.org/A090425&gt;.</p> <h3>is_smooth</h3>
<pre>  my $is_23_smooth = is_smooth($n, 23);
</pre>
<p>Given two non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns 1 if &quot;|n|&quot; is &quot;k&quot;-smooth, and 0 otherwise. This uses the OEIS definition: Returns true if no prime factors of &quot;n&quot; are larger than &quot;k&quot;.</p>
<p>The values for &quot;n=0&quot; and &quot;n=1&quot; use the definition along with noting that factor(0) returns 0 and <a href="/docs/linux/man/1-factor/">factor</a>(1) returns an empty list.</p>
<p>The result is identical to:</p>

<pre>  sub is_smooth { my($n,$k)=@_; return 0+(vecnone { $_ &gt; $k } factor($n)); }
</pre>
<p>but shortcuts are taken to avoid fully factoring if possible.</p>
<p>This corresponds to Mathematica's &quot;SmoothIntegerQ[n]&quot; resource function.</p> <h3>is_rough</h3>
<pre>  my $is_23_rough = is_rough($n, 23);
</pre>
<p>Given two non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns 1 if &quot;|n|&quot; is &quot;k&quot;-rough, and 0 otherwise. This uses the OEIS definition: Returns true if no prime factors of &quot;n&quot; are smaller than &quot;k&quot;.</p>
<p>The values for &quot;n=0&quot; and &quot;n=1&quot; use the definition along with noting that factor(0) returns 0 and <a href="/docs/linux/man/1-factor/">factor</a>(1) returns an empty list.</p>
<p>The result is identical to:</p>

<pre>  sub is_rough { my($n,$k)=@_; return 0+(vecnone { $_ &lt; $k } factor($n)); }
</pre>
<p>but shortcuts are taken to avoid fully factoring if possible.</p> <h3>is_powerful</h3>
<pre>  my $all_factors_cubes_or_higher = is_powerful($n, 3);
</pre>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns 1 if &quot;n&quot; is &quot;k&quot;-powerful, and 0 otherwise. If &quot;k&quot; is omitted, &quot;k=2&quot; is used.</p>
<p>A k-powerful number is a positive integer where all prime factors appear at least &quot;k&quot; times. All positive integers are therefore 0- and 1-powerful. &quot;n=1&quot; is powerful for all &quot;k&quot;. 0 is returned for all negative or zero values of &quot;n&quot;.</p>
<p>With &quot;k=2&quot; this corresponds to Pari's &quot;ispowerful&quot; function for positive values of &quot;n&quot;. Pari chooses to define 0 as powerful and uses abs(n).</p>
<p>While we can easily code this as a one line function using &quot;vecall&quot; and &quot;factor_exp&quot;, this is significantly faster and doesn't need to fully factor the input.</p> <h3>powerful_numbers</h3>
<pre>  my $arrayref_pn1 = powerful_numbers(20);      # 1,4,8,9,16
  my $arrayref_pn2 = powerful_numbers(20,40);   # 25,27,32,36
  my $arrayref_pn3 = powerful_numbers(1,70,3);  # 1,8,16,27,32,64
</pre>
<p>Given a single non-negative integer &quot;n&quot;, returns an array reference with all 2-powerful integers from 1 to &quot;n&quot; inclusive.</p>
<p>Given two non-negative integers &quot;lo&quot; and &quot;hi&quot;, returns an array reference with all 2-powerful integers from &quot;lo&quot; to &quot;hi&quot; inclusive.</p>
<p>Given three non-negative integers &quot;lo&quot;, &quot;hi&quot;, and &quot;k&quot;, returns an array reference with all &quot;k&quot;-powerful integers from &quot;lo&quot; to &quot;hi&quot; inclusive.</p>

<pre>  # Alternate solutions for values 1-n
  # Simple, but very slow for high $n.
  for (1..$n) { say if is_powerful($_,$k); }
  # Not so bad, especially for high $k.
  for (1..powerful_count($n,$k)) { say nth_powerful($_,$k); }
  # Best by far.
  say for @{powerful_numbers(1,$n,$k)};
</pre>
<p>Note that &quot;n &lt;= 0&quot; are non-powerful.</p> <h3>powerful_count</h3>
<pre>  my $npowerful3 = powerful_count(2**32, 3);
</pre>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the total number of &quot;k&quot;-powerful numbers from 1 to &quot;n&quot; inclusive. If &quot;k&quot; is omitted, &quot;k=2&quot; is used.</p> <h3>sumpowerful</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the sum of positive integer &quot;k&quot;-powerful numbers less than or equal to &quot;n&quot;. That is, the sum for all &quot;x&quot;, &quot;1 &lt;= x &lt;= n&quot;, where &quot;x&quot; is a &quot;k&quot;-powerful number. If &quot;k&quot; is omitted, &quot;k=2&quot; is used.</p> <h3>nth_powerful</h3>
<p>Given a non-negative integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the &quot;n&quot;-th &quot;k&quot;-powerful number. If &quot;k&quot; is omitted, &quot;k=2&quot; is used. For all &quot;k&quot;, returns undef for &quot;n=0&quot; and 1 for &quot;n=1&quot;.</p> <h3>is_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is a perfect power, and 0 otherwise. That is, if &quot;n = c^k&quot; for some integers &quot;c&quot; and &quot;k&quot; with &quot;k&quot; greater than 1.</p>
<p>The results match the mpz_perfect_power_p(n) function of GMP 4.0+. Following GMP, SAGE, and FLINT, we treat -1, 0, and 1 as perfect powers.</p>
<p>For positive integers, this is OEIS series A001597 &lt;http://oeis.org/A001597&gt;.</p> <h3>next_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns the smallest perfect power greater than &quot;n&quot;. Similar in API to &quot;next_prime&quot;, but returns the next perfect power with exponent greater than 1. Starting from 0 this gives the sequence &quot;1,4,8,9,16,25,...&quot;.</p>
<p>Negative inputs are supported, with the result being the nearest value greater than &quot;n&quot; where &quot;is_perfect_power&quot; returns true.</p> <h3>prev_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns the greatest perfect power less than &quot;n&quot;. Similar in API to &quot;prev_prime&quot;, but returns the previous perfect power with exponent greater than 1.</p>
<p>Negative inputs are supported, with the result being the nearest value less than &quot;n&quot; where &quot;is_perfect_power&quot; returns true.</p> <h3>perfect_power_count</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the number of integers not exceeding &quot;n&quot; which are perfect powers. If given two non-negative integers &quot;lo&quot; and &quot;hi&quot;, returns the count of perfect powers between &quot;lo&quot; and &quot;hi&quot; inclusive.</p>
<p>By convention, numbers less than 1 are not counted.</p>
<p>This can be calculated extremely quickly (less than 100ns per call for native size integers), so in most cases there is no need for the approximations or bounds.</p>
<p>This is OEIS series A069623 &lt;http://oeis.org/A069623&gt;.</p> <h3>perfect_power_count_approx</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a good estimate of the count of perfect powers less than or equal to &quot;n&quot;.</p> <h3>perfect_power_count_lower</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a lower bound of the count of perfect powers less than or equal to &quot;n&quot;. The actual count will always be greater than or equal to the result.</p> <h3>perfect_power_count_upper</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns an upper bound of the count of perfect powers less than or equal to &quot;n&quot;. The actual count will always be less than or equal to the result.</p> <h3>nth_perfect_power</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the &quot;n&quot;-th perfect power.</p>
<p>Since the perfect power count can be calculated extremely quickly, using inverse interpolation can calculate the &quot;n&quot;-th perfect power quite rapidly.</p>
<p>Similar to &quot;perfect_power_count&quot;, the convention is to exclude all integers less than 1. Hence &quot;n=0&quot; returns undef and &quot;n=1&quot; returns 1.</p> <h3>nth_perfect_power_approx</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a good estimate of the &quot;n&quot;-th perfect power.</p> <h3>nth_perfect_power_lower</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a lower bound of the &quot;n&quot;-th perfect power. The actual value will always be greater than or equal to the result.</p> <h3>nth_perfect_power_upper</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns an upper bound of the &quot;n&quot;-th perfect power. The actual value will always be less than or equal to the result.</p> <h3>next_chen_prime</h3>
<p>Given a non-negative integer &quot;n&quot;, return the smallest Chen prime strictly greater than &quot;n&quot;. This will be a prime &quot;p: p &gt; n&quot;, where &quot;p+2&quot; is either a prime or a semiprime.</p> <h3>smooth_count</h3>
<p>Given non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns the number of integers between 1 and &quot;n&quot; inclusive, that have no prime factor larger than &quot;k&quot;.</p>
<p>For all &quot;n&quot;, &quot;smooth_count(n,0) = smooth_count(n,1) = 1&quot;. For all &quot;k&quot;, &quot;smooth_count(0,k) = 0&quot; and &quot;smooth_count(1,k) = 1&quot;.</p>
<p>This is equivalent to, but much faster than, &quot;vecsum( map { is_smooth($_,$k) } 1..$n )&quot;.</p> <h3>rough_count</h3>
<p>Given non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns the number of integers between 1 and &quot;n&quot; inclusive, that have no prime factor less than &quot;k&quot;.</p>
<p>For all &quot;n&quot;, &quot;rough_count(n,0) = rough_count(n,1) = rough_count(n,2) = n&quot;. For all &quot;k&quot;, &quot;rough_count(0,k) = 0&quot; and &quot;rough_count(1,k) = 1&quot;.</p>
<p>This is equivalent to, but much faster than, &quot;vecsum( map { is_rough($_,$k) } 1..$n )&quot;.</p> <h3>is_practical</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is a practical number, and returns 0 otherwise. A practical number is a positive integer &quot;n&quot; such that all smaller positive integers can be represented as sums of distinct divisors of &quot;n&quot;. This is OEIS series A005153 &lt;http://oeis.org/A005153&gt;.</p> <h3>carmichael_lambda</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the Carmichael function (also called the reduced totient function, or Carmichael λ(n)). This is the smallest positive integer &quot;m&quot; such that &quot;a^m = 1 mod n&quot; for every integer &quot;a&quot; coprime to &quot;n&quot;. This is OEIS series A002322 &lt;http://oeis.org/A002322&gt;.</p>
<p>This corresponds to Mathematica's &quot;CarmichaelLambda[n]&quot; function. It can be computed in Pari/GP as &quot;lcm(znstar(n)[2])&quot;.</p> <h3>kronecker</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, returns the Kronecker symbol &quot;(a|n)&quot;. The possible return values with their meanings for odd prime &quot;n&quot; are:</p>

<pre>   0   a = 0 mod n
   1   a is a quadratic residue mod n       (x^2 = a mod n for some x)
  -1   a is a quadratic non-residue mod n   (no x where x^2 = a mod n)
</pre>
<p>The Kronecker symbol is an extension of the Jacobi symbol to all integer values of &quot;n&quot; from the latter's domain of positive odd values of &quot;n&quot;. The Jacobi symbol is itself an extension of the Legendre symbol, which is only defined for odd prime values of &quot;n&quot;. This corresponds to Pari's &quot;kronecker(a,n)&quot; function, Mathematica's &quot;KroneckerSymbol[n,m]&quot; function, and GMP's &quot;mpz_kronecker(a,n)&quot;, &quot;mpz_jacobi(a,n)&quot;, and &quot;mpz_legendre(a,n)&quot; functions.</p>
<p>If &quot;n&quot; is not an odd prime, then the result does not necessarily indicate whether &quot;a&quot; is a quadratic residue mod &quot;n&quot;. Using the function &quot;is_qr&quot; will return correct results for any &quot;n&quot;, though could be slower.</p> <h3>factorial</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the factorial of &quot;n&quot;, defined as the product of the integers 1 to &quot;n&quot; with the special case of &quot;factorial(0) = 1&quot;. This corresponds to Pari's factorial(n) and Mathematica's &quot;Factorial[n]&quot; functions.</p> <h3>subfactorial</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the subfactorial of &quot;n&quot;, which is the number of derangements of &quot;n&quot; objects. This is the number of permutations of n items where each item is not allowed to stay in its starting position.</p>
<p>This is OEIS series A000166 &lt;http://oeis.org/A000166&gt;. This corresponds to Mathematica's &quot;Subfactorial[n]&quot; function.</p> <h3>binomial</h3>
<p>Given two integers &quot;n&quot; and &quot;k&quot;, returns the binomial coefficient &quot;n*(n-1)*...*(n-k+1)/k!&quot;, also known as the choose function. Negative arguments use the Kronenburg extensions &lt;http://arxiv.org/abs/1105.3689/&gt;. This corresponds to Pari's &quot;binomial(n,k)&quot; function, Mathematica's &quot;Binomial[n,k]&quot; function, and GMP's &quot;mpz_bin_ui&quot; function.</p>
<p>For negative arguments, this matches Mathematica. Pari does not implement the &quot;n &lt; 0, k &lt;= n&quot; extension and instead returns 0 for this case. GMP's API does not allow negative &quot;k&quot; but otherwise matches. &quot;Math::BigInt&quot; version 1.999816 and later supports negative arguments with similar semantics. Prior to this, &quot;n &lt; 0, k &gt; 0&quot; was undefined.</p> <h3>falling_factorial</h3>
<p>Given two integers &quot;x&quot; and &quot;n&quot;, with &quot;n&quot; non-negative, returns the falling factorial of &quot;n&quot;.</p>

<pre>  falling_factorial(x,n) = x * (x-1) * (x-2) * ... * (x-(n-1))
</pre>
<p>This corresponds to Mathematica's &quot;FactorialPower[x,n]&quot; function.</p> <h3>rising_factorial</h3>
<p>Given two integers &quot;x&quot; and &quot;n&quot;, with &quot;n&quot; non-negative, returns the rising factorial of &quot;n&quot;.</p>

<pre>  rising_factorial(x,n) = x * (x+1) * (x+2) * ... * (x+(n-1))
</pre>
<p>This corresponds to Mathematica's &quot;Pochhammer[x,n]&quot; function.</p> <h3>powersum</h3>
<pre>  say powersum(100,1);  #     5050 = vecsum(1..100)
  say powersum(100,2);  #   338350 = vecsum(map{powint($_,2)} 1..100)
  say powersum(100,3);  # 25502500 = vecsum(map{powint($_,3)} 1..100)
</pre>
<p>Given two non-negative integers &quot;n&quot; and &quot;k&quot;, returns the sum of &quot;k&quot;-th powers of the first &quot;n&quot; positive integers.</p>
<p>With &quot;k=2&quot; this is (OEIS A000330 &lt;http://oeis.org/A000330&gt;). With &quot;k=3&quot; this is (OEIS A000537 &lt;http://oeis.org/A000537&gt;). With &quot;k=4&quot; this is (OEIS A000538 &lt;http://oeis.org/A000538&gt;). OEIS sequences can be found through &quot;k=8&quot;.</p>
<p>This corresponds to the &quot;faulhaber_sum(n,k)&quot; function in Math::AnyNum and Pari's &quot;dirpowerssum(n,k)&quot; function using integer arguments.</p> <h3>hclassno</h3>
<p>Given an integer &quot;n&quot;, returns 12 times the Hurwitz-Kronecker class number. This will always be an integer due to the pre-multiplication by 12. The result is 0 for negative &quot;n&quot; and all &quot;n&quot; congruent to 1 or 2 mod 4.</p>
<p>This is related to Pari's qfbhclassno(n) where hclassno(n) for positive &quot;n&quot; equals &quot;12 * qfbhclassno(n)&quot; in Pari/GP. This is OEIS A259825 &lt;http://oeis.org/A259825&gt;.</p> <h3>bernfrac</h3>
<pre>  my($num,$den) = bernfrac(12);  # returns (-691,2730)
</pre>
<p>Returns the Bernoulli number &quot;B_n&quot; for an integer argument &quot;n&quot;, as a rational number represented by two integers. B_1 is chosen as 1/2, which is the same as Pari's bernfrac(n) and Mathematica's &quot;BernoulliB&quot; functions.</p>
<p>Having a modern version of Math::Prime::Util::GMP installed will make a big difference in speed. That module uses a fast Pi/Zeta method. Our pure Perl backend uses the Seidel method as shown by Peter Luschny. This is faster than Math::Pari which uses an older algorithm, but quite a bit slower than modern Pari, Mathematica, or our GMP backend.</p>
<p>This corresponds to Pari's &quot;bernfrac&quot; function and Mathematica's &quot;BernoulliB&quot; function.</p> <h3>bernreal</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the Bernoulli number &quot;B_n&quot; as a Math::BigFloat object using the default precision. An optional second argument may be given specifying the precision to be used.</p>
<p>This corresponds to Pari's &quot;bernreal&quot; function.</p> <h3>stirling</h3>
<pre>  say &quot;s(14,2) = &quot;, stirling(14, 2);
  say &quot;S(14,2) = &quot;, stirling(14, 2, 2);
  say &quot;L(14,2) = &quot;, stirling(14, 2, 3);
</pre>
<p>Given two 32-/64-bit non-negative integers &quot;n&quot; and &quot;k&quot;, plus an optional third argument &quot;kind&quot; (1, 2, or 3, with the default being 1), returns the Stirling number of the given kind. The third kind are the unsigned Lah numbers. This corresponds to Pari's &quot;stirling(n,k,{type})&quot; function and Mathematica's &quot;StirlingS1&quot; / &quot;StirlingS2&quot; functions.</p>
<p>Stirling numbers of the first kind are &quot;-1^(n-k)&quot; times the number of permutations of &quot;n&quot; symbols with exactly &quot;k&quot; cycles. Stirling numbers of the second kind are the number of ways to partition a set of &quot;n&quot; elements into &quot;k&quot; non-empty subsets. The Lah numbers are the number of ways to split a set of &quot;n&quot; elements into &quot;k&quot; non-empty lists.</p> <h3>fubini</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the Fubini number of n, also called the ordered Bell numbers, or the number of ordered partitions of &quot;n&quot;. It is the count of rankings of &quot;n&quot; items allowing for ties.</p>
<p>This is the OEIS series A000670 &lt;http://oeis.org/A000670&gt;.</p> <h3>harmfrac</h3>
<pre>  my($num,$den) = harmfrac(12);  # returns (86021,27720)
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns the Harmonic number &quot;H_n&quot; as a rational number represented by two integers. The harmonic numbers are the sum of reciprocals of the first &quot;n&quot; natural numbers: &quot;1 + 1/2 + 1/3 + ... + 1/n&quot;.</p>
<p>Binary splitting (Fredrik Johansson's elegant formulation) is used.</p>
<p>This corresponds to Mathematica's &quot;HarmonicNumber&quot; function.</p> <h3>harmreal</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the Harmonic number &quot;H_n&quot; as a Math::BigFloat object using the default precision. An optional second integer argument may be given specifying the precision to be used.</p>
<p>For large &quot;n&quot; values, using a lower precision may result in faster computation as an asymptotic formula may be used. For precisions of 13 or less, native floating point is used for even more speed.</p> <h3>legendre_phi</h3>
<pre>  $phi = legendre_phi(1000000000, 41);
</pre>
<p>Given two non-negative integers &quot;n&quot; and &quot;a&quot;, returns the Legendre phi function (also called the Legendre sum). This is the count of positive integers &quot;&lt;= n&quot; which are not divisible by any of the first &quot;a&quot; primes.</p>
<p>This corresponds to the &quot;legendre_phi(n,a)&quot; function in SAGE, and the &quot;--phi n a&quot; feature of &quot;primecount&quot;.</p> <h3>inverse_li</h3>
<pre>  $approx_prime_count = inverse_li(1000000000);
</pre>
<p>Given a non-negative integer &quot;n&quot;, returns the least integer value &quot;k&quot; such that &quot;Li(k) &gt;= n&quot;. Since the logarithmic integral Li(n) is a good approximation to the number of primes less than &quot;n&quot;, this function is a good simple approximation to the nth prime.</p> <h3>inverse_li_nv</h3>
<pre>  $faster_approx_prime_count = inverse_li_nv(1000000000);
</pre>
<p>With input &quot;x&quot; and output both in NV (floating point), computes the inverse of the logarithmic integral. This should be very fast, as everything is done in native long double precision, no Perl bigints or bigfloats are involved, and the computed result is returned as an NV.</p>
<p>The &quot;inverse_li&quot; function uses this to start, then ensures the integer return value is the closest inverse of the integer result of the &quot;LogarithmicIntegral&quot; function. While this is a small amount of extra time for small inputs, once we have to go to Perl and use BigInt / BigFloat, the extra time can be significant.</p> <h3>numtoperm</h3>
<pre>  @p = numtoperm(10,654321);  # @p=(1,8,2,7,6,5,3,4,9,0)
</pre>
<p>Given a non-negative integer &quot;n&quot; and integer &quot;k&quot;, return the rank &quot;k&quot; lexicographic permutation of &quot;n&quot; elements. &quot;k&quot; will be interpreted as mod &quot;n!&quot;.</p>
<p>This will match iteration number &quot;k&quot; (zero based) of &quot;forperm&quot;.</p>
<p>This corresponds to Pari's &quot;numtoperm(n,k)&quot; function (Pari 2.6 and later use the same lexicographic ordering).</p> <h3>permtonum</h3>
<pre>  $k = permtonum([1,8,2,7,6,5,3,4,9,0]);  # $k = 654321
</pre>
<p>Given an array reference containing each integer from 0 to &quot;n-1&quot;, in some ordering, returns the lexicographic permutation rank of the set. This is the inverse of the &quot;numtoperm&quot; function.</p>
<p>This will match iteration number &quot;k&quot; (zero based) of &quot;forperm&quot;. The result will be between 0 and &quot;n!-1&quot;.</p>
<p>This corresponds to Pari's permtonum(n) function (Pari 2.6 and later use the same lexicographic ordering).</p> <h3>randperm</h3>
<pre>  @p = randperm(100);   # returns shuffled 0..99
  @p = randperm(100,4)  # returns 4 elements from shuffled 0..99
  @s = @data[randperm(1+$#data)];    # shuffle an array
  @p = @data[randperm(1+$#data,2)];  # pick 2 from an array
</pre>
<p>Given a single non-negative integer &quot;n&quot;, returns a random permutation of the integers from 0 to &quot;n-1&quot;.</p>
<p>Optionally takes a second non-negative integer argument &quot;k&quot;. The returned list will then have only &quot;k&quot; elements. This is more efficient than truncating the full shuffled list.</p>
<p>The randomness comes from our CSPRNG.</p>
<p>The slicing technique shown in the last example is similar to &quot;vecsample&quot;.</p> <h3>shuffle</h3>
<pre>  @shuffled = shuffle(@data);
</pre>
<p>Takes a list as input, and returns a random permutation of the list. Like randperm, the randomness comes from our CSPRNG.</p>
<p>This function is functionally identical to the &quot;shuffle&quot; function in List::Util. The only difference is the random source (Chacha20 with better randomness, a larger period, and a larger state). This does make it slower.</p>
<p>If the entire shuffled array is desired, this is faster than slicing with &quot;randperm&quot; as shown in its example above. If fewer elements are needed (a &quot;pick&quot; or &quot;sample&quot;) then &quot;vecsample&quot; or slicing with &quot;randperm&quot; will be much more efficient.</p> <h3>vecsample</h3>
<pre>  $oneof = vecsample(1,@data);  # Select one random value
  @twoof = vecsample(2,@data);  # Select two random values
</pre>
<p>Takes a non-negative integer &quot;k&quot; and a list, and returns &quot;k&quot; randomly selected values from the list. The randomness comes from our CSPRNG.</p>
<p>If the input is exactly two elements (&quot;k&quot; and one other) and the second value is an array reference, then we will use it as the input list:</p>

<pre>  $oneof = vecsample(1, $arrayref);
  @twoof = vecsample(1, \@data);
</pre>
<p>This can be a large performance increase if the input list is large (e.g. 2x at 1000 elements, can be 10x with more). While there might be confusion when sampling a list with exactly one element, where that element is an array reference, this is assumed to be a rare case.</p>
<p>This is similar to &quot;sample&quot; from List::Util, &quot;choose_multiple&quot; from Rust rand, and Raku's &quot;pick&quot;.</p> <h2>MODULAR ARITHMETIC</h2> <h3>OVERVIEW</h3>
<p>Functions for fast modular arithmetic are provided: add, subtract, multiply, divide, power, square root, nth root, inverse. Additionally, fast modular calculation of factorial, binomial, and Lucas sequences are provided. See &quot;MODULAR FUNCTIONS&quot; for more functions that operate mod n.</p>
<p>Semantics mostly follow Pari/GP, though in some cases they will indicate an error while we return undef.</p>

<pre>  We use the absolute value of the modulus.
  A modulus of zero returns undef.
  A modulus of 1 will return 0.
  If a modular result doesn't exist, we return undef.
</pre> <h3>negmod</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return &quot;-a mod |n|&quot;.</p>
<p>This is similar to &quot;submod(0,$a,$n)&quot; or &quot;$n ? modint(-$a,absint($n)) : undef&quot;.</p> <h3>addmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a+b) mod |n|&quot;. This is particularly useful when dealing with numbers that are larger than a half-word but still native size. No bigint package is needed and this can be 10-200x faster than using one.</p> <h3>submod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a-b) mod |n|&quot;.</p> <h3>mulmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a*b) mod |n|&quot;. This is particularly useful when &quot;n&quot; fits in a native integer. No bigint package is needed and this can be 10-200x faster than using one.</p> <h3>muladdmod</h3>
<p>Given four integers &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, and &quot;n&quot;, return &quot;(a*b+c) mod |n|&quot;.</p> <h3>mulsubmod</h3>
<p>Given four integers &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, and &quot;n&quot;, return &quot;(a*b-c) mod |n|&quot;.</p> <h3>divmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a/b) mod |n|&quot;. This is done as &quot;(a * (1/b mod |n|)) mod |n|&quot;. If no inverse of &quot;b&quot; mod &quot;|n|&quot; exists then undef is returned.</p> <h3>powmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a ** b) mod |n|&quot;. Typically binary exponentiation is used, so the process is very efficient. With native size inputs, no bigint library is needed.</p>
<p>&quot;powmod(a,-b,n)&quot; is calculated as &quot;powmod(invmod(a,n),b,n)&quot;. If &quot;1/a mod |n|&quot; does not exist, undef is returned.</p> <h3>sqrtmod</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return the square root of &quot;a&quot; mod &quot;|n|&quot;. If no square root exists, undef is returned. If defined, the return value &quot;r&quot; will always satisfy &quot;r^2 = a mod |n|&quot;.</p>
<p>If the modulus is prime, the function will always return &quot;r&quot;, the smaller of the two square roots (the other being &quot;-r mod |n|&quot;. If the modulus is composite, one of possibly many square roots will be returned, and it will not necessarily be the smallest.</p> <h3>allsqrtmod</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, returns a sorted list of all modular square roots of &quot;a&quot; mod &quot;|n|&quot;. If no square root exists, an empty list is returned.</p>
<p>Some inputs will return very many roots. For example, &quot;a = p^4, n = 24 * p^4&quot; for prime p, has many roots, and &quot;sqrtmod(89**8, 24*89**8)&quot; has over 500 million.</p> <h3>rootmod</h3>
<p>Given three integers &quot;a&quot;, &quot;k&quot;, and &quot;n&quot;, returns a &quot;k&quot;-th root of &quot;a&quot; modulo &quot;|n|&quot;, or undef if one does not exist. If defined, the return value &quot;r&quot; will satisfy &quot;r^k = a mod |n|&quot;. There is no guarantee that the smallest root will be returned.</p>
<p>For some composites with large prime powers this may not be efficient.</p>
<p>&quot;rootmod(a,-k,n)&quot; is calculated as &quot;rootmod(invmod(a,n),k,n)&quot;. If &quot;1/a mod |n|&quot; does not exist, undef is returned.</p> <h3>allrootmod</h3>
<p>Given three integers &quot;a&quot;, &quot;k&quot;, and &quot;n&quot;, returns a sorted list of all modular &quot;k&quot;-th root of &quot;a&quot; modulo &quot;|n|&quot;. If no root exists, an empty list is returned.</p>
<p>Similar to &quot;allsqrtmod&quot;, some inputs have millions or billions of roots, so it might not be able to successfully return them all.</p> <h3>invmod</h3>
<pre>  say &quot;The inverse of 42 mod 2017 = &quot;, invmod(42,2017);
</pre>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return the inverse of &quot;a&quot; modulo &quot;|n|&quot;. If not defined, undef is returned. If defined, then the return value multiplied by &quot;a&quot; equals 1 modulo &quot;|n|&quot;.</p>
<p>The results correspond to the Pari result of &quot;lift(Mod(1/a,n))&quot;. The semantics with respect to negative arguments match Pari. Notably, a negative &quot;n&quot; is negated, which is different from Math::BigInt, but in both cases the return value is still congruent to 1 modulo &quot;n&quot; as expected.</p>
<p>Mathematica uses &quot;Powermod[a, -1, n]&quot;, where &quot;n&quot; must be positive.</p> <h3>factorialmod</h3>
<p>Given a non-negative integer &quot;n&quot; and an integer &quot;m&quot;, returns &quot;n! mod |m|&quot;. This is much faster than computing the large factorial(n) followed by a mod operation.</p>
<p>While very efficient, this is not state of the art. Currently, Fredrik Johansson's fast multi-point polynomial evaluation method as used in FLINT is the fastest known implementation. This becomes noticeable for &quot;n &gt; 10^8&quot; or so, and the O(n^.5) versus O(n) complexity is very apparent with large &quot;n&quot;.</p> <h3>binomialmod</h3>
<p>Given integer arguments &quot;n&quot;, &quot;k&quot;, and &quot;m&quot;, returns &quot;binomial(n,k) mod |m|&quot;. This is much faster than computing the large &quot;binomial(n,k)&quot; followed by a mod operation.</p>
<p>&quot;|m|&quot; does not need to be prime. The result is extended to negative &quot;n&quot;. Negative &quot;k&quot; will return zero.</p>
<p>This corresponds to Mathematica's &quot;BinomialMod[n,m,p]&quot; function. It has similar functionality to Max Alekseyev's &quot;binomod.gp&quot; Pari routine.</p> <h3>lucasumod</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, efficiently compute &quot;lucasu(P,Q,k) mod |n|&quot;.</p>
<p>This corresponds to gmpy2's &quot;lucasu_mod&quot; function.</p>
<p>When &quot;(P,Q) = (1,-1)&quot; this returns the modular Fibonacci sequence. This corresponds to Sidef's &quot;fibmod&quot; function.</p> <h3>lucasvmod</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, efficiently compute &quot;lucasv(P,Q,k) mod |n|&quot;.</p>
<p>This corresponds to gmpy2's &quot;lucasv_mod&quot; function.</p> <h3>lucasuvmod</h3>
<pre>  # Compute the 5000-th Fibonacci and Lucas numbers, mod 1001
  ($U,$V) = lucasuvmod(1, -1, 5000, 1001);
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, efficiently compute the k-th value of &quot;U(P,Q) mod |n|&quot; and &quot;V(P,Q) mod |n|&quot;.</p>
<p>This is similar to the &quot;lucas_sequence&quot; function, but uses a more consistent argument order and does not return &quot;Q_k&quot;.</p> <h3>lucas_sequence</h3>
<pre>  my($U, $V, $Qk) = lucas_sequence($n, $P, $Q, $k);
</pre>
<p><b>lucas_sequence() is deprecated. Use lucasuvmod() instead.</b></p>
<p>Computes &quot;U_k&quot;, &quot;V_k&quot;, and &quot;Q_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;, modulo &quot;|n|&quot;. The modular Lucas sequence is used in a number of primality tests and proofs. &quot;k&quot; must be non-negative, and &quot;n&quot; must be non-zero.</p> <h3>pisano_period</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the period of the Fibonacci sequence modulo &quot;n&quot;. The modular Fibonacci numbers can be produced using &quot;lucasumod(1,-1,k,n)&quot;. They are periodic for any integer &quot;n&quot;, and the Pisano period is the length of the repeating sequence.</p>
<p>This is the OEIS series A001175 &lt;http://oeis.org/A001175&gt;.</p> <h2>MODULAR FUNCTIONS</h2> <h3>OVERVIEW</h3>
<p>More functions are provided that operate mod n. They use similar semantics with respect to the modulus: the absolute value is used, and a modulus of 0 will return undef. However the behavior with &quot;n = 1&quot; is not always the same.</p> <h3>znlog</h3>
<pre>  $k = znlog($a, $g, $p)
</pre>
<p>Returns the integer &quot;k&quot; that solves the equation &quot;a = g^k mod |p|&quot;, or undef if no solution is found. This is the discrete logarithm problem.</p>
<p>The implementation for native integers first applies Silver-Pohlig-Hellman on the group order to possibly reduce the problem to a set of smaller problems. The solutions are then performed using a mixture of trial, Shanks' BSGS, and Pollard's DLP Rho.</p>
<p>The PP implementation is less sophisticated, with only a memory-heavy BSGS being used.</p> <h3>znorder</h3>
<pre>  $order = znorder(2, next_prime(10**16)-6);
</pre>
<p>Given two positive integers &quot;a&quot; and &quot;n&quot;, returns the multiplicative order of &quot;a&quot; modulo &quot;|n|&quot;. This is the smallest positive integer &quot;k&quot; such that &quot;a^k ≡ 1 mod |n|&quot;. Returns undef if &quot;n = 0&quot;, &quot;a = 0&quot;, or if &quot;a&quot; and &quot;n&quot; are not coprime, since no value can result in 1 mod n. Returns 1 if &quot;a = 1&quot; or if &quot;n = 1&quot;.</p>
<p>Note the latter differs from other mod functions, because the return value is a positive integer, not an integer mod n.</p>
<p>This corresponds to Pari's &quot;znorder(Mod(a,n))&quot; function and Mathematica's &quot;MultiplicativeOrder[a,n]&quot; function.</p> <h3>znprimroot</h3>
<p>Given an integer &quot;n&quot;, where &quot;n&quot; is treated as &quot;|n|&quot;, returns the smallest primitive root of &quot;(Z/nZ)^*&quot;, or &quot;undef&quot; if no root exists. A root exists when &quot;euler_phi($n) == carmichael_lambda($n)&quot;, which will be true only if &quot;n is one of {2, 4, p^k, 2p^k}&quot; for odd prime p.</p>
<p>Like other modular functions, if &quot;n = 0&quot; the function returns undef.</p>
<p>OEIS A033948 &lt;http://oeis.org/A033948&gt; is a sequence of integers where the primitive root exists, while OEIS A046145 &lt;http://oeis.org/A046145&gt; is a list of the smallest primitive roots, which is what this function produces.</p> <h3>is_primitive_root</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, returns 1 if &quot;a&quot; is a primitive root modulo &quot;|n|&quot;, and 0 if not. If &quot;a&quot; is a primitive root, then euler_phi(n) is the smallest &quot;e&quot; for which &quot;a^e = 1 mod n&quot;.</p>
<p>Like other modular functions, if &quot;n = 0&quot; the function returns undef.</p> <h3>qnr</h3>
<p>Given an integer &quot;n&quot;, returns the least quadratic non-residue modulo &quot;|n|&quot;. This is the smallest integer &quot;a&quot; where there does not exist an integer &quot;b&quot; such that &quot;a = b^2 mod |n|&quot;.</p>
<p>Like other modular functions, if &quot;n = 0&quot; the function returns undef.</p>
<p>This is OEIS A020649 &lt;http://oeis.org/A020649&gt;. For primes it is OEIS A053760 &lt;http://oeis.org/A053760&gt;.</p> <h3>is_qr</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, returns 1 if &quot;a&quot; is a quadratic residue modulo &quot;|n|&quot;, and 0 otherwise. A return value of 1 indicates there exists an &quot;x&quot; where &quot;a = x^2 mod |n|&quot;.</p>
<p>For odd primes, this is similar to checking &quot;a==0 || kronecker(a,n) == 1&quot;.</p>
<p>For all values, this will be equal to &quot;sqrtmod(a,n) != undef&quot;, with possibly better performance.</p>
<p>Like other modular functions, if &quot;n = 0&quot; the function returns undef.</p> <h2>RANDOM NUMBERS</h2> <h3>OVERVIEW</h3>
<p>Prior to version 5.20, Perl's &quot;rand&quot; function used the system rand function. This meant it varied by system, and was almost always a poor choice. For 5.20, Perl standardized on &quot;drand48&quot; and includes the source so there are no system dependencies. While this was an improvement, &quot;drand48&quot; is not a good PRNG. It really only has 32 bits of random values, and fails many statistical tests. See &lt;http://www.pcg-random.org/statistical-tests.html&gt; for more information.</p>
<p>There are much better choices for standard random number generators, such as the Mersenne Twister, PCG, or Xoroshiro128+. Someday perhaps Perl will get one of these to replace drand48. In the mean time, Math::Random::MTwist provides numerous features and excellent performance, or this module.</p>
<p>Since we often deal with random primes for cryptographic purposes, we have additional requirements. This module uses a CSPRNG for its random stream. In particular, ChaCha20, which is the same algorithm used by BSD's &quot;arc4random&quot; and &quot;/dev/urandom&quot; on BSD and Linux 4.8+. Seeding is performed at startup using the Win32 Crypto API (on Windows), &quot;/dev/urandom&quot;, &quot;/dev/random&quot;, or Crypt::PRNG, whichever is found first.</p>
<p>We use the original ChaCha definition rather than RFC7539. This means a 64-bit counter, resulting in a period of 2^72 bytes or 2^68 calls to &quot;drand&quot; or &quot;irand64&quot;. This compares favorably to the 2^48 period of Perl's &quot;drand48&quot;. It has a 512-bit state which is significantly larger than the 48-bit &quot;drand48&quot; state. When seeding, 320 bits (40 bytes) are used. Among other things, this means all 52! permutations of a shuffled card deck are possible, which is not true of &quot;shuffle&quot; in List::Util.</p>
<p>One might think that performance would suffer from using a CSPRNG, but benchmarking shows this does not seem to be the case. The speed of &quot;irand&quot;, &quot;irand64&quot;, and &quot;drand&quot; is within 20% of the fastest existing modules using non-CSPRNG methods, and 2 to 20 times faster than most. While a faster underlying RNG is useful, the Perl call interface overhead is a majority of the time for these calls. Carefully tuning that interface is critical for any module.</p>
<p>For performance on large amounts of data, see the tables in &quot;random_bytes&quot;.</p>
<p>Each thread uses its own context, meaning seeding in one thread has no impact on other threads. In addition to improved security, this is better for performance than a single context with locks. If explicit control of multiple independent streams is needed then using a more specific module is recommended. I believe Crypt::PRNG (part of CryptX) and Bytes::Random::Secure are good alternatives.</p>
<p>Using the &quot;:rand&quot; export option will define &quot;rand&quot; and &quot;srand&quot; as similar but improved versions of the system functions of the same name, as well as &quot;irand&quot; and &quot;irand64&quot;.</p> <h3>irand</h3>
<pre>  $n32 = irand;     # random 32-bit integer
</pre>
<p>Returns a random 32-bit integer using the CSPRNG.</p> <h3>irand64</h3>
<pre>  $n64 = irand64;   # random 64-bit integer
</pre>
<p>Returns a random 64-bit integer using the CSPRNG (on 64-bit Perl). On a 32-bit Perl, it returns the maximum UV bits, which will be only 32.</p> <h3>drand</h3>
<pre>  $f = drand;       # random floating point value in [0,1)
  $r = drand(25.33);   # random floating point value in [0,25.33)
</pre>
<p>Returns a random NV (Perl's native floating point) using the CSPRNG. The API is similar to Perl's &quot;rand&quot; but giving better results.</p>
<p>The number of actual random bits will be equal to the number of mantissa bits in the NV type. For IEEE-754 doubles, this means 53 bits, and can go to 64 or 113 bits with long double / quadmath support. The &quot;_nvmantbits&quot; function allows seeing how many bits are used.</p>
<p>This gives <i>substantially</i> better quality random numbers than the default Perl &quot;rand&quot; function. Among other things, on modern Perl's, &quot;rand&quot; uses drand48, which has 32 bits of not-very-good randomness and 16 more bits of obvious patterns (e.g. the 48th bit alternates, the 47th has a period of 4, etc.). Output from &quot;rand&quot; fails at least 5 tests from the TestU01 SmallCrush suite, while our function easily passes.</p>
<p>With the &quot;:rand&quot; tag, this function is additionally exported as &quot;rand&quot;.</p> <h3>random_bytes</h3>
<pre>  $str = random_bytes(32);     # 32 random bytes
</pre>
<p>Given an unsigned number &quot;n&quot; of bytes, returns a string filled with random data from the CSPRNG. Performance for large quantities:</p>

<pre>    Module/Method                  Rate   Type
    -------------             ---------   ----------------------
    Math::Prime::Util::GMP    1067 MB/s   CSPRNG - ISAAC
    ntheory random_bytes       384 MB/s   CSPRNG - ChaCha20
    Crypt::PRNG                140 MB/s   CSPRNG - Fortuna
    Crypt::OpenSSL::Random      32 MB/s   CSPRNG - SHA1 counter
    Math::Random::ISAAC::XS     15 MB/s   CSPRNG - ISAAC
    ntheory entropy_bytes       13 MB/s   CSPRNG - /dev/urandom
    Crypt::Random               12 MB/s   CSPRNG - /dev/urandom
    Crypt::Urandom              12 MB/s   CSPRNG - /dev/urandom
    Bytes::Random::Secure        6 MB/s   CSPRNG - ISAAC
    ntheory pure perl ISAAC      5 MB/s   CSPRNG - ISAAC (no XS)
    Math::Random::ISAAC::PP      2.5 MB/s CSPRNG - ISAAC (no XS)
    ntheory pure perl ChaCha     1.0 MB/s CSPRNG - ChaCha20 (no XS)
    Data::Entropy::Algorithms    0.5 MB/s CSPRNG - AES-CTR
    Math::Random::MTwist       927 MB/s   PRNG - Mersenne Twister
    Bytes::Random::XS          109 MB/s   PRNG - drand48
    pack CORE::rand             25 MB/s   PRNG - drand48 (no XS)
    Bytes::Random                2.6 MB/s PRNG - drand48 (no XS)
</pre> <h3>entropy_bytes</h3>
<p>Similar to random_bytes, but directly using the entropy source. This is not normally recommended as it can consume shared system resources and is typically slow -- on the computer that produced the &quot;random_bytes&quot; chart above, using &quot;dd&quot; generated the same 13 MB/s performance as our &quot;entropy_bytes&quot; function.</p>
<p>The actual performance will be highly system dependent.</p> <h3>urandomb</h3>
<pre>  $n32 = urandomb(32);    # Classic irand32, returns a UV
  $n   = urandomb(1024);  # Random integer less than 2^1024
</pre>
<p>Given a number of bits &quot;b&quot;, returns a random unsigned integer less than &quot;2^b&quot;. The result will be uniformly distributed between 0 and &quot;2^b-1&quot; inclusive.</p> <h3>urandomm</h3>
<pre>  $n = urandomm(100);    # random integer in [0,99]
  $n = urandomm(1024);   # random integer in [0,1023]
</pre>
<p>Given a positive integer &quot;n&quot;, returns a random unsigned integer less than &quot;n&quot;. The results will be uniformly distributed between 0 and &quot;n-1&quot; inclusive. Care is taken to prevent modulo bias.</p> <h3>csrand</h3>
<p>Takes a binary string &quot;data&quot; as input and seeds the internal CSPRNG. This is not normally needed as system entropy is used as a seed on startup. For best security this should be 16-128 bytes of good entropy. No more than 1024 bytes will be used.</p>
<p>With no argument, reseeds using system entropy, which is preferred.</p>
<p>If the &quot;secure&quot; configuration has been set, then this will croak if given an argument. This allows for control of reseeding with entropy the module gets itself, but not user supplied.</p> <h3>srand</h3>
<p>Takes a single UV argument and seeds the CSPRNG with it, as well as returning it. If no argument is given, a new UV seed is constructed. Note that this creates a very weak seed from a cryptographic standpoint, so it is useful for testing or simulations but &quot;csrand&quot; is recommended, or keep using the system entropy default seed.</p>
<p>The API is nearly identical to the system function &quot;srand&quot;. It uses a UV which can be 64-bit rather than always 32-bit. The behaviour for &quot;undef&quot;, empty string, empty list, etc. is slightly different (we treat these as 0).</p>
<p>This function is not exported with the &quot;:all&quot; tag, but is with &quot;:rand&quot;.</p>
<p>If the &quot;secure&quot; configuration has been set, this function will croak. Manual seeding using &quot;srand&quot; is not compatible with cryptographic security.</p> <h3>rand</h3>
<p>An alias for &quot;drand&quot;, not exported unless the &quot;:rand&quot; tag is used.</p> <h3>random_factored_integer</h3>
<pre>  my($n, $factors) = random_factored_integer(1000000);
</pre>
<p>Given a positive non-zero input &quot;n&quot;, returns a uniform random integer in the range 1 to &quot;n&quot;, along with an array reference containing the factors.</p>
<p>This uses Kalai's algorithm for generating random integers along with their factorization, and is much faster than the naive method of generating random integers followed by a factorization. A later implementation may use Bach's more efficient algorithm.</p> <h2>RANDOM PRIMES</h2> <h3>random_prime</h3>
<pre>  my $small_prime = random_prime(1000);      # random prime &lt;= limit
  my $rand_prime = random_prime(100, 10000); # random prime within a range
</pre>
<p>Returns a pseudo-randomly selected prime that will be greater than or equal to the lower limit and less than or equal to the upper limit. If no lower limit is given, 2 is implied. Returns undef if no primes exist within the range.</p>
<p>The goal is to return a uniform distribution of the primes in the range, meaning for each prime in the range, the chances are equally likely that it will be seen. This is removes from consideration such algorithms as &quot;PRIMEINC&quot;, which although efficient, gives very non-random output. This also implies that the numbers will not be evenly distributed, since the primes are not evenly distributed. Stated differently, the random prime functions return a uniformly selected prime from the set of primes within the range. Hence given random_prime(1000), the numbers 2, 3, 487, 631, and 997 all have the same probability of being returned.</p>
<p>For small numbers, a random index selection is done, which gives ideal uniformity and is very efficient with small inputs. For ranges larger than this ~16-bit threshold but within the native bit size, a Monte Carlo method is used. This also gives ideal uniformity and can be very fast for reasonably sized ranges. For even larger numbers, we partition the range, choose a random partition, then select a random prime from the partition. This gives some loss of uniformity but results in many fewer bits of randomness being consumed as well as being much faster.</p> <h3>random_ndigit_prime</h3>
<pre>  say &quot;My 4-digit prime number is: &quot;, random_ndigit_prime(4);
</pre>
<p>Selects a random n-digit prime, where the input is an integer number of digits. One of the primes within that range (e.g. 1000 - 9999 for 4-digits) will be uniformly selected.</p>
<p>If the number of digits is greater than or equal to the maximum native type, then the result will be returned as a BigInt. However, if the &quot;nobigint&quot; configuration option is on, then output will be restricted to native size numbers, and requests for more digits than natively supported will result in an error. For better performance with large bit sizes, install Math::Prime::Util::GMP.</p> <h3>random_nbit_prime</h3>
<pre>  my $bigprime = random_nbit_prime(512);
</pre>
<p>Selects a random n-bit prime, where the input is an integer number of bits. A prime with the nth bit set will be uniformly selected.</p>
<p>For bit sizes of 64 and lower, &quot;random_prime&quot; is used, which gives completely uniform results in this range. For sizes larger than 64, Algorithm 1 of Fouque and Tibouchi (2011) is used, wherein we select a random odd number for the lower bits, then loop selecting random upper bits until the result is prime. This allows a more uniform distribution than the general &quot;random_prime&quot; case while running slightly faster (in contrast, for large bit sizes &quot;random_prime&quot; selects a random upper partition then loops on the values within the partition, which very slightly skews the results towards smaller numbers).</p>
<p>The result will be a BigInt if the number of bits is greater than the native bit size. For better performance with large bit sizes, install Math::Prime::Util::GMP.</p> <h3>random_safe_prime</h3>
<pre>  my $bigprime = random_safe_prime(512);
</pre>
<p>Produces an n-bit safe prime. This is a prime &quot;p&quot; where &quot;p = 2q+1&quot; and &quot;q&quot; is also prime.</p>
<p>These types of primes are sometimes useful for discrete logarithm based cryptography, and can be generated more efficiently using simultaneous sieving.</p> <h3>random_strong_prime</h3>
<pre>  my $bigprime = random_strong_prime(512);
</pre>
<p>Constructs an n-bit strong prime using Gordon's algorithm. We consider a strong prime <i>p</i> to be one where</p>
<ul> <li><i>p</i> is large. This function requires at least 128 bits.</li> <li><i>p-1</i> has a large prime factor <i>r</i>.</li> <li><i>p+1</i> has a large prime factor <i>s</i></li> <li><i>r-1</i> has a large prime factor <i>t</i></li>
</ul>
<p>Using a strong prime in cryptography guards against easy factoring with algorithms like Pollard's Rho. Rivest and Silverman (1999) present a case that using strong primes is unnecessary, and most modern cryptographic systems agree. First, the smoothness does not affect more modern factoring methods such as ECM. Second, modern factoring methods like GNFS are far faster than either method so makes the point moot. Third, due to key size growth and advances in factoring and attacks, for practical purposes, using large random primes offers security equivalent to strong primes.</p>
<p>Similar to &quot;random_nbit_prime&quot;, the result will be a BigInt if the number of bits is greater than the native bit size. For better performance with large bit sizes, install Math::Prime::Util::GMP.</p> <h3>random_proven_prime</h3>
<pre>  my $bigprime = random_proven_prime(512);
</pre>
<p>Constructs an n-bit random proven prime. Internally this may use &quot;is_provable_prime&quot;(&quot;random_nbit_prime&quot;) or &quot;random_maurer_prime&quot; depending on the platform and bit size.</p> <h3>random_proven_prime_with_cert</h3>
<pre>  my($n, $cert) = random_proven_prime_with_cert(512);
</pre>
<p>Similar to &quot;random_proven_prime&quot;, but returns a two-element array containing the n-bit provable prime along with a primality certificate. The certificate is the same as produced by &quot;prime_certificate&quot; or &quot;is_provable_prime_with_cert&quot;, and can be parsed by &quot;verify_prime&quot; or any other software that understands MPU primality certificates.</p> <h3>random_maurer_prime</h3>
<pre>  my $bigprime = random_maurer_prime(512);
</pre>
<p>Construct an n-bit provable prime, using the FastPrime algorithm of Ueli Maurer (1995). This is the same algorithm used by Crypt::Primes. Similar to &quot;random_nbit_prime&quot;, the result will be a BigInt if the number of bits is greater than the native bit size.</p>
<p>The performance with Math::Prime::Util::GMP installed is hundreds of times faster, so it is highly recommended.</p>
<p>The differences between this function and that in Crypt::Primes are described in the &quot;SEE ALSO&quot; section.</p>
<p>Internally this additionally runs the BPSW probable prime test on every partial result, and constructs a primality certificate for the final result, which is verified. These provide additional checks that the resulting value has been properly constructed.</p>
<p>If you don't need absolutely proven results, then it is somewhat faster to use &quot;random_nbit_prime&quot; either by itself or with some additional tests, e.g. &quot;miller_rabin_random&quot; and/or &quot;is_frobenius_underwood_pseudoprime&quot;. One could also run &quot;is_provable_prime&quot; on the result, but this will be slow.</p> <h3>random_maurer_prime_with_cert</h3>
<pre>  my($n, $cert) = random_maurer_prime_with_cert(512);
</pre>
<p>As with &quot;random_maurer_prime&quot;, but returns a two-element array containing the n-bit provable prime along with a primality certificate. The certificate is the same as produced by &quot;prime_certificate&quot; or &quot;is_provable_prime_with_cert&quot;, and can be parsed by &quot;verify_prime&quot; or any other software that understands MPU primality certificates. The proof construction consists of a single chain of &quot;BLS3&quot; types.</p> <h3>random_shawe_taylor_prime</h3>
<pre>  my $bigprime = random_shawe_taylor_prime(8192);
</pre>
<p>Construct an n-bit provable prime, using the Shawe-Taylor algorithm in section C.6 of FIPS 186-4. This uses 512 bits of randomness and SHA-256 as the hash. This is a slightly simpler and older (1986) method than Maurer's 1995 construction. It is a bit faster than Maurer's method, and uses less system entropy for large sizes. The primary reason to use this rather than Maurer's method is to use the FIPS 186-4 algorithm.</p>
<p>Similar to &quot;random_nbit_prime&quot;, the result will be a BigInt if the number of bits is greater than the native bit size. For better performance with large bit sizes, install Math::Prime::Util::GMP. Also see &quot;random_maurer_prime&quot; and &quot;random_proven_prime&quot;.</p>
<p>Internally this additionally runs the BPSW probable prime test on every partial result, and constructs a primality certificate for the final result, which is verified. These provide additional checks that the resulting value has been properly constructed.</p> <h3>random_shawe_taylor_prime_with_cert</h3>
<pre>  my($n, $cert) = random_shawe_taylor_prime_with_cert(4096);
</pre>
<p>As with &quot;random_shawe_taylor_prime&quot;, but returns a two-element array containing the n-bit provable prime along with a primality certificate. The certificate is the same as produced by &quot;prime_certificate&quot; or &quot;is_provable_prime_with_cert&quot;, and can be parsed by &quot;verify_prime&quot; or any other software that understands MPU primality certificates. The proof construction consists of a single chain of &quot;Pocklington&quot; types.</p> <h3>random_semiprime</h3>
<p>Takes a positive integer number of bits &quot;bits&quot;, returns a random semiprime of exactly &quot;bits&quot; bits. The result has exactly two prime factors (hence semiprime).</p>
<p>The factors will be approximately equal size, which is typical for cryptographic use. For example, a 64-bit semiprime of this type is the product of two 32-bit primes. &quot;bits&quot; must be 4 or greater.</p>
<p>Some effort is taken to select uniformly from the universe of &quot;bits&quot;-bit semiprimes. This takes slightly longer than some methods that do not select uniformly.</p> <h3>random_unrestricted_semiprime</h3>
<p>Takes a positive integer number of bits &quot;bits&quot;, returns a random semiprime of exactly &quot;bits&quot; bits. The result has exactly two prime factors (hence semiprime).</p>
<p>The factors are uniformly selected from the universe of all &quot;bits&quot;-bit semiprimes. This means semiprimes with one factor equal to 2 will be most common, 3 next most common, etc. &quot;bits&quot; must be 3 or greater.</p>
<p>Some effort is taken to select uniformly from the universe of &quot;bits&quot;-bit semiprimes. This takes slightly longer than some methods that do not select uniformly.</p> <h2>UTILITY FUNCTIONS</h2> <h3>prime_precalc</h3>
<pre>  prime_precalc( 1_000_000_000 );
</pre>
<p>Let the module prepare for fast operation up to a specific number. It is not necessary to call this, but it gives you more control over when memory is allocated and gives faster results for multiple calls in some cases. In the current implementation this will calculate a sieve for all numbers up to the specified number.</p> <h3>prime_memfree</h3>
<pre>  prime_memfree;
</pre>
<p>Frees any extra memory the module may have allocated. Like with &quot;prime_precalc&quot;, it is not necessary to call this, but if you're done making calls, or want things cleaned up, you can use this. The object method might be a better choice for complicated uses.</p> <h3>Math::Prime::Util::MemFree-&gt;new</h3>
<pre>  use Math::Prime::Util::MemFree;
  my $mf = Math::Prime::Util::MemFree-&gt;new;
  # perform operations.  When $mf goes out of scope, memory will be recovered.
</pre>
<p>This is a more robust way of making sure any cached memory is freed, as it will be handled by the last &quot;MemFree&quot; object leaving scope. This means if your routines were inside an eval that died, things will still get cleaned up. If you call another function that uses a MemFree object, the cache will stay in place because you still have an object.</p> <h3>prime_get_config</h3>
<pre>  my $cached_up_to = prime_get_config-&gt;{'precalc_to'};
  # Print all configuration
  my $r=prime_get_config();
  say &quot;$_ $r-&gt;{$_}&quot; for sort (keys %$r);
</pre>
<p>Returns a reference to a hash of the current settings. The hash is a copy of the configuration, so changing it has no effect. The settings include:</p>

<pre>  verbose         verbose level.  1 or more will result in extra output.
  bigintclass     the bigint type name (default Math::BigInt)
  precalc_to      primes up to this number are calculated
  maxbits         the maximum number of bits for native operations
  xs              0 or 1, indicating the XS code is available
  gmp             0 or 1, indicating GMP code is available
  maxparam        the largest value for most functions, without bigint
  maxdigits       the max digits in a number, without bigint
  maxprime        the largest representable prime, without bigint
  maxprimeidx     the index of maxprime, without bigint
  assume_rh       whether to assume the Riemann hypothesis (default 0)
  secure          disable ability to manually seed the CSPRNG
</pre> <h3>prime_set_config</h3>
<pre>  prime_set_config( assume_rh =&gt; 1 );
  prime_set_config(bigint=&gt;Math::GMPz);
</pre>
<p>Allows setting of some parameters. Currently the only parameters are:</p>

<pre>  verbose      The default setting of 0 will generate no extra output.
               Setting to 1 or higher results in extra output.  For
               example, at setting 1 the AKS algorithm will indicate
               the chosen r and s values.  At setting 2 it will output
               a sequence of dots indicating progress.  Similarly, for
               random_maurer_prime, setting 3 shows real time progress.
               Factoring large numbers is another place where verbose
               settings can give progress indications.
  bigint       You can give either a single object (e.g. a value of the
               class you want), or a comma separated list of class names.
               The first class we can load will be used for all operations
               that use a bigint.
               A warning will be produced if one was not found.
  trybigint    Exactly the same behavior as C&lt;bigint&gt; but no warning
               will be output if we couldn't load anything from the list.
  xs           Allows turning off the XS code, forcing the Pure Perl
               code to be used.  Set to 0 to disable XS, set to 1 to
               re-enable.  You probably will never want to do this.
  gmp          Allows turning off the use of L&lt;Math::Prime::Util::GMP&gt;,
               which means using Pure Perl code for big numbers.  Set
               to 0 to disable GMP, set to 1 to re-enable.
               You probably will never want to do this.
  assume_rh    Allows functions to assume the Riemann hypothesis is
               true if set to 1.  This defaults to 0.  Currently this
               setting only impacts prime count lower and upper
               bounds, but could later be applied to other areas such
               as primality testing.  A later version may also have a
               way to indicate whether no RH, RH, GRH, or ERH is to
               be assumed.
  secure       The CSPRNG may no longer be manually seeded.  Once set,
               this option cannot be disabled.  L&lt;/srand&gt; will croak
               if called, and L&lt;/csrand&gt; will croak if called with any
               arguments.  L&lt;/csrand&gt; with no arguments is still allowed,
               as that will use system entropy without giving anything
               to the caller.  The point of this option is to ensure that
               any called functions do not try to control the RNG.
</pre> <h2>FACTORING FUNCTIONS</h2> <h3>factor</h3>
<pre>  my @factors = factor(3_369_738_766_071_892_021);
  # returns (204518747,16476429743)
</pre>
<p>Produces the prime factors of a positive number input, in numerical order. The product of the returned factors will be equal to the input. &quot;n = 1&quot; will return an empty list, and &quot;n = 0&quot; will return 0. This matches Pari.</p>
<p>In scalar context, returns Ω(n), the total number of prime factors (OEIS A001222 &lt;http://oeis.org/A001222&gt;). This corresponds to Pari's bigomega(n) function and Mathematica's &quot;PrimeOmega[n]&quot; function. This is the same result that we would get if we evaluated the resulting array in scalar context.</p>
<p>The current algorithm does a little trial division, a check for perfect powers, followed by combinations of Pollard's Rho, SQUFOF, and Pollard's p-1. The combination is applied to each non-prime factor found.</p>
<p>Factoring bigints works with pure Perl, and can be very handy on 32-bit machines for numbers just over the 32-bit limit, but it can be <b>very</b> slow for &quot;hard&quot; numbers. Installing the Math::Prime::Util::GMP module will speed up bigint factoring a <b>lot</b>, and all future effort on large number factoring will be in that module. If you do not have that module for some reason, use the GMP or Pari version of bigint if possible (e.g. &quot;use bigint try =&gt; 'GMP,Pari'&quot;), which will run 2-3x faster (though still 100x slower than the real GMP code).</p> <h3>factor_exp</h3>
<pre>  my @factor_exponent_pairs = factor_exp(29513484000);
  # returns ([2,5], [3,4], [5,3], [7,2], [11,1], [13,2])
  # factor(29513484000)
  # returns (2,2,2,2,2,3,3,3,3,5,5,5,7,7,11,13,13)
</pre>
<p>Produces pairs of prime factors and exponents in numerical factor order. This is more convenient for some algorithms. This is the same form that Mathematica's &quot;FactorInteger[n]&quot; and Pari/GP's &quot;factorint&quot; functions return. Note that Math::Pari transposes the Pari result matrix.</p>
<p>In scalar context, returns ω(n), the number of unique prime factors (OEIS A001221 &lt;http://oeis.org/A001221&gt;). This corresponds to Pari's omega(n) function and Mathematica's &quot;PrimeNu[n]&quot; function. This is the same result that we would get if we evaluated the resulting array in scalar context.</p>
<p>The internals are identical to &quot;factor&quot;, so all comments there apply. Just the way the factors are arranged is different.</p> <h3>divisors</h3>
<pre>  my @divisors = divisors(30);   # returns (1, 2, 3, 5, 6, 10, 15, 30)
</pre>
<p>Produces all the divisors of a positive number input, including 1 and the input number. The divisors are a power set of multiplications of the prime factors, returned as a uniqued sorted list. The result is identical to that of Pari's &quot;divisors&quot; and Mathematica's &quot;Divisors[n]&quot; functions.</p>
<p>In scalar context this returns the sigma0 function (see Hardy and Wright section 16.7). This is OEIS A000005 &lt;http://oeis.org/A000005&gt;. The result is identical to evaluating the array in scalar context, but more efficient. This corresponds to Pari's &quot;numdiv&quot; and Mathematica's &quot;DivisorSigma[0,n]&quot; functions.</p>
<p>Also see the &quot;fordivisors&quot; function for looping over the divisors.</p>
<p>When &quot;n=0&quot; we return the empty set (zero in scalar context).</p>
<p>An optional second positive integer argument &quot;k&quot; indicates that the results should not include any value larger than &quot;k&quot;. This is especially useful when the number has thousands of divisors and we may only be interested in the small ones.</p> <h3>trial_factor</h3>
<pre>  my @factors = trial_factor($n);
</pre>
<p>Produces the prime factors of a positive number input using trial division. The factors will be in numerical order. For large inputs this will be very slow.</p>
<p>An optional second argument will indicate an upper limit for factors. Factors 2, 3, and 5 are always pulled out. Factors larger than the second argument will not be found and hence the last value in the list might be composite.</p>
<p>Like all the specific-algorithm *_factor routines, this is not exported unless explicitly requested.</p> <h3>fermat_factor</h3>
<pre>  my @factors = fermat_factor($n);
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. The particular algorithm is Knuth's algorithm C. For small inputs this will be very fast, but it slows down quite rapidly as the number of digits increases. It is very fast for inputs with a factor close to the midpoint (e.g. a semiprime p*q where p and q are the same number of digits).</p> <h3>holf_factor</h3>
<pre>  my @factors = holf_factor($n);
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. An optional number of rounds can be given as a second parameter. It is possible the function will be unable to find a factor, in which case a single element, the input, is returned. This uses Hart's One Line Factorization with no premultiplier. It is an interesting alternative to Fermat's algorithm, and there are some inputs it can rapidly factor. Overall it has the same advantages and disadvantages as Fermat's method.</p> <h3>lehman_factor</h3>
<pre>  my @factors = lehman_factor($n);
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. An optional argument, defaulting to 0 (false), indicates whether to run trial division. Without trial division, is possible the function will be unable to find a factor, in which case a single element, the input, is returned.</p>
<p>This is Warren D. Smith's Lehman core with minor modifications. It is limited to 42-bit inputs: &quot;n &lt; 8796393022208&quot;.</p> <h3>squfof_factor</h3>
<pre>  my @factors = squfof_factor($n);
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. An optional number of rounds can be given as a second parameter. It is possible the function will be unable to find a factor, in which case a single element, the input, is returned. This function typically runs very fast.</p> <h3>prho_factor</h3>
<p>Pollard's rho factoring algorithm. See &quot;pbrent_factor&quot; for the shared description of both functions.</p> <h3>pbrent_factor</h3>
<pre>  my @factors = prho_factor($n);
  my @factors = pbrent_factor($n);
  # Use a very small number of rounds
  my @factors = prho_factor($n, 1000);
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. An optional number of rounds can be given as a second parameter. These attempt to find a single factor using Pollard's Rho algorithm, either the original version or Brent's modified version. These are more specialized algorithms usually used for pre-factoring very large inputs, as they are very fast at finding small factors.</p> <h3>pminus1_factor</h3>
<pre>  my @factors = pminus1_factor($n);
  my @factors = pminus1_factor($n, 1_000);          # set B1 smoothness
  my @factors = pminus1_factor($n, 1_000, 50_000);  # set B1 and B2
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. This is Pollard's &quot;p-1&quot; method, using two stages with default smoothness settings of 1_000_000 for B1, and &quot;10 * B1&quot; for B2. This method can rapidly find a factor &quot;p&quot; of &quot;n&quot; where &quot;p-1&quot; is smooth (it has no large factors).</p> <h3>pplus1_factor</h3>
<pre>  my @factors = pplus1_factor($n);
  my @factors = pplus1_factor($n, 1_000);          # set B1 smoothness
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. This is Williams' &quot;p+1&quot; method, using one stage and two predefined initial points.</p> <h3>cheb_factor</h3>
<pre>  my @factors = cheb_factor($n);
  my @factors = cheb_factor($n, 1_000);          # set B1 smoothness
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. This uses the properties of Chebyshev polynomials (particularly that &quot;T_mn(x) = T_m(T_n(x))&quot;) and their relationship with the Lucas sequence, to find factors if &quot;p-1&quot; or &quot;p+1&quot; is smooth.</p>
<p>This generally works better than our &quot;pplus1_factor&quot;, but is slower than our &quot;pminus1_factor&quot;.</p> <h3>ecm_factor</h3>
<pre>  my @factors = ecm_factor($n);
  my @factors = ecm_factor($n, 100, 400, 10);      # B1, B2, # of curves
</pre>
<p>Produces factors, not necessarily prime, of the positive number input. This is the elliptic curve method using two stages.</p> <h2>MATHEMATICAL FUNCTIONS</h2> <h3>ExponentialIntegral</h3>
<pre>  my $Ei = ExponentialIntegral($x);
</pre>
<p>Given a non-zero floating point input &quot;x&quot;, this returns the real-valued exponential integral of &quot;x&quot;, defined as the integral of &quot;e^t/t dt&quot; from &quot;-infinity&quot; to &quot;x&quot;.</p>
<p>For non-BigFloat inputs, the result should be accurate to at least 14 digits.</p>
<p>For BigFloat inputs, full accuracy and performance is obtained only if Math::Prime::Util::GMP is installed. If this module is not available, then other methods are used and give at least 14 digits of accuracy: continued fractions (&quot;x &lt; -1&quot;), rational Chebyshev approximation (&quot;-1 &lt; x &lt; 0&quot;), a convergent series (small positive &quot;x&quot;), or an asymptotic divergent series (large positive &quot;x&quot;). The <b>accuracy()</b> setting of the input is used to determine the output accuracy.</p> <h3>LogarithmicIntegral</h3>
<pre>  my $li = LogarithmicIntegral($x);
</pre>
<p>Given a non-negative floating point input, returns the floating point logarithmic integral of &quot;x&quot;, defined as the integral of &quot;dt/ln t&quot; from 0 to &quot;x&quot;. If given a negative input, the function will croak. The function returns 0 at &quot;x = 0&quot;, and &quot;-infinity&quot; at &quot;x = 1&quot;.</p>
<p>This is often known as li(x). A related function is the offset logarithmic integral, sometimes known as Li(x) which avoids the singularity at 1. It may be defined as &quot;Li(x) = li(x) - li(2)&quot;. Crandall and Pomerance use the term &quot;li0&quot; for this function, and define &quot;li(x) = Li0(x) - li0(2)&quot;. Due to this terminology confusion, it is important to check which exact definition is being used.</p>
<p>For non-BigFloat objects, the result should be accurate to at least 14 digits.</p>
<p>For BigFloat inputs, full accuracy and performance is obtained only if Math::Prime::Util::GMP is installed. The <b>accuracy()</b> setting of the input is used to determine the output accuracy.</p> <h3>RiemannZeta</h3>
<pre>  my $z = RiemannZeta($s);
</pre>
<p>Given a non-negative floating point input &quot;s&quot;, returns the floating point value of ζ(s)-1, where ζ(s) is the Riemann zeta function. One is subtracted to ensure maximum precision for large values of &quot;s&quot;. The zeta function is the sum from k=1 to infinity of &quot;1 / k^s&quot;. This function only uses real arguments, so is more properly the Euler Zeta function.</p>
<p>For non-BigFloat objects, the result should be accurate to at least 14 digits. The XS code uses a rational Chebyshev approximation between 0.5 and 5, and a series for other values. The PP code uses an identical series for all values.</p>
<p>For BigFloat inputs, full accuracy and performance is obtained only if Math::Prime::Util::GMP is installed. If this module is not available, then other methods are used and give at least 14 digits of accuracy: Either Borwein (1991) algorithm 2, or the basic series. Math::BigFloat RT 43692 &lt;https://rt.cpan.org/Ticket/Display.html?id=43692&gt; can produce incorrect high-accuracy computations when GMP is not used. The <b>accuracy()</b> setting of the input is used to determine the output accuracy.</p> <h3>RiemannR</h3>
<pre>  my $r = RiemannR($x);
</pre>
<p>Given a positive non-zero floating point input, returns the floating point value of Riemann's R function. Riemann's R function gives a very close approximation to the prime counting function.</p>
<p>For non-BigFloat objects, the result should be accurate to at least 14 digits.</p>
<p>For BigFloat inputs, full accuracy and performance is obtained only if Math::Prime::Util::GMP is installed. If that module is not available, accuracy should be 35 digits. The <b>accuracy()</b> setting of the input is used to determine the output accuracy.</p> <h3>LambertW</h3>
<p>Returns the principal branch of the Lambert W function of a real value. Given a value &quot;k&quot; this solves for &quot;W&quot; in the equation &quot;k = We^W&quot;. The input must not be less than &quot;-1/e&quot;. This corresponds to Pari's &quot;lambertw&quot; function and Mathematica's &quot;ProductLog&quot; / &quot;LambertW&quot; function.</p>
<p>This function handles all real value inputs with non-complex return values from the principal branch. Pari/GP's &quot;lambertw&quot; prior to 2.15 (2022) was a subset of this. Recent Pari/GP and Mathematica both have more complete functions with both branches, and support for complex arguments and results.</p>
<p>Calculation will be done with C long doubles if the input is a standard scalar, but if the input is a BigFloat type, then extended precision results will be generated. The <b>accuracy()</b> setting of the input is used to determine the output accuracy.</p>
<p>Speed of the native code is about half of the fastest native code (Veberic's C++), and about 10x faster than Pari/GP. However the bignum calculation is slower than Pari/GP.</p> <h3>Pi</h3>
<pre>  my $tau = 2 * Pi;     # $tau = 6.28318530717959
  my $tau = 2 * Pi(40); # $tau = 6.283185307179586476925286766559005768394
</pre>
<p>With no arguments, returns the value of Pi as an NV. With a positive integer argument, returns the value of Pi with the requested number of digits (including the leading 3). The return value will be an NV if the number of digits fits in an NV (typically 15 or less), or a Math::BigFloat object otherwise.</p>
<p>For sizes over 10k digits, having either Math::Prime::Util::GMP or Math::BigInt::GMP installed will help performance. For sizes over 50k, GMP is highly recommended.</p> <h2>PLATFORM INTROSPECTION</h2> <h3>OVERVIEW</h3>
<p>We include a number of non-exported functions that are useful for internal use but can also be useful for users. These functions are subject to change or deletion in future revisions.</p> <h3>_uvsize</h3>
<p>Returns the size of a UV in bytes (typically 4 or 8). The size of the basic integer type used in Perl and the C library.</p> <h3>_uvbits</h3>
<p>Returns the size of a UV in bits (typically 32 or 64).</p> <h3>_ivsize</h3>
<p>Returns the size of an IV in bytes (typically 4 or 8). This is going to be the same as &quot;_uvsize&quot;.</p> <h3>_nvsize</h3>
<p>Returns the size of an NV in bytes (typically 4, 8, or 16). It's quite possible other sizes could be seen on non-standard configurations. Usually we won't care about this directly.</p> <h3>_nvmantbits</h3>
<p>Returns the size of the mantissa of Perl's NV floating point type, in bits. This can vary widely, with &quot;23, 52, 112&quot; all possible from mainstream platforms and other numbers possible.</p>
<p>This gives the actual mantissa bits, not counting the implicit 1. The significand precision is therefore one higher than the value returned by this function. A typical IEEE-754 double will report 52 here, which means integers up to &quot;2^53-1&quot; are able to be accurately stored.</p>
<p>Perl prior to 5.23 did not configure this at build time. We will guess based on the byte size of the NV on an IEEE-754 machine.</p> <h3>_nvmantdigits</h3>
<p>How many full decimal integer digits able to be stored in an NV.</p> <h2>EXAMPLES</h2>
<p>Print Fibonacci numbers:</p>

<pre>    perl -Mntheory=:all -E 'say lucasu(1,-1,$_) for 0..20'
</pre>
<p>Print strong pseudoprimes to base 17 up to 10M:</p>

<pre>    # Similar to A001262's isStrongPsp function, but much faster
    perl -MMath::Prime::Util=:all -E 'foroddcomposites { say if is_strong_pseudoprime($_,17) } 10000000;'
</pre>
<p>Print some primes above 64-bit range:</p>

<pre>    perl -MMath::Prime::Util=:all -Mbigint -E 'my $start=100000000000000000000; say join &quot;\n&quot;, @{primes($start,$start+1000)}'
    # Another way
    perl -MMath::Prime::Util=:all -E 'forprimes { say } &quot;100000000000000000039&quot;, &quot;100000000000000000993&quot;'
    # Similar using Math::Pari:
    # perl -MMath::Pari=:int,PARI,nextprime -E 'my $start = PARI &quot;100000000000000000000&quot;; my $end = $start+1000; my $p=nextprime($start); while ($p &lt;= $end) { say $p; $p = nextprime($p+1); }'
</pre>
<p>Generate Carmichael numbers (OEIS A002997 &lt;http://oeis.org/A002997&gt;):</p>

<pre>    perl -Mntheory=:all -E 'foroddcomposites { say if is_carmichael($_) } 1e6;'
    # Less efficient, similar to Mathematica or MAGMA:
    perl -Mntheory=:all -E 'foroddcomposites { say if $_ % carmichael_lambda($_) == 1 } 1e6;'
</pre>
<p>Examining the η3(x) function of Planat and Solé (2011):</p>

<pre>  sub nu3 {
    my $n = shift;
    my $phix = chebyshev_psi($n);
    my $nu3 = 0;
    foreach my $nu (1..3) {
      $nu3 += (moebius($nu)/$nu)*LogarithmicIntegral($phix**(1/$nu));
    }
    return $nu3;
  }
  say prime_count(1000000);
  say prime_count_approx(1000000);
  say nu3(1000000);
</pre>
<p>Construct and use a Sophie-Germain prime iterator:</p>

<pre>  sub make_sophie_germain_iterator {
    my $p = shift || 2;
    my $it = prime_iterator($p);
    return sub {
      do { $p = $it-&gt;() } while !is_prime(2*$p+1);
      $p;
    };
  }
  my $sgit = make_sophie_germain_iterator();
  print $sgit-&gt;(), &quot;\n&quot;  for 1 .. 10000;
</pre>
<p>Project Euler, problem 3 (Largest prime factor):</p>

<pre>  use Math::Prime::Util qw/factor/;
  use bigint;  # Only necessary for 32-bit machines.
  say 0+(factor(600851475143))[-1]
</pre>
<p>Project Euler, problem 7 (10001st prime):</p>

<pre>  use Math::Prime::Util qw/nth_prime/;
  say nth_prime(10_001);
</pre>
<p>Project Euler, problem 10 (summation of primes):</p>

<pre>  use Math::Prime::Util qw/sum_primes/;
  say sum_primes(2_000_000);
  #  ... or do it a little more manually ...
  use Math::Prime::Util qw/forprimes/;
  my $sum = 0;
  forprimes { $sum += $_ } 2_000_000;
  say $sum;
  #  ... or do it using a big list ...
  use Math::Prime::Util qw/vecsum primes/;
  say vecsum( @{primes(2_000_000)} );
</pre>
<p>Project Euler, problem 21 (Amicable numbers):</p>

<pre>  use Math::Prime::Util qw/divisor_sum/;
  my $sum = 0;
  foreach my $x (1..10000) {
    my $y = divisor_sum($x)-$x;
    $sum += $x + $y if $y &gt; $x &amp;&amp; $x == divisor_sum($y)-$y;
  }
  say $sum;
  # Or using a pipeline:
  use Math::Prime::Util qw/vecsum divisor_sum/;
  say vecsum( map { divisor_sum($_) }
              grep { my $y = divisor_sum($_)-$_;
                     $y &gt; $_ &amp;&amp; $_==(divisor_sum($y)-$y) }
              1 .. 10000 );
</pre>
<p>Project Euler, problem 41 (Pandigital prime), brute force command line:</p>

<pre>  perl -MMath::Prime::Util=primes,vecfirst -E 'say vecfirst { /1/&amp;&amp;/2/&amp;&amp;/3/&amp;&amp;/4/&amp;&amp;/5/&amp;&amp;/6/&amp;&amp;/7/} reverse @{primes(1000000,9999999)};'
</pre>
<p>Project Euler, problem 47 (Distinct primes factors):</p>

<pre>  use Math::Prime::Util qw/pn_primorial factor_exp/;
  my $n = pn_primorial(4);  # Start with the first 4-factor number
  # factor_exp in scalar context returns the number of distinct prime factors
  $n++ while (factor_exp($n) != 4 || factor_exp($n+1) != 4 || factor_exp($n+2) != 4 || factor_exp($n+3) != 4);
  say $n;
</pre>
<p>Project Euler, problem 69, stupid brute force solution (about 1 second):</p>

<pre>  use Math::Prime::Util qw/euler_phi/;
  my ($maxn, $maxratio) = (0,0);
  foreach my $n (1..1000000) {
    my $ndivphi = $n / euler_phi($n);
    ($maxn, $maxratio) = ($n, $ndivphi) if $ndivphi &gt; $maxratio;
  }
  say &quot;$maxn  $maxratio&quot;;
</pre>
<p>Here is the right way to do PE problem 69 (under 0.03s):</p>

<pre>  use Math::Prime::Util qw/pn_primorial/;
  my $n = 0;
  $n++ while pn_primorial($n+1) &lt; 1000000;
  say pn_primorial($n);
</pre>
<p>Project Euler, problem 187, stupid brute force solution, 1 to 2 minutes:</p>

<pre>  use Math::Prime::Util qw/forcomposites factor/;
  my $nsemis = 0;
  forcomposites { $nsemis++ if scalar factor($_) == 2; } int(10**8)-1;
  say $nsemis;
</pre>
<p>Here is one of the best ways for PE187: under 20 milliseconds from the command line. Much faster than Pari, and competitive with Mathematica.</p>

<pre>  use Math::Prime::Util qw/forprimes prime_count/;
  my $limit = shift || int(10**8);
  $limit--;
  my ($sum, $pc) = (0, 1);
  forprimes {
    $sum += prime_count(int($limit/$_)) + 1 - $pc++;
  } int(sqrt($limit));
  say $sum;
</pre>
<p>To get the result of &quot;matches&quot; in Math::Factor::XS:</p>

<pre>  use Math::Prime::Util qw/divisors/;
  sub matches {
    my @d = divisors(shift);
    return map { [$d[$_],$d[$#d-$_]] } 1..(@d-1)&gt;&gt;1;
  }
  my $n = 139650;
  say &quot;$n = &quot;, join(&quot; = &quot;, map { &quot;$_-&gt;[0]·$_-&gt;[1]&quot; } matches($n));
</pre>
<p>or its &quot;matches&quot; function with the &quot;skip_multiples&quot; option:</p>

<pre>  sub matches {
    my @d = divisors(shift);
    return map { [$d[$_],$d[$#d-$_]] }
           grep { my $div=$d[$_]; !scalar(grep {!($div % $d[$_])} 1..$_-1) }
           1..(@d-1)&gt;&gt;1; }
  }
</pre>
<p>Compute OEIS A054903 &lt;http://oeis.org/A054903&gt; just like CRG4s Pari example:</p>

<pre>  use Math::Prime::Util qw/forcomposites divisor_sum/;
  forcomposites {
    say if divisor_sum($_)+6 == divisor_sum($_+6)
  } 9,1e7;
</pre>
<p>Construct the table shown in OEIS A046147 &lt;http://oeis.org/A046147&gt;:</p>

<pre>  use Math::Prime::Util qw/znorder euler_phi gcd/;
  foreach my $n (1..100) {
    if (!znprimroot($n)) {
      say &quot;$n -&quot;;
    } else {
      my $phi = euler_phi($n);
      my @r = grep { gcd($_,$n) == 1 &amp;&amp; znorder($_,$n) == $phi } 1..$n-1;
      say &quot;$n &quot;, join(&quot; &quot;, @r);
    }
  }
</pre>
<p>Find the 7-digit palindromic primes in the first 20k digits of Pi:</p>

<pre>  use Math::Prime::Util qw/Pi is_prime/;
  my $pi = &quot;&quot;.Pi(20000);  # make sure we only stringify once
  for my $pos (2 .. length($pi)-7) {
    my $s = substr($pi, $pos, 7);
    say &quot;$s at $pos&quot; if $s eq reverse($s) &amp;&amp; is_prime($s);
  }
  # Or we could use the regex engine to find the palindromes:
  while ($pi =~ /(([1379])(\d)(\d)\d\4\3\2)/g) {
    say &quot;$1 at &quot;,pos($pi)-7 if is_prime($1)
  }
</pre>
<p>The Bell numbers &lt;https://en.wikipedia.org/wiki/Bell_number&gt; B_n:</p>

<pre>  sub B { my $n = shift; vecsum(map { stirling($n,$_,2) } 0..$n) }
  say &quot;$_  &quot;,B($_) for 1..50;
</pre>
<p>Recognizing tetrahedral numbers (OEIS A000292 &lt;http://oeis.org/A000292&gt;):</p>

<pre>  sub is_tetrahedral {
    my $n6 = vecprod(6,shift);
    my $k  = rootint($n6,3);
    vecprod($k,$k+1,$k+2) == $n6;
  }
</pre>
<p>Recognizing powerful numbers (e.g. &quot;ispowerful&quot; from Pari/GP, or our built-in and much faster &quot;is_powerful&quot;):</p>

<pre>  sub ispowerful { (vecall { $_-&gt;[1] &gt; 1 } factor_exp(shift)) ? 1 : 0; }
</pre>
<p>Convert from binary to hex (3000x faster than Math::BaseConvert):</p>

<pre>  my $hex_string = todigitstring(fromdigits($bin_string,2),16);
</pre>
<p>Calculate and print derangements using permutations:</p>

<pre>  my @data = qw/a b c d/;
  forperm { say &quot;@data[@_]&quot; unless vecany { $_[$_]==$_ } 0..$#_ } @data;
  # Using forderange directly is faster
</pre>
<p>Compute the subfactorial of n (OEIS A000166 &lt;http://oeis.org/A000166&gt;):</p>

<pre>  sub my_subfactorial { my $n = shift;
    vecsum(map{ vecprod((-1)**($n-$_),binomial($n,$_),factorial($_)) }0..$n);
  }
</pre>
<p>Compute subfactorial (number of derangements) using simple recursion:</p>

<pre>  sub my_subfactorial { my $n = shift;
    use bigint;
    ($n &lt; 1)  ?  1  :  $n * subfactorial($n-1) + (-1)**$n;
  }
</pre>
<p>Recognize Sidon and sum-free sets. We have specific functions &quot;is_sidon_set&quot; and &quot;is_sumfree_set&quot; that are faster.</p>

<pre>  sub is_sidon { my $set = shift;  my $len = scalar(@$set);
    my $sumset = sumset($set);
    0+(@$sumset==(($len*$len+$len)/2));
  }
  sub is_sum_free { my $set = shift;
    1 - setcontainsany($set,sumset($set));
  }
</pre> <h2>PRIMALITY TESTING NOTES</h2>
<p>Above &quot;2^64&quot;, &quot;is_prob_prime&quot; performs an extra-strong BPSW test &lt;http://en.wikipedia.org/wiki/Baillie-PSW_primality_test&gt; which is fast (a little less than the time to perform 3 Miller-Rabin tests) and has no known counterexamples. If you trust the primality testing done by Pari, Maple, SAGE, FLINT, etc., then this function should be appropriate for you. &quot;is_prime&quot; will do the same BPSW test as well as some additional testing, making it slightly more time consuming but less likely to produce a false result. This is a little more stringent than Mathematica. &quot;is_provable_prime&quot; constructs a primality proof. If a certificate is requested, then either BLS75 theorem 5 or ECPP is performed. Without a certificate, the method is implementation specific (currently it is identical, but later releases may use APRCL). With Math::Prime::Util::GMP installed, this is quite fast through 300 or so digits.</p>
<p>Math systems 35 years ago typically used Miller-Rabin tests with &quot;k&quot; bases (usually fixed bases, sometimes random) for primality testing, but these have generally been replaced by some form of BPSW as used in this module. See Pinch's 1993 paper for examples of why using &quot;k&quot; M-R tests leads to poor results. All common contemporary usage is now some BPSW variant.</p>
<dl> 
<dt>libtommath (previous to 1.1.0)</dt> 
<dd>As of version 1.1.0 (January 2019), this uses strong BPSW and even adds a base 3 strong pseudoprime test. Raku uses this so fixes one of my peeves I had with their design.</dd> 
<dt>GMP/MPIR (previous to 6.2.0)</dt> 
<dd>As of version 6.2.0 (January 2020), this uses strong BPSW and typically adds one random-base strong pseudoprime test in addition.</dd> 
<dt>Math::Pari (previous to Pari 2.3.0)</dt> 
<dd>Pari 2.1.7 is the default version installed with the Math::Pari module. It uses 10 random M-R bases (the PRNG uses a fixed seed set at compile time) and is highly susceptible to false positives. Pari 2.3.0 was released in May 2006 and it uses BPSW (or the APR-CL proof method), which are still used to this day in modern Pari/GP (a great ECPP implementation was added in 2.10 for even better proofs).</dd>
</dl>
<p>Basically the problem with running &quot;k&quot; M-R tests is that it is too easy to get counterexamples, forcing one to use a very large number of tests (at least 20) to avoid frequent false results. Using the BPSW test results in no known counterexamples after 45+ years and runs much faster. It can be enhanced with one or more random bases if one desires, and will <i>still</i> be much faster.</p> <h2>LIMITATIONS</h2>
<p>Perl versions earlier than 5.8.0 have problems doing exact integer math. Some operations will flip signs, and many operations will convert intermediate or output results to doubles, which loses precision on 64-bit systems. This causes numerous functions to not work properly. The test suite will try to determine if your Perl is broken (this only applies to really old versions of Perl compiled for 64-bit when using numbers larger than &quot;~ 2^49&quot;). The best solution is updating to a more recent Perl.</p>
<p>The module is thread-safe and should allow good concurrency on all platforms that support Perl threads except Win32. With Win32, either don't use threads or make sure &quot;prime_precalc&quot; is called before using &quot;primes&quot;, &quot;prime_count&quot;, or &quot;nth_prime&quot; with large inputs. This is <b>only</b> an issue if you use non-Cygwin Win32 <b>and</b> call these routines from within Perl threads.</p>
<p>The block calls like &quot;forprimes&quot;, &quot;vecreduce&quot;, etc. use &quot;MULTICALL&quot;. We optimize away the per-call scope if it looks like it isn't needed. This solves the functional and memory problems seen in RT95409 &lt;https://rt.cpan.org/Ticket/Display.html?id=95409&gt; and RT127605 &lt;https://rt.cpan.org/Ticket/Display.html?id=127605&gt;, while still allowing higher performance on common simple blocks that don't create temporary variables or pass local references out of scope. Double braces for the function, e.g. &quot;forprimes {{ ... }} 50&quot;, can be used to force a separate scope.</p> <h2>SEE ALSO</h2>
<p>This section describes other CPAN modules available that have some feature overlap with this one. Also see the &quot;REFERENCES&quot; section. Please let me know if any of this information is inaccurate. Also note that just because a module doesn't match what I believe are the best set of features doesn't mean it isn't perfect for someone else.</p>
<p>I will use SoE to indicate the Sieve of Eratosthenes, and MPU to denote this module (Math::Prime::Util). Some quick alternatives I can recommend if you don't want to use MPU:</p>
<ul> <li>Math::Prime::FastSieve is the alternative module I use for basic functionality with small integers. It's fast and simple, and has a good set of features.</li> <li>Math::Primality is the alternative module I use for primality testing on bigints. The downside is that it can be slow, and the functions other than primality tests are <i>very</i> slow.</li> <li>Math::Pari if you want the kitchen sink and can install it and handle using it. There are still some functions it doesn't do well (e.g. prime count and nth_prime).</li>
</ul>
<p>Math::Prime::XS has &quot;is_prime&quot; and &quot;primes&quot; functionality. There is no bigint support. The &quot;is_prime&quot; function uses well-written trial division, meaning it is very fast for small numbers, but terribly slow for large 64-bit numbers. MPU is similarly fast with small numbers, but becomes faster as the size increases. MPXS's prime sieve is an unoptimized non-segmented SoE which returns an array. Sieve bases larger than &quot;10^7&quot; start taking inordinately long and using a lot of memory (gigabytes beyond &quot;10^10&quot;). E.g. &quot;primes(10**9, 10**9+1000)&quot; takes 36 seconds with MPXS, but only 0.0001 seconds with MPU.</p>
<p>Math::Prime::FastSieve supports &quot;primes&quot;, &quot;is_prime&quot;, &quot;next_prime&quot;, &quot;prev_prime&quot;, &quot;prime_count&quot;, and &quot;nth_prime&quot;. The caveat is that all functions only work within the sieved range, so are limited to about &quot;10^10&quot;. It uses a fast SoE to generate the main sieve. The sieve is 2-3x slower than the base sieve for MPU, and is non-segmented so cannot be used for larger values. Since the functions work with the sieve, they are very fast. The fast bit-vector-lookup functionality can be replicated in MPU using &quot;prime_precalc&quot; but is not required.</p>
<p>Bit::Vector supports the &quot;primes&quot; and &quot;prime_count&quot; functionality in a somewhat similar way to Math::Prime::FastSieve. It is the slowest of all the XS sieves, and has the most memory use. It is faster than pure Perl code.</p>
<p>Crypt::Primes supports &quot;random_maurer_prime&quot; functionality. MPU has more options for random primes (n-digit, n-bit, ranged, strong, and S-T) in addition to Maurer's algorithm. MPU does not have the critical bug RT81858 &lt;https://rt.cpan.org/Ticket/Display.html?id=81858&gt;. MPU has a more uniform distribution as well as returning a larger subset of primes (RT81871 &lt;https://rt.cpan.org/Ticket/Display.html?id=81871&gt;). MPU does not depend on Math::Pari though can run slow for bigints unless the Math::BigInt::GMP or Math::BigInt::Pari modules are installed. Having Math::Prime::Util::GMP installed makes the speed vastly faster. Crypt::Primes is hardcoded to use Crypt::Random which uses /dev/random (blocking source), while MPU uses its own ChaCha20 implementation seeded from /dev/urandom or Win32. MPU can return a primality certificate. What Crypt::Primes has that MPU does not is the ability to return a generator.</p>
<p>Math::Factor::XS calculates prime factors and factors, which correspond to the &quot;factor&quot; and &quot;divisors&quot; functions of MPU. Its functions do not support bigints. Both are implemented with trial division, meaning they are very fast for really small values, but become very slow as the input gets larger (factoring 19 digit semiprimes is over 1000 times slower). The function &quot;count_prime_factors&quot; can be done in MPU using &quot;scalar factor($n)&quot;. See the &quot;EXAMPLES&quot; section for a 2-line function replicating &quot;matches&quot;.</p>
<p>Math::Big version 1.16 includes features such as computing the first &quot;n&quot; primes, the first &quot;n&quot; digits of Pi, base conversion, and factorial. With the latest versions it is reasonably fast for pure Perl.</p>
<p>Math::Big::Factors supports factorization using wheel factorization (smart trial division). It supports bigints. Unfortunately it is extremely slow on any input that isn't the product of just small factors. Even 7 digit inputs can take hundreds or thousands of times longer to factor than MPU or Math::Factor::XS. 19-digit semiprimes will take <i>hours</i> versus MPU's single milliseconds.</p>
<p>Math::Factoring is a placeholder module for bigint factoring. The latest version, 0.02 from 2012, only correctly supports trial division.</p>
<p>Math::Prime::TiedArray allows random access to a tied primes array, almost identically to what MPU provides in Math::Prime::Util::PrimeArray. MPU has attempted to fix Math::Prime::TiedArray's shift bug (RT58151 &lt;https://rt.cpan.org/Ticket/Display.html?id=58151&gt;). MPU is typically much faster and will use less memory, but there are some cases where MP:TA is faster (MP:TA stores all entries up to the largest request, while MPU:PA stores only a window around the last request).</p>
<p>List::Gen is very interesting and includes a built-in primes iterator as well as a &quot;is_prime&quot; filter for arbitrary sequences. Unfortunately both are very slow.</p>
<p>Math::Primality supports &quot;is_prime&quot;, &quot;is_pseudoprime&quot;, &quot;is_strong_pseudoprime&quot;, &quot;is_strong_lucas_pseudoprime&quot;, &quot;next_prime&quot;, &quot;prev_prime&quot;, &quot;prime_count&quot;, and &quot;is_aks_prime&quot; functionality. This is a great little module that implements primality functionality. It was the first CPAN module to support the BPSW test. All inputs are processed using GMP, so it of course supports bigints. In fact, Math::Primality was made originally with bigints in mind, while MPU was originally targeted to native integers, but both have added better support for the other. The main differences are extra functionality (MPU has more functions) and performance. With native integer inputs, MPU is generally much faster, especially with &quot;prime_count&quot;. For bigints, MPU is slower unless the Math::Prime::Util::GMP module is installed, in which case MPU is 2-4x faster. Math::Primality also installs a &quot;primes.pl&quot; program, but it has much less functionality than the one included with MPU.</p>
<p>Math::NumSeq does not have a one-to-one mapping between functions in MPU, but it does offer a way to get many similar results such as primes, twin primes, Sophie-Germain primes, lucky primes, moebius, divisor count, factor count, Euler totient, primorials, etc. Math::NumSeq is set up for accessing these values in order rather than for arbitrary values, though a few sequences support random access. The primary advantage I see is the uniform access mechanism for a <i>lot</i> of sequences. For those methods that overlap, MPU is usually much faster. Importantly, most of the sequences in Math::NumSeq are limited to 32-bit indices.</p>
<p>Math::PlanePath::RationalsTree enumerates fractions in various trees including the Calkin-Wilf and Stern-Brocot trees. All values must fit in native integers. There is a wealth of information in its documentation.</p>
<p>&quot;cr_combine&quot; in Math::ModInt::ChineseRemainder is similar to MPU's &quot;chinese&quot;, and in fact they use the same algorithm. The former module uses caching of moduli to speed up further operations. MPU does not do this. This would only be important for cases where the lcm is larger than a native int (noting that use in cryptography would always have large moduli).</p>
<p>For combinations and permutations there are many alternatives. One difference with nearly all of them is that MPU's &quot;forcomb&quot; and &quot;forperm&quot; functions don't operate directly on a user array but on generic indices. Math::Combinatorics and Algorithm::Combinatorics have more features, but will be slower. List::Permutor does permutations with an iterator. Algorithm::FastPermute and Algorithm::Permute are very similar but can be 2-10x faster than MPU (they use the same user-block structure but twiddle the user array each call).</p>
<p>There are numerous modules to perform a set product (also called Cartesian product or cross product). These include Set::Product, Math::Cartesian::Product, Set::Scalar, and Set::CrossProduct, as well as a few others. The Set::CartesianProduct::Lazy module provides random access, albeit rather slowly. Our &quot;forsetproduct&quot; matches Set::Product::XS in both high performance and functionality (that module was written earlier, and our function is nearly identical to &quot;product&quot; in Set::Product::XS).</p>
<p>Math::Pari supports a lot of features, with a great deal of overlap. In general, MPU will be faster for native 64-bit integers, while it differs for bigints (Pari will always be faster if Math::Prime::Util::GMP is not installed; with it, it varies by function). Note that Pari extends many of these functions to other spaces (Gaussian integers, complex numbers, vectors, matrices, polynomials, etc.) which are beyond the realm of this module. Some of the highlights:</p>
<dl> 
<dt>&quot;isprime&quot;</dt> 
<dd>The default Math::Pari is built with Pari 2.1.7. This uses 10 M-R tests with randomly chosen bases (fixed seed, but doesn't reset each invocation like GMP's &quot;is_probab_prime&quot;). This has a much greater chance of false positives compared to the BPSW test -- some composites such as 9, 88831, 38503, etc. (OEIS A141768 &lt;http://oeis.org/A141768&gt;) have a surprisingly high chance of being indicated prime. Using &quot;isprime($n,1)&quot; will perform an &quot;n-1&quot; proof, but this becomes unreasonably slow past 70 or so digits. <p>If Math::Pari is built using Pari 2.3.5 (this requires manual configuration) then the primality tests are completely different. Using &quot;ispseudoprime&quot; will perform a BPSW test and is quite a bit faster than the older test. &quot;isprime&quot; now does an APR-CL proof (fast, but no certificate).</p> <p>Math::Primality uses a strong BPSW test, which is the standard BPSW test based on the 1980 paper. It has no known counterexamples (though like all these tests, we know some exist). Pari 2.3.5 (and through at least 2.6.2) uses an almost-extra-strong BPSW test for its &quot;ispseudoprime&quot; function. This is deterministic for native integers, and should be excellent for bigints, with a slightly lower chance of counterexamples than the traditional strong test. Math::Prime::Util uses the full extra-strong BPSW test, which has an even lower chance of counterexample. With Math::Prime::Util::GMP, &quot;is_prime&quot; adds an extra M-R test using a random base, which further reduces the probability of a composite being allowed to pass.</p> </dd> 
<dt>&quot;primepi&quot;</dt> 
<dd>Only available with version 2.3 of Pari. Similar to MPU's &quot;prime_count&quot; function in API, but uses a naive counting algorithm with its precalculated primes, so is not of practical use. Incidentally, Pari 2.6 (not usable from Perl) has fixed the pre-calculation requirement so it is more useful, but is still thousands of times slower than MPU.</dd> 
<dt>&quot;primes&quot;</dt> 
<dd>Doesn't support ranges, requires bumping up the precalculated primes for larger numbers, which means knowing in advance the upper limit for primes. Support for numbers larger than 400M requires using Pari version 2.3.5. If that is used, sieving is about 2x faster than MPU, but doesn't support segmenting.</dd> 
<dt>&quot;factorint&quot;</dt> 
<dd>Similar to MPU's &quot;factor_exp&quot; though with a slightly different return. MPU offers &quot;factor&quot; for a linear array of prime factors where <br/> n = p1 * p2 * p3 * ... as (p1,p2,p3,...) and &quot;factor_exp&quot; for an array of factor/exponent pairs where: <br/> n = p1^e1 * p2^e2 * ... as ([p1,e1],[p2,e2],...) Pari/GP returns an array similar to the latter. Math::Pari returns a transposed matrix like: <br/> n = p1^e1 * p2^e2 * ... as ([p1,p2,...],[e1,e2,...]) Slower than MPU for all 64-bit inputs on an x86_64 platform, it may be faster for large values on other platforms. With the newer Math::Prime::Util::GMP releases, bigint factoring is slightly faster on average in MPU.</dd> 
<dt>&quot;divisors&quot;</dt> 
<dd>Similar to MPU's &quot;divisors&quot;.</dd> 
<dt>&quot;forprime&quot;, &quot;forcomposite&quot;, &quot;fordiv&quot;, &quot;sumdiv&quot;</dt> 
<dd>Similar to MPU's &quot;forprimes&quot;, &quot;forcomposites&quot;, &quot;fordivisors&quot;, and &quot;divisor_sum&quot;.</dd> 
<dt>&quot;eulerphi&quot;, &quot;moebius&quot;</dt> 
<dd>Similar to MPU's &quot;euler_phi&quot; and &quot;moebius&quot;. MPU is 2-20x faster for native integers. MPU also supported range inputs, which can be much more efficient. With bigint arguments, MPU is slightly faster than Math::Pari if the GMP backend is available, but very slow without.</dd> 
<dt>&quot;gcd&quot;, &quot;lcm&quot;, &quot;kronecker&quot;, &quot;znorder&quot;, &quot;znprimroot&quot;, &quot;znlog&quot;</dt> 
<dd>Similar to MPU's &quot;gcd&quot;, &quot;lcm&quot;, &quot;kronecker&quot;, &quot;znorder&quot;, &quot;znprimroot&quot;, and &quot;znlog&quot;. Pari's &quot;znprimroot&quot; only returns the smallest root for prime powers. The behavior is undefined when the group is not cyclic (sometimes it throws an exception, sometimes it returns an incorrect answer, sometimes it hangs). MPU's &quot;znprimroot&quot; will always return the smallest root if it exists, and &quot;undef&quot; otherwise. Similarly, MPU's &quot;znlog&quot; will return the smallest &quot;x&quot; and work with non-primitive-root &quot;g&quot;, which is similar to Pari/GP 2.6, but not the older versions in Math::Pari. The performance of &quot;znlog&quot; is quite good compared to older Pari/GP, but much worse than 2.6's new methods.</dd> 
<dt>&quot;sigma&quot;</dt> 
<dd>Similar to MPU's &quot;divisor_sum&quot;. MPU is ~10x faster when the result fits in a native integer. Once things overflow it is fairly similar in performance. However, using Math::BigInt can slow things down quite a bit, so for best performance in these cases using a Math::GMP object is best.</dd> 
<dt>&quot;numbpart&quot;, &quot;forpart&quot;</dt> 
<dd>Similar to MPU's &quot;partitions&quot; and &quot;forpart&quot;. These functions were introduced in Pari 2.3 and 2.6, hence are not in Math::Pari. &quot;numbpart&quot; produces identical results to &quot;partitions&quot;, but Pari is <i>much</i> faster. &quot;forpart&quot; is very similar to Pari's function, but produces a different ordering (MPU is the standard anti-lexicographical, Pari uses a size sort). Currently Pari is somewhat faster due to Perl function call overhead. When using restrictions, Pari has much better optimizations.</dd> 
<dt>&quot;eint1&quot;</dt> 
<dd>Similar to MPU's &quot;ExponentialIntegral&quot;.</dd> 
<dt>&quot;zeta&quot;</dt> 
<dd>MPU has &quot;RiemannZeta&quot; which takes non-negative real inputs, while Pari's function supports negative and complex inputs.</dd>
</dl>
<p>Overall, Math::Pari supports a huge variety of functionality and has a sophisticated and mature code base behind it (noting that the Pari library used is about 10 years old now). For native integers, typically Math::Pari will be slower than MPU. For bigints, Math::Pari may be superior and it rarely has any performance surprises. Some of the unique features MPU offers include super fast prime counts, nth_prime, ECPP primality proofs with certificates, approximations and limits for both, random primes, fast Mertens calculations, Chebyshev theta and psi functions, and the logarithmic integral and Riemann R functions. All with fairly minimal installation requirements.</p>
<p>For Python, the package labmath &lt;https://pypi.org/project/labmath/&gt; looks to have similar overall goals.</p> <h2>PERFORMANCE</h2>
<p>First, for those looking for the state of the art non-Perl solutions:</p>
<dl> 
<dt>Primality testing</dt> 
<dd>For general numbers smaller than 2000 or so digits, MPU is the fastest solution I am aware of (it is faster than Pari 2.7, PFGW, and FLINT). For very large inputs, PFGW &lt;http://sourceforge.net/projects/openpfgw/&gt; is the fastest primality testing software I'm aware of. It has fast trial division, and is especially fast on many special forms. It does not have a BPSW test however, and there are quite a few counterexamples for a given base of its PRP test, so it is commonly used for fast filtering of large candidates. A test such as the BPSW test in this module is then recommended.</dd> 
<dt>Primality proofs</dt> 
<dd>Primo &lt;http://www.ellipsa.eu/&gt; is the best method for open source primality proving for inputs over 1000 digits. Primo also does well below that size, but other good alternatives are David Cleaver's mpzaprcl &lt;http://sourceforge.net/projects/mpzaprcl/&gt;, the APRCL from the modern Pari &lt;http://pari.math.u-bordeaux.fr/&gt; package, or the standalone ECPP from this module with large polynomial set.</dd> 
<dt>Factoring</dt> 
<dd>yafu &lt;http://sourceforge.net/projects/yafu/&gt;, msieve &lt;http://sourceforge.net/projects/msieve/&gt;, and gmp-ecm &lt;http://ecm.gforge.inria.fr/&gt; are all good choices for large inputs. The factoring code in this module (and all other CPAN modules) is very limited compared to those.</dd> 
<dt>Primes</dt> 
<dd>primesieve &lt;http://code.google.com/p/primesieve/&gt; and yafu &lt;http://sourceforge.net/projects/yafu/&gt; are the fastest publicly available code I am aware of. Primesieve will additionally take advantage of multiple cores with excellent efficiency. Tomás Oliveira e Silva's private code may be faster for very large values, but isn't available for testing. <p>Note that the Sieve of Atkin is <i>not</i> faster than the Sieve of Eratosthenes when both are well implemented. The only Sieve of Atkin that is even competitive is Bernstein's super optimized <i>primegen</i>, which runs on par with the SoE in this module. The SoE's in Pari, yafu, and primesieve are all faster.</p> </dd> 
<dt>Prime Counts and Nth Prime</dt> 
<dd>The gold standard is currently Kim Walisch's fantastic primecount &lt;https://github.com/kimwalisch/primecount&gt;. For single threaded computations with 64-bit &quot;n&quot;, this module is fairly close in performance. <p>The fastest solution for small inputs is a hybrid table/sieve method. This module does this for values below 60M. As the inputs get larger, either the tables have to grow exponentially or speed must be sacrificed, so eventually we will use methods like LMO.</p> </dd>
</dl> <h3>PRIME COUNTS</h3>
<p>Counting the primes to &quot;800_000_000&quot; (800 million):</p>

<pre>  Time (s)   Module                      Version  Notes
  ---------  --------------------------  -------  -----------
       0.001 Math::Prime::Util           0.37     using extended LMO
       0.007 Math::Prime::Util           0.12     using Lehmer's method
       0.27  Math::Prime::Util           0.17     segmented mod-30 sieve
       0.39  Math::Prime::Util::PP       0.24     Perl (Lehmer's method)
       2.9   Math::Prime::FastSieve      0.12     decent odd-number sieve
      11.7   Math::Prime::XS             0.27     0.27 includes a count
      15.0   Bit::Vector                 7.2
      48.9   Math::Prime::Util::PP       0.14     Perl (fastest I know of)
      49.00  Math::Big                   1.16     Uses efficient Perl
     170.0   Faster Perl sieve (net)     2012-01  array of odds
     548.1   RosettaCode sieve (net)     2012-06  simplistic Perl
    3048.1   Math::Primality             0.08     Perl + Math::GMPz
</pre>
<p>Python's SymPy 1.1 (2017) up to current 1.14.0 (2025) uses Legendre's method. This is vastly preferable to sieving used by earlier versions of SymPy and by MPMATH (as of v1.4.0). It is a little slower than our Lehmer and quite a bit slower than LMO, but is much simpler.</p> <h3>PRIMALITY TESTING</h3>
<dl> 
<dt>Small inputs: is_prime from 1 to 20M</dt> 
<dd> <pre>    2.0s  Math::Prime::Util      (sieve lookup if prime_precalc used)
    2.5s  Math::Prime::FastSieve (sieve lookup)
    3.3s  Math::Prime::Util      (trial + deterministic M-R)
   10.4s  Math::Prime::XS        (trial)
   19.1s  Math::Pari w/2.3.5     (BPSW)
   52.4s  Math::Pari             (10 random M-R)
  480s    Math::Primality        (deterministic M-R)
    </pre> </dd> 
<dt>Large native inputs: is_prime from 10^16 to 10^16 + 20M</dt> 
<dd> <pre>    4.5s  Math::Prime::Util      (BPSW)
   24.9s  Math::Pari w/2.3.5     (BPSW)
  117.0s  Math::Pari             (10 random M-R)
  682s    Math::Primality        (BPSW)
  30 HRS  Math::Prime::XS        (trial)
  These inputs are too large for Math::Prime::FastSieve.
    </pre> </dd> 
<dt>bigints: is_prime from 10^100 to 10^100 + 0.2M</dt> 
<dd> <pre>    2.2s  Math::Prime::Util          (BPSW + 1 random M-R)
    2.7s  Math::Pari w/2.3.5         (BPSW)
   13.0s  Math::Primality            (BPSW)
   35.2s  Math::Pari                 (10 random M-R)
   38.6s  Math::Prime::Util w/o GMP  (BPSW)
   70.7s  Math::Prime::Util          (n-1 or ECPP proof)
  102.9s  Math::Pari w/2.3.5         (APR-CL proof)
    </pre> </dd>
</dl>
<ul> <li>MPU is consistently the fastest solution, and performs the most stringent probable prime tests on bigints.</li> <li>Math::Primality has a lot of overhead that makes it quite slow for native size integers. With bigints we finally see it work well.</li> <li>Math::Pari built with 2.3.5 not only has a better primality test versus the default 2.1.7, but runs faster. It still has quite a bit of overhead with native size integers. Pari/GP 2.5.0 takes 11.3s, 16.9s, and 2.9s respectively for the tests above. MPU is still faster, but clearly the time for native integers is dominated by the calling overhead.</li>
</ul> <h3>FACTORING</h3>
<p>Factoring performance depends on the input, and the algorithm choices used are still being tuned. Math::Factor::XS is very fast when given input with only small factors, but it slows down rapidly as the smallest factor increases in size. For numbers larger than 32 bits, Math::Prime::Util can be 100x or more faster (a number with only very small factors will be nearly identical, while a semiprime may be 3000x faster). Math::Pari is much slower with native sized inputs, probably due to calling overhead. For bigints, the Math::Prime::Util::GMP module is needed or performance will be far worse than Math::Pari. With the GMP module, performance is pretty similar from 20 through 70 digits, with the caveat that the current MPU factoring uses more memory for 60+ digit numbers.</p>
<p>This slide presentation &lt;http://math.boisestate.edu/~liljanab/BOISECRYPTFall09/Jacobsen.pdf&gt; has a lot of data on 64-bit and GMP factoring performance I collected in 2009. Assuming you do not know anything about the inputs, trial division and optimized Fermat or Lehman work very well for small numbers (&lt;= 10 digits), while native SQUFOF is typically the method of choice for 11-18 digits (I've seen claims that a lightweight QS can be faster for 15+ digits). Some form of Quadratic Sieve is usually used for inputs in the 19-100 digit range, and beyond that is the General Number Field Sieve. For serious factoring, I recommend looking at yafu &lt;http://sourceforge.net/projects/yafu/&gt;, msieve &lt;http://sourceforge.net/projects/msieve/&gt;, gmp-ecm &lt;http://ecm.gforge.inria.fr/&gt;, GGNFS &lt;http://sourceforge.net/projects/ggnfs/&gt;, and Pari &lt;http://pari.math.u-bordeaux.fr/&gt;. The latest yafu should cover most uses, with GGNFS likely only providing a benefit for numbers large enough to warrant distributed processing.</p> <h3>PRIMALITY PROVING</h3>
<p>The &quot;n-1&quot; proving algorithm in Math::Prime::Util::GMP compares well to the version included in Pari. Both are pretty fast to about 60 digits, and work reasonably well to 80 or so before starting to take many minutes per number on a fast computer. Version 0.09 and newer of MPU::GMP contain an ECPP implementation that, while not state of the art compared to closed source solutions, works quite well. It averages less than a second for proving 200-digit primes including creating a certificate. Times below 200 digits are faster than Pari 2.3.5's APR-CL proof. For larger inputs the bottleneck is a limited set of discriminants, and time becomes more variable. There is a larger set of discriminants on github that help, with 300-digit primes taking ~5 seconds on average and typically under a minute for 500-digits. For primality proving with very large numbers, I recommend Primo &lt;http://www.ellipsa.eu/&gt;.</p> <h3>RANDOM PRIME GENERATION</h3>
<p>Seconds per prime for random prime generation on an early 2015 Macbook Pro (2.7 GHz i5) with Math::BigInt::GMP and Math::Prime::Util::GMP installed.</p>

<pre>  bits    random   +testing   Maurer   Shw-Tylr  CPMaurer
  -----  --------  --------  --------  --------  --------
     64    0.00002 +0.000009   0.00004   0.00004    0.019
    128    0.00008 +0.00014    0.00018   0.00012    0.051
    256    0.0004  +0.0003     0.00085   0.00058    0.13
    512    0.0023  +0.0007     0.0048    0.0030     0.40
   1024    0.019   +0.0033     0.034     0.025      1.78
   2048    0.26    +0.014      0.41      0.25       8.02
   4096    2.82    +0.11       4.4       3.0      66.7
   8192   23.7     +0.65      50.8      38.7     929.4
  random    = random_nbit_prime  (results pass BPSW)
  random+   = additional time for 3 M-R and a Frobenius test
  maurer    = random_maurer_prime
  Shw-Tylr  = random_shawe_taylor_prime
  CPMaurer  = Crypt::Primes::maurer
</pre>
<p>&quot;random_nbit_prime&quot; is reasonably fast, and for most purposes should suffice. For cryptographic purposes, one may want additional tests or a proven prime. Additional tests are quite cheap, as shown by the time for three extra M-R and a Frobenius test. At these bit sizes, the chances a composite number passes BPSW, three more M-R tests, and a Frobenius test is <i>extraordinarily</i> small.</p>
<p>&quot;random_proven_prime&quot; provides a randomly selected prime with an optional certificate, without specifying the particular method. With GMP installed this always uses Maurer's algorithm as it is the best compromise between speed and diversity.</p>
<p>&quot;random_maurer_prime&quot; constructs a provable prime. A primality test is run on each intermediate, and it also constructs a complete primality certificate which is verified at the end (and can be returned). While the result is uniformly distributed, only about 10% of the primes in the range are selected for output. This is a result of the FastPrime algorithm and is usually unimportant.</p>
<p>&quot;random_shawe_taylor_prime&quot; similarly constructs a provable prime. It uses a simpler construction method. It is slightly faster than Maurer's algorithm but provides less diversity (even fewer primes in the range are selected, though for typical cryptographic sizes this is not important). The Perl implementation uses a single large random seed followed by SHA-256 as specified by FIPS 186-4. The GMP implementation uses the same FIPS 186-4 algorithm but uses its own CSPRNG which may not be SHA-256.</p>
<p>&quot;maurer&quot; in Crypt::Primes times are included for comparison. It is reasonably fast for small sizes but gets slow as the size increases. It is 10 to 500 times slower than this module's GMP methods. It does not perform any primality checks on the intermediate results or the final result (I highly recommended running a primality test on the output). Additionally important for servers, &quot;maurer&quot; in Crypt::Primes uses excessive system entropy and can grind to a halt if &quot;/dev/random&quot; is exhausted (it can take <b>days</b> to return).</p> <h3>CONGRUENT NUMBERS</h3>
<p>The &quot;is_congruent_number&quot; function, combined with our &quot;forsquarefreeint&quot; operator to loop over square free integers in a range, is quite fast compared to most public implementations. For computing many values, it is expected that fast theta series computations, such as demonstrated in Hart et al. (2009) (&lt;https://wrap.warwick.ac.uk/id/eprint/41654/&gt;), are significantly faster, albeit requiring more memory and disk space.</p>
<p>All congruent numbers less than 300,000 can be identified in under 2 seconds.</p>
<p>Giovanni Resta's list of 213318 square-free and &quot;mod 8 &lt;= 4&quot; congruent numbers less than &quot;10^7&quot; can be generated in 19 minutes on a single core of an M1 laptop.</p> <h3>SETS</h3>
<p>Measuring the performance of various modules for set operations doesn't give a strict order. Many modules are fast at some operations and slow at others. Some have particular inputs they are very fast or very slow with. Each module has different functionality.</p>
<p>We chose, following Pari and Mathematica, to represent sets as native Perl lists of sorted de-duplicated integers, rather than a dedicated object. This allows flexibility and use for other purposes, but it isn't ideal for general performance, especially with very large sets (100k+ elements) where we spend a large amount of time parsing and manipulating the Perl input array. While an opaque data structure would use 8 or fewer bytes per element, Perl arrays use approximately 32 bytes per integer. Still, this is quite favorable compared to Perl hashes at 120 to 220 (e.g. Set::Light, Set::Tiny, Set::Scalar, Set::Functional).</p>
<p>For generic set use, I recommend Set::Tiny. The module source is <b>very</b> tiny, unlike this module. It offers an easy API for basic set functions and is fast. It is not limited to integers. On the other hand, with integers our module is typically faster (2-10x) and uses less memory, even with our choice of native Perl sorted arrays.</p>
<p>Finding the sumset size of the first 10,000 primes.</p>

<pre>  my %r;  my $p = primes(nth_prime(10000));
  12.6s   15MB  forsetproduct {$r{vecsum(@_)}=undef;} $p,$p;
                say scalar(keys %r);
   9.4s 3900MB  Pari/GP X=primes(10000); #setbinop((a,b)-&gt;a+b,X,X)
   2.4s    3MB  $s=setbinop { $a+$b } $p;  say scalar @$s;
   0.4s    3MB  $s=sumset $p;  say scalar @$s;
</pre>
<p>Set intersection of &quot;[-1000..100]&quot; and &quot;[-100..1000]&quot;, with Perl 5.43.7.</p>

<pre>     4 uS  Set::IntSpan::Fast::XS
     5 uS  setintersect                       &lt;===========  this module
     7 uS  Pari/GP 2.17.0
    14 uS  Set::IntSpan::Fast
    61 uS  native Perl hash intersection          /\ /\ /\  Faster
    62 uS  Set::Tiny
    66 uS  Set::Functional
   105 uS  PP::setintersect                       \/ \/ \/  Slower
   200 uS  Array::Set
   310 uS  Set::Object
   332 uS  Set::SortedArray
  1508 uS  Set::Scalar
</pre>
<p>Set intersection of integers under 1000 divisible by 2 and 3 respectively. Sets are &quot;[grep{0==$_%2}0..999]&quot; and &quot;[grep{0==$_%3}0..999]&quot;:</p>

<pre>     3 uS  setintersect                       &lt;===========  this module
     6 uS  Pari/GP 2.17.0
    31 uS  Set::Tiny
    32 uS  native Perl hash intersection          /\ /\ /\  Faster
    34 uS  Set::Functional
    37 uS  PP::setintersect                       \/ \/ \/  Slower
    64 uS  Set::IntSpan::Fast::XS
    86 uS  Array::Set
   122 uS  Set::SortedArray
   138 uS  Set::Object
   615 uS  Set::Scalar
  3090 uS  Set::IntSpan::Fast
</pre>
<p>Set::IntSpan::Fast is very fast with the first example using single span sets, but gets quite slow with more spans as seen in the second example. The other modules are mostly unaffected by data patterns.</p>
<p>Using our own set objects wrapping a C structure of some sort would be faster and lower memory. In particular, we often spend more time just reading the set values than we do performing the set operation.</p> <h3>SORTING</h3>
<p>Perl's built-in sort is a cache-friendly stable merge sort. This is reasonably appropriate for the wide variety of uses expected. When sorting lists of integers, it could be improved. Perl 5.8 brought an in-place optimization, so &quot;@a=sort{$a&lt;=&quot;$b}@a&gt; is done without copying. The numerical sort is recognized and short-cut so doesn't actually call the well-known comparison function. However, Perl's old 32-bit legacy lived on until 5.26 as the inputs were turned into doubles, which can lead to subtle bugs with large integers. Inputs that started as strings (e.g. input read from a file) will still get turned into doubles.</p>
<p>Our vecsort tries to avoid these issues, making sure inputs are processed as only IV, UV, and/or bigints. Integer strings are converted to one of those. All inputs are validated to be integers. There is no need for separate interfaces for signed and unsigned numbers as Perl's representation stores this information explicitly and per-variable rather than per-array.</p>
<p>Input lists that contain bigints, or both negative numbers and positive numbers larger than the maximum IV (&quot;2^63-1&quot; for 64-bit), cannot be stored in a native array of a single type, therefore will be sorted using Perl's sort rather than our C code. This is <b>substantially</b> slower, but produces the correct results.</p>
<p>Our sorting for native signed and unsigned integers is a combination of radix sort and quicksort (the latter using median of 9 partitioning, insertion sort for small partitions, and heapsort fallback if we detect repeated poor partitioning). It is quite fast and low overhead.</p>
<p>Sort::XS has a variety of algorithms. However there is no option for unsigned (UV), only signed integers (IV). Sort::Key offers a variety of interfaces including unsigned and signed integers, as well as in-place versions. The following table compares sorting random 64-bit unsigned integers and is shown as speedup relative to Perl's sort (higher is faster, v5.43.7).</p>

<pre>                              10    100   1000  10000 100000     1M
  vecsort                   2.0x   2.3x   4.7x   6.2x   6.9x   9.7x
  Sort::Key::Radix usort    1.4x   2.3x   3.4x   3.4x   4.7x   2.7x
  Sort::XS::quick_sort      1.2x   1.5x   1.8x   1.9x   2.0x   2.7x
  Sort::Key usort           1.2x   1.3x   1.3x   1.3x   1.3x   1.3x
  sort                      1.0x   1.0x   1.0x   1.0x   1.0x   1.0x
  List::MoreUtils::qsort    0.6x   0.5x   0.4x   0.4x   0.4x   0.3x
</pre>
<p>The implementation does not currently try to exploit patterns. Regarding the above timing, when given sorted or reverse sorted data, Perl's sort is much faster versus the random values used above, though still not faster than &quot;vecsort&quot; and Sort::Key::Radix::usort (both of which use a radix sort).</p>
<p>List::MoreUtils::qsort has very different goals in mind than standard sorting of integer lists, as mentioned in their documentation. In contrast, this is exactly (and only) what vecsort does, so it should not be a surprise that our function looks good on this benchmark. Different use cases would show things differently.</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Eratosthenes of Cyrene provided the elegant and simple algorithm for finding primes.</p>
<p>Terje Mathisen, A.R. Quesada, B. Van Pelt, and Kim Walisch all had useful ideas I used in my wheel sieve.</p>
<p>The SQUFOF implementation being used is a slight modification to the public domain racing version written by Ben Buhrow. Enhancements with ideas from Ben's later code as well as Jason Papadopoulos's public domain implementations are planned for a later version.</p>
<p>The LMO implementation is based on the 2003 preprint from Christian Bau, as well as the 2006 paper from Tomás Oliveira e Silva. I also want to thank Kim Walisch for the many discussions about prime counting.</p> <h2>REFERENCES</h2>
<ul> <li>Christian Axler, &quot;New bounds for the prime counting function π(x)&quot;, September 2014. For large values, improved limits versus Dusart 2010. &lt;http://arxiv.org/abs/1409.1780&gt;</li> <li>Christian Axler, &quot;Über die Primzahl-Zählfunktion, die n-te Primzahl und verallgemeinerte Ramanujan-Primzahlen&quot;, January 2013. Prime count and nth-prime bounds in more detail. Thesis in German, but first part is easily read. &lt;http://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-28284/pdfa-1b.pdf&gt;</li> <li>Christian Bau, &quot;The Extended Meissel-Lehmer Algorithm&quot;, 2003, preprint with example C++ implementation. Very detailed implementation-specific paper which was used for the implementation here. Highly recommended for implementing a sieve-based LMO. &lt;http://cs.swan.ac.uk/~csoliver/ok-sat-library/OKplatform/ExternalSources/sources/NumberTheory/ChristianBau/&gt;</li> <li>Manuel Benito and Juan L. Varona, &quot;Recursive formulas related to the summation of the Möbius function&quot;, <i>The Open Mathematics Journal</i>, v1, pp 25-34, 2007. Among many other things, shows a simple formula for computing the Mertens functions with only n/3 Möbius values (not as fast as Deléglise and Rivat, but really simple). &lt;http://www.unirioja.es/cu/jvarona/downloads/Benito-Varona-TOMATJ-Mertens.pdf&gt;</li> <li>John Brillhart, D. H. Lehmer, and J. L. Selfridge, &quot;New Primality Criteria and Factorizations of 2^m +/- 1&quot;, Mathematics of Computation, v29, n130, Apr 1975, pp 620-647. &lt;http://www.ams.org/journals/mcom/1975-29-130/S0025-5718-1975-0384673-1/S0025-5718-1975-0384673-1.pdf&gt;</li> <li>W. J. Cody and Henry C. Thacher, Jr., &quot;Rational Chebyshev Approximations for the Exponential Integral E_1(x)&quot;, <i>Mathematics of Computation</i>, v22, pp 641-649, 1968.</li> <li>W. J. Cody and Henry C. Thacher, Jr., &quot;Chebyshev approximations for the exponential integral Ei(x)&quot;, <i>Mathematics of Computation</i>, v23, pp 289-303, 1969. &lt;http://www.ams.org/journals/mcom/1969-23-106/S0025-5718-1969-0242349-2/&gt;</li> <li>W. J. Cody, K. E. Hillstrom, and Henry C. Thacher Jr., &quot;Chebyshev Approximations for the Riemann Zeta Function&quot;, <i>Mathematics of Computation</i>, v25, n115, pp 537-547, July 1971.</li> <li>Henri Cohen, &quot;A Course in Computational Algebraic Number Theory&quot;, Springer, 1996. Practical computational number theory from the team lead of Pari &lt;http://pari.math.u-bordeaux.fr/&gt;. Lots of explicit algorithms.</li> <li>Marc Deléglise and Joöl Rivat, &quot;Computing the summation of the Möbius function&quot;, <i>Experimental Mathematics</i>, v5, n4, pp 291-295, 1996. Enhances the Möbius computation in Lioen/van de Lune, and gives a very efficient way to compute the Mertens function. &lt;http://projecteuclid.org/euclid.em/1047565447&gt;</li> <li>Pierre Dusart, &quot;Autour de la fonction qui compte le nombre de nombres premiers&quot;, PhD thesis, 1998. In French. The mathematics is readable and highly recommended reading if you're interested in prime number bounds. &lt;http://www.unilim.fr/laco/theses/1998/T1998_01.html&gt;</li> <li>Pierre Dusart, &quot;Estimates of Some Functions Over Primes without R.H.&quot;, preprint, 2010. Updates to the best non-RH bounds for prime count and nth prime. &lt;http://arxiv.org/abs/1002.0442/&gt;</li> <li>Pierre-Alain Fouque and Mehdi Tibouchi, &quot;Close to Uniform Prime Number Generation With Fewer Random Bits&quot;, pre-print, 2011. Describes random prime distributions, their algorithm for creating random primes using few random bits, and comparisons to other methods. Definitely worth reading for the discussions of uniformity. &lt;http://eprint.iacr.org/2011/481&gt;</li> <li>Daan Leijen, &quot;Division and Modulus for Computer Scientists&quot;, 2001. Paper discussing different div/mod methods. &lt;https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/divmodnote-letter.pdf&gt;</li> <li>Walter M. Lioen and Jan van de Lune, &quot;Systematic Computations on Mertens' Conjecture and Dirichlet's Divisor Problem by Vectorized Sieving&quot;, in <i>From Universal Morphisms to Megabytes</i>, Centrum voor Wiskunde en Informatica, pp. 421-432, 1994. Describes a nice way to compute a range of Möbius values. &lt;http://walter.lioen.com/papers/LL94.pdf&gt;</li> <li>Ueli M. Maurer, &quot;Fast Generation of Prime Numbers and Secure Public-Key Cryptographic Parameters&quot;, 1995. Generating random provable primes by building up the prime. &lt;http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.26.2151&gt;</li> <li>Gabriel Mincu, &quot;An Asymptotic Expansion&quot;, <i>Journal of Inequalities in Pure and Applied Mathematics</i>, v4, n2, 2003. A very readable account of Cipolla's 1902 nth prime approximation. &lt;http://www.emis.de/journals/JIPAM/images/153_02_JIPAM/153_02.pdf&gt;</li> <li>OEIS: Primorial &lt;http://oeis.org/wiki/Primorial&gt;</li> <li>Vincent Pegoraro and Philipp Slusallek, &quot;On the Evaluation of the Complex-Valued Exponential Integral&quot;, <i>Journal of Graphics, GPU, and Game Tools</i>, v15, n3, pp 183-198, 2011. &lt;http://www.cs.utah.edu/~vpegorar/research/2011_JGT/paper.pdf&gt;</li> <li>William H. Press et al., &quot;Numerical Recipes&quot;, 3rd edition.</li> <li>Hans Riesel, &quot;Prime Numbers and Computer Methods for Factorization&quot;, Birkh?user, 2nd edition, 1994. Lots of information, some code, easy to follow.</li> <li>David M. Smith, &quot;Multiple-Precision Exponential Integral and Related Functions&quot;, <i>ACM Transactions on Mathematical Software</i>, v37, n4, 2011. &lt;http://myweb.lmu.edu/dmsmith/toms2011.pdf&gt;</li> <li>Douglas A. Stoll and Patrick Demichel , &quot;The impact of ζ(s) complex zeros on π(x) for x &lt; 10^{10^{13}}&quot;, <i>Mathematics of Computation</i>, v80, n276, pp 2381-2394, October 2011. &lt;http://www.ams.org/journals/mcom/2011-80-276/S0025-5718-2011-02477-4/home.html&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2026 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
