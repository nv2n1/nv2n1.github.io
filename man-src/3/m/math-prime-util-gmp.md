---
title: "Math::Prime::Util::GMP(3)"
name: "math-prime-util-gmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-gmp/"
description: "Math::Prime::Util::GMP – Utilities related to prime numbers and factoring, using GMP"
---

<p>Math::Prime::Util::GMP – Utilities related to prime numbers and factoring, using GMP</p> <h2>VERSION</h2>
<p>Version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Prime::Util::GMP ':all';
  my $n = "115792089237316195423570985008687907853269984665640564039457584007913129639937";
  # This doesn't impact the operation of the module at all, but does let you
  # enter big number arguments directly as well as enter (e.g.): 2**2048 + 1.
  use bigint;
  # These return 0 for composite, 2 for prime, and 1 for probably prime
  # Numbers under 2^64 will return 0 or 2.
  # is_prob_prime does a BPSW primality test for numbers &gt; 2^64
  # is_prime adds some MR tests and a quick test to try to prove the result
  # is_provable_prime will spend a lot of effort on proving primality
  say "$n is probably prime"    if is_prob_prime($n);
  say "$n is ", qw(composite prob_prime def_prime)[is_prime($n)];
  say "$n is definitely prime"  if is_provable_prime($n) == 2;
  # Miller-Rabin and strong Lucas-Selfridge pseudoprime tests
  say "$n is a prime or spsp-2/7/61" if is_strong_pseudoprime($n, 2, 7, 61);
  say "$n is a prime or slpsp"       if is_strong_lucas_pseudoprime($n);
  say "$n is a prime or eslpsp"      if is_extra_strong_lucas_pseudoprime($n);
  # Return array reference to primes in a range.
  my $aref = primes( 10 ** 200, 10 ** 200 + 10000 );
  $next = next_prime($n);    # next prime &gt; n
  $prev = prev_prime($n);    # previous prime &lt; n
  # Primorials and lcm
  say "23# is ", primorial(23);
  say "The product of the first 47 primes is ", pn_primorial(47);
  say "lcm(1..1000) is ", consecutive_integer_lcm(1000);
  # Find prime factors of big numbers
  @factors = factor(5465610891074107968111136514192945634873647594456118359804135903459867604844945580205745718497);
  # Finer control over factoring.
  # These stop after finding one factor or exceeding their limit.
  #                               # optional arguments o1, o2, ...
  @factors = trial_factor($n);    # test up to o1
  @factors = prho_factor($n);     # no more than o1 rounds
  @factors = pbrent_factor($n);   # no more than o1 rounds
  @factors = holf_factor($n);     # no more than o1 rounds
  @factors = squfof_factor($n);   # no more than o1 rounds
  @factors = pminus1_factor($n);  # o1 = smoothness limit, o2 = stage 2 limit
  @factors = ecm_factor($n);      # o1 = B1, o2 = # of curves
  @factors = qs_factor($n);       # (no arguments)</code></pre><h2>DESCRIPTION</h2>
<p>A module for number theory in Perl using GMP. This includes primality tests, getting primes in a range, factoring, and more.</p>
<p>While it certainly can be used directly, the main purpose of this module is for Math::Prime::Util. That module will automatically load this one if it is installed, greatly speeding up many of its operations on big numbers.</p>
<p>Inputs and outputs for big numbers are via strings, so you do not need to use a bigint package in your program. However if you do use bigints, inputs will be converted internally so there is no need to convert before a call. Output results are returned as either Perl scalars (for native-size) or strings (for bigints). Math::Prime::Util tries to reconvert all strings back into the callers bigint type if possible, which makes it more convenient for calculations.</p>
<p>The various &quot;is_*_pseudoprime&quot; tests are more appropriately called &quot;is_*_probable_prime&quot; or &quot;is_*_prp&quot;. They return 1 if the input is a probable prime based on their test. The naming convention is historical and follows Pari, Math::Primality, and some other math packages. The modern definition of pseudoprime is a <i>composite</i> that passes the test, rather than any number.</p> <h2>FUNCTIONS</h2> <h3>is_prob_prime</h3>
<pre>  my $prob_prime = is_prob_prime($n);
  # Returns 0 (composite), 2 (prime), or 1 (probably prime)
</pre>
<p>Takes a positive number as input and returns back either 0 (composite), 2 (definitely prime), or 1 (probably prime).</p>
<p>For inputs below &quot;2^64&quot; the test is deterministic, so the possible return values are 0 (composite) or 2 (definitely prime).</p>
<p>For inputs above &quot;2^64&quot;, a probabilistic test is performed. Only 0 (composite) and 1 (probably prime) are returned. The current implementation uses the Baillie-PSW (BPSW) test. There is a possibility that composites may be returned marked prime, but since the test was published in 1980, not a single BPSW pseudoprime has been found, so it is extremely likely to be prime. While we believe (Pomerance 1984) that an infinite number of counterexamples exist, there is a weak conjecture (Martin) that none exist under 10000 digits.</p>
<p>In more detail, we are using the extra-strong Lucas test (Grantham 2000) using the Baillie parameter selection method (see OEIS A217719). Previous versions of this module used the strong Lucas test with Selfridge parameters, but the extra-strong version produces fewer pseudoprimes while running 1.2 - 1.5x faster. It is slightly stronger than the test used in Pari &lt;http://pari.math.u-bordeaux.fr/faq.html#primetest&gt;.</p> <h3>is_prime</h3>
<pre>  say &quot;$n is prime!&quot; if is_prime($n);
</pre>
<p>Takes a positive number as input and returns back either 0 (composite), 2 (definitely prime), or 1 (probably prime). Composites will act exactly like &quot;is_prob_prime&quot;, as will numbers less than &quot;2^64&quot;. For numbers larger than &quot;2^64&quot;, some additional tests are performed on probable primes to see if they can be proven by another means.</p>
<p>This call walks the line between the performance of &quot;is_prob_prime&quot; and the certainty of &quot;is_provable_prime&quot;. Those calls may be more appropriate in some cases. What this function does is give most of the performance of the former, while adding more certainty. For finer tuning of this tradeoff, you may instead use &quot;is_prob_prime&quot; followed by additional probable prime tests such as &quot;miller_rabin_random&quot; and/or &quot;is_frobenius_underwood_pseudoprime&quot;.</p>
<p>As with &quot;is_prob_prime&quot;, a BPSW test is first performed. This is deterministic for all 64-bit numbers. Next, if the number is a Proth or LLR form, then a proof is constructed. If the result is still &quot;probably prime&quot; and the input is smaller than the Sorenson/Webster (2015) deterministic Miller-Rabin limit (approximately 82 bits) then the 11 or 12 Miller-Rabin tests are performed and the result is confirmed. For larger inputs that are still &quot;probably prime&quot; but under 200 bits, a quick BLS75 &quot;n-1&quot; primality proof is attempted. This is tuned to give up if the result cannot be quickly determined, and results in success rates of ~80% at 80 bits, ~30% at 128 bits, and ~13% at 160 bits. Lastly, for results still &quot;probably prime&quot;, an additional random-base Miller-Rabin test is performed.</p>
<p>The result is that many numbers will return 2 (definitely prime), and the numbers that return 1 (probably prime) have gone through more tests than &quot;is_prob_prime&quot; while not taking too long.</p>
<p>For cryptographic key generation, you may want even more testing for probable primes (NIST recommends a few more additional M-R tests than we perform). The function &quot;miller_rabin_random&quot; is made for this. Alternately, a different test such as &quot;is_frobenius_underwood_pseudoprime&quot; can be used. Even better, use &quot;is_provable_prime&quot; which should be reasonably fast for sizes under 2048 bits. Typically for key generation one wants random primes, and there are many functions for that.</p> <h3>is_provable_prime</h3>
<pre>  say &quot;$n is definitely prime!&quot; if is_provable_prime($n) == 2;
</pre>
<p>Takes a positive number as input and returns back either 0 (composite), 2 (definitely prime), or 1 (probably prime). A great deal of effort is taken to return either 0 or 2 for all numbers.</p>
<p>The current method first uses BPSW to find composites and provide a deterministic answer for tiny numbers (under &quot;2^64&quot;). If no certificate is required, LLR and Proth tests can be run, and small numbers (under approximately &quot;2^82&quot;) can be satisfied with a deterministic Miller-Rabin test. If the result is still not determined, a quick BLS75 &quot;n-1&quot; test is attempted, followed by ECPP.</p>
<p>The time required for primes of different input sizes on a circa-2009 workstation averages about &quot;3ms&quot; for 30-digits, &quot;5ms&quot; for 40-digit, &quot;20ms&quot; for 60-digit, &quot;50ms&quot; for 80-digit, &quot;100ms&quot; for 100-digit, &quot;2s&quot; for 200-digit, and 400-digit inputs about a minute. Expect a lot of time variation for larger inputs. You can see progress indication if verbose is turned on (some at level 1, and a lot at level 2).</p>
<p>A certificate can be obtained along with the result using the &quot;is_provable_prime_with_cert&quot; method. There is no appreciable extra performance cost for returning a certificate.</p> <h3>is_provable_prime_with_cert</h3>
<p>Takes a positive number as input and returns back an array with two elements. The result will be one of:</p>

<pre>  (0, '')      The input is composite.
  (1, '')      The input is probably prime but we could not prove it.
               This is a failure in our ability to factor some necessary
               element in a reasonable time, not a significant proof
               failure (in other words, it remains a probable prime).
  (2, '...')   The input is prime, and the certificate contains all the
               information necessary to verify this.
</pre>
<p>The certificate is a text representation containing all the necessary information to verify the primality of the input in a reasonable time. The result can be used with &quot;verify_prime&quot; in Math::Prime::Util for verification. Proof types used include:</p>

<pre>  ECPP
  BLS3
  BLS15
  BLS5
  Small
</pre> <h3>is_pseudoprime</h3>
<p>Takes an integer &quot;n&quot; and zero or more positive bases as input. Returns 1 if the input is a probable prime to each base, 0 if not. This is the simple Fermat primality test, checking that &quot;b^(n-1) = 1 mod n&quot;.</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>Removing primes, given base 2 this produces the sequence OEIS A001567 &lt;http://oeis.org/A001567&gt;.</p>
<p>&quot;n=2&quot; is always returned as a pseudoprime. No other restrictions are used, so for instance, 4 is a Fermat pseudoprime base 5.</p> <h3>is_euler_pseudoprime</h3>
<p>Takes an integer &quot;n&quot; and zero or more non-zero positive bases as input. Returns 1 if the input is an Euler probable prime to each base, 0 if not. This is the Euler test, sometimes called the Euler-Jacobi test, checking that &quot;kronecker(b,n) = b^((n-1)/2) mod n&quot;</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>Removing primes, given base 2 this produces the sequence OEIS A047713 &lt;http://oeis.org/A047713&gt;.</p>
<p>&quot;n=2&quot; is always returned as an Euler-Jacobi pseudoprime. All other even &quot;n&quot; return 0. All bases not coprime to &quot;n&quot; will return 0.</p> <h3>is_strong_pseudoprime</h3>
<pre>  my $maybe_prime = is_strong_pseudoprime($n);
  my $probably_prime = is_strong_pseudoprime($n, 2, 3, 5, 7, 11, 13, 17);
</pre>
<p>Takes an integer &quot;n&quot; and zero or more non-zero positive bases as input. Returns 1 if the input is a strong probable prime to each base, 0 if not. This is often called the Miller-Rabin test.</p>
<p>If no bases are given, base 2 is used. All bases must be 2 or greater.</p>
<p>If 0 is returned, then the number really is a composite. If 1 is returned, then it is either a prime or a strong pseudoprime to all the given bases. Given enough distinct bases, the chances become very strong that the number is actually prime.</p>
<p>Both the input number and the bases may be big integers.</p>
<p>This is usually used in combination with other tests to make either stronger tests (e.g. the strong BPSW test) or deterministic results for numbers less than some verified limit (e.g. Jaeschke showed in 1993 that no more than three selected bases are required to give correct primality test results for any 32-bit number). Given the small chances of passing multiple bases, there are some math packages that just use multiple MR tests for primality testing, though in the early 1990s almost all serious software switched to the BPSW test.</p>
<p>&quot;n=2&quot; is always returned as strong pseudoprime. All other even &quot;n&quot; return 0 (most sources define this test for odd &quot;n&quot;). Returning 0 for all even composite &quot;n&quot; makes the function match most other implementations including Math::Primality's &quot;is_strong_pseudoprime&quot; function.</p>
<p>If base modulo n &lt;= 1 or base modulo n = n-1, then the result will be 1. The test is not well defined if &quot;base = 0 mod n&quot; (e.g. Crandall and Pomerance page 135), so we define it to return 1, which allows bases to be larger than n if desired while still returning meaningful results for all n. For example,</p>

<pre>  is_strong_pseudoprime(367, 1101)
</pre>
<p>would return 0 if this change was not made. This is important for using deterministic base sets with large bases. Note that this only matters if the base used is greater than or equal to &quot;n&quot;. A 0 result will not be returned for a prime &quot;n&quot;, regardless of the base.</p> <h3>miller_rabin_random</h3>
<pre>  my $maybe_prime = miller_rabin_random($n, 10); # 10 random bases
</pre>
<p>Takes an integer &quot;n&quot; as input and a positive number &quot;k&quot; indicating the number of bases to use. Performs &quot;k&quot; Miller-Rabin tests using uniform random bases between 2 and &quot;n-2&quot;. This is the correct way to perform &quot;k&quot; Miller-Rabin tests, rather than the common but broken method of using the first &quot;k&quot; primes.</p>
<p>An optional third argument may be given, which is a seed to use. The seed should be a number either in decimal, binary with a leading &quot;0b&quot;, hex with a leading &quot;0x&quot;, or octal with a leading 0. It will be converted to a GMP integer, so may be large. Typically this is not necessary, but cryptographic applications may prefer the ability to use this, and it allows repeatable test results.</p>
<p>There is no check for duplicate bases. Input sizes below 65 bits make little sense for this function since is_prob_prime is deterministic at that size. For numbers of 65+ bits, the chance of duplicate bases is quite small. The exponentiation approximation for the birthday problem gives a probability of less than 2e-16 for 100 random bases to have a duplicate with a 65-bit input, and less than 2e-35 with a 128-bit input.</p> <h3>is_lucas_pseudoprime</h3> <h3>is_strong_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if the input is a standard or strong Lucas probable prime. The Selfridge method of choosing D, P, and Q are used (some sources call this a Lucas-Selfridge test). This is one half of the BPSW primality test (the Miller-Rabin strong probable prime test with base 2 being the other half). The canonical BPSW test (page 1401 of Baillie and Wagstaff (1980)) uses the strong Lucas test with Selfridge parameters, but in practice a variety of Lucas tests with different parameters are used by tests calling themselves BPSW.</p>
<p>The standard Lucas test implemented here corresponds to the Lucas test described in FIPS 186-4 section C.3.3, though uses a slightly more efficient calculation. Since the standard Lucas-Selfridge test is a subset of the strong Lucas-Selfridge test, I recommend using the strong test rather than the standard test for cryptographic purposes. It is often slightly faster, has over 4x fewer pseudoprimes, and is the method recommended by Baillie and Wagstaff in their 1980 paper.</p> <h3>is_extra_strong_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if the input is an extra-strong Lucas probable prime. This is defined in Grantham (2000), and is a slightly more stringent test than the strong Lucas test, though because different parameters are used the pseudoprimes are not a subset. As expected by the extra conditions, the number of pseudoprimes is less than 2/3 that of the strong Lucas-Selfridge test. Runtime performance is 1.2 to 1.5x faster than the strong Lucas test.</p>
<p>The parameters are selected using the Baillie-OEIS method:</p>

<pre>  P = 3;
  Q = 1;
  while ( jacobi( P*P-4, n ) != -1 )
    P += 1;
</pre> <h3>is_almost_extra_strong_lucas_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if the input is an &quot;almost&quot; extra-strong Lucas probable prime. This is the classic extra-strong Lucas test but without calculating the U sequence. This makes it very fast, although as the input increases in size the time converges to the conventional extra-strong implementation: at 30 digits this routine is about 15% faster, at 300 digits it is only 2% faster.</p>
<p>With the current implementations, there is little reason to prefer this unless trying to reproduce specific results. The extra-strong implementation has been optimized to use similar features, removing most of the performance advantage.</p>
<p>An optional second argument (must be between 1 and 256) indicates the increment amount for P parameter selection. The default value of one yields the method described in &quot;is_extra_strong_lucas_pseudoprime&quot;. A value of 2 yields the method used in Pari &lt;http://pari.math.u-bordeaux.fr/faq.html#primetest&gt;.</p>
<p>Because the &quot;U = 0&quot; condition is ignored, this produces about 5% more pseudoprimes than the extra-strong Lucas test. However this is still only 66% of the number produced by the strong Lucas-Selfridge test. No BPSW counterexamples have been found with any of the Lucas tests described.</p> <h3>is_euler_plumb_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if the input passes Colin Plumb's Euler Criterion primality test. Pseudoprimes to this test are a subset of the base 2 Fermat and Euler tests, but a superset of the base 2 strong pseudoprime (Miller-Rabin) test.</p>
<p>The main reason for this test is that is very slightly more efficient than other probable prime tests.</p> <h3>is_perrin_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; divides P(n) where P(n) is the Perrin number of &quot;n&quot;. The Perrin sequence is defined by &quot;P(n) = P(n-2) + P(n-3)&quot; with &quot;P(0) = 3, <a href="/docs/linux/man/1-p/">P</a>(1) = 0, P(2) = 2&quot;.</p>
<p>This is not a commonly used test, as it runs slower than most of the other probable prime tests and offers little benefit, especially over combined tests like &quot;is_bpsw_prime&quot;, &quot;is_frobenius_underwood_pseudoprime&quot;, and &quot;is_frobenius_khashin_pseudoprime&quot;.</p>
<p>An optional second argument &quot;r&quot; indicates whether to run additional tests. With &quot;r=1&quot;, &quot;P(-n) = -1 mod n&quot; is also verified, creating the &quot;minimal restricted&quot; test. With &quot;r=2&quot;, the full signature is also tested using the Adams and Shanks (1982) rules (without the quadratic form test). With &quot;r=3&quot;, the full signature is tested using the Grantham (2000) test, which additionally does not allow pseudoprimes to be divisible by 2 or 23. The minimal restricted pseudoprime sequence is OEIS A018187 &lt;http://oeis.org/A018187&gt;.</p> <h3>is_frobenius_pseudoprime</h3>
<p>Given an integer &quot;n&quot; and two optional integer parameters &quot;a&quot; and &quot;b&quot;, returns 1 if &quot;n&quot; is positive and a Frobenius probable prime with respect to the polynomial &quot;x^2 - ax + b&quot;. Without the parameters, &quot;b = 2&quot; and &quot;a&quot; is the least positive odd number such that &quot;(a^2-4b|n) = -1&quot;. This selection has no pseudoprimes below &quot;2^64&quot; and none known. In any case, the discriminant &quot;a^2-4b&quot; must not be a perfect square.</p> <h3>is_frobenius_underwood_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes the efficient Frobenius test of Paul Underwood, and returns 0 otherwise. This selects a parameter &quot;a&quot; as the least non-negative integer such that &quot;(a^2-4|n)=-1&quot;, then verifies that &quot;(x+2)^(n+1) = 2a + 5 mod (x^2-ax+1,n)&quot;. This combines a Fermat and Lucas test at a computational cost of about 2.5x a strong pseudoprime test. This makes it similar to, but faster than, a standard Frobenius test.</p>
<p>This test is deterministic (no randomness is used). There are no known pseudoprimes to this test. This test also has no overlap with the BPSW test, making it a very effective method for adding additional certainty.</p> <h3>is_frobenius_khashin_pseudoprime</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is positive and passes the Frobenius test of Sergey Khashin, and returns 0 otherwise. The test verifies &quot;n&quot; is not a perfect square, selects the parameter &quot;c&quot; as the smallest odd prime such that &quot;(c|n)=-1&quot;, then verifies that &quot;(1+D)^n = (1-D) mod n&quot; where &quot;D = sqrt(c) mod n&quot;.</p>
<p>This test is deterministic (no randomness is used). There are no known pseudoprimes to this test.</p> <h3>is_bpsw_prime</h3>
<p>Given an integer input, returns 0 (composite), 2 (definitely prime), or 1 (probably prime), using the BPSW primality test (extra-strong variant).</p>
<p>This function does the extra-strong BPSW test and nothing more. That is, it will skip all pretests and any extra work that the &quot;is_prob_prime&quot; test may add. This saves some time if the input has no small factors, such as testing results that have been sieved.</p> <h3>is_trial_prime</h3>
<p>Takes a positive number as input, and returns 1 if the input is not divisible by any prime less than or equal to the square root of the input. This is simple trial division by primes. There is little practical use as we have much more efficient primality and compositeness tests, but it can be a useful comparison.</p> <h3>is_aks_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_aks_prime($n);
</pre>
<p>Takes a positive number as input, and returns 1 if the input passes the Agrawal-Kayal-Saxena (AKS) primality test. This is a deterministic unconditional primality test which runs in polynomial time for general input.</p>
<p>The particular method used is theorem 4.1 from Bernstein (2003). This is substantially faster than the original AKS publication, the later version with improvements by Lenstra (sometimes called the V6 paper), or the later improvements of Voloch and Bornemann. It is, by a large order, faster than any other known implementation as of early 2017.</p>
<p>For theoretical analysis of the primality task, AKS is extremely important. In practice, it is essentially useless. Estimated run time for a 150 digit input is over 2 days, making the case that while the algorithmic complexity <i>growth</i> is polynomial, the constants are extremely high. It will take years for for numbers that ECPP or APR-CL can prove in seconds.</p>
<p>With the &quot;verbose&quot; option set to 1, the chosen &quot;r&quot; and &quot;s&quot; values are printed before the test starts. With &quot;verbose&quot; set to 2 or higher, each of the &quot;s&quot; tests results in a &quot;.&quot; output as the test runs, allowing progress to be monitored.</p>
<p>Typically you should use &quot;is_provable_prime&quot; and let it decide the method.</p> <h3>is_mersenne_prime</h3>
<pre>  say &quot;2^607-1 (M607) is a Mersenne prime&quot; if is_mersenne_prime(607);
</pre>
<p>Takes a positive number &quot;p&quot; as input and returns 1 if &quot;2^p-1&quot; is prime. After some pre-testing, the Lucas-Lehmer test is performed. This is a deterministic unconditional test that runs very fast compared to other primality methods for numbers of comparable size, and vastly faster than any known general-form primality proof methods.</p> <h3>is_llr_prime</h3>
<p>Takes a positive number &quot;n&quot; as input and returns one of: 0 (definitely composite), 2 (definitely prime), or -1 (test does not indicate anything). This implements the Lucas-Lehmer-Riesel test for fast deterministic primality testing on numbers of the form &quot;k * 2^n - 1&quot;. If the input is not of this form or if &quot;k &gt;= 2^n&quot; then -1 will be returned as the test does not apply. If &quot;k = 1&quot; then this is a Mersenne number and the Lucas-Lehmer test is used. Otherwise, the LLR test is performed. While not as fast as the Lucas-Lehmer test for Mersenne numbers, it is almost as fast as a single strong pseudoprime test (i.e. Miller-Rabin test) while giving a certain answer.</p> <h3>is_proth_prime</h3>
<p>Takes a positive number &quot;n&quot; as input and returns one of: 0 (definitely composite), 2 (definitely prime), or -1 (test does not indicate anything). This applies Proth's theorem for fast Las Vegas primality testing on numbers of the form &quot;k * 2^n + 1&quot;. If the input is not of this form or if &quot;k &gt;= 2^n&quot; then -1 will be returned as the test does not apply. Otherwise, a search is performed to find a quadratic nonresidue modulo &quot;n&quot;. If none can be found after a brief search, -1 is returned as no conclusion can be reached. Otherwise, Proth's theorem is checked which conclusively indicates primality. While not as fast as the Lucas-Lehmer test for Mersenne numbers, it is almost as fast as a single strong pseudoprime test (i.e. Miller-Rabin test) while giving a certain answer.</p> <h3>is_gaussian_prime</h3>
<p>Given two integers &quot;a&quot; and &quot;b&quot; as input, returns 0 (definitely composite), 1 (probably prime), or 2 (definitely prime) to indicate whether the complex number &quot;a+bi&quot; is a Gaussian prime. The &quot;is_prime&quot; function is used internally to make the determination.</p> <h3>is_miller_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_miller_prime($n);
  say &quot;$n is definitely prime assuming the GRH&quot; if is_miller_prime($n, 1);
</pre>
<p>Takes a positive number as input, and returns 1 if the input passes the deterministic Miller test. An optional second argument indicates whether the Generalized Riemann Hypothesis should be assumed, and defaults to 0. Setting the verbose flag to 2 or higher will show how many bases are used. The unconditional test is exponential time, while the conditional test (assuming the GRH) is polynomial time.</p>
<p>This is a very slow method in practice, and generally should not be used. The asymptotic complexity of the GRH version is good in theory, matching ECPP, but in practice it is much slower. The number of bases used by the unconditional test grows quite rapidly, impractically many past about 160 bits, and overflows a 64-bit integer at 456 bits -- sizes that are trivial for the unconditional APR-CL and ECPP tests.</p> <h3>is_nminus1_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_nminus1_prime($n);
</pre>
<p>Takes a positive number as input, and returns 1 if the input passes either theorem 5 or theorem 7 of the Brillhart-Lehmer-Selfridge primality test. This is a deterministic unconditional primality test which requires factoring &quot;n-1&quot; to a linear factor less than the cube root of the input. For small inputs (under 40 digits) this is typically very easy, and some numbers will naturally lead to this being very fast. As the input grows, this method slows down rapidly.</p>
<p>This method is most appropriate for numbers of the form &quot;k+1&quot; where &quot;k&quot; can be easily factored.</p>
<p>This is a test specifically for this proof method. The return values are:</p>

<pre>  1   We constructed a primality proof, hence C&lt;n&gt; is definitely prime.
  0   We were unable to construct a proof, hence no conclusive result.
</pre>
<p>An answer of 0 might be because &quot;n&quot; is composite, but it could also be a failure to factor or find the right parameters. Typically you should use &quot;is_provable_prime&quot; and let it decide the method and returns definitely prime, probably prime, or definitely composite.</p> <h3>is_nplus1_prime</h3>
<p>Takes a positive number as input, and returns 1 if the input passes either theorem 17 or theorem 19 of the Brillhart-Lehmer-Selfridge primality test. This is a deterministic unconditional primality test which requires factoring &quot;n+1&quot; to a linear factor less than the cube root of the input. For small inputs (under 40 digits) this is typically very easy, and some numbers will naturally lead to this being very fast. As the input grows, this method slows down rapidly.</p>
<p>Disregarding factoring, this is slightly slower than the &quot;n-1&quot; methods. It is most appropriate for numbers of the form &quot;k-1&quot; where &quot;k&quot; can be easily factored.</p>
<p>This is a test specifically for this proof method. The return values are:</p>

<pre>  1   We constructed a primality proof, hence C&lt;n&gt; is definitely prime.
  0   We were unable to construct a proof, hence no conclusive result.
</pre>
<p>An answer of 0 might be because &quot;n&quot; is composite, but it could also be a failure to factor or find the right parameters. Typically you should use &quot;is_provable_prime&quot; and let it decide the method and returns definitely prime, probably prime, or definitely composite.</p> <h3>is_bls75_prime</h3>
<p>Takes a positive number as input, and returns 1 if the input passes one of the tests from the Brillhart-Lehmer-Selfridge (1975) paper. These use partial factoring of &quot;n-1&quot; and &quot;n+1&quot;. Currently the implementation will use one of:</p>

<pre>  N-1   Corollary 1, Theorem 5, Theorem 7
  N+1   Corollary 8, Theorem 17, Theorem 19
  Comb  Theorem 20
</pre>
<p>This is appropriate for cases where either &quot;n-1&quot; or &quot;n+1&quot; can be easily factored, or when both of them have many small factors.</p>
<p>This is a test specifically for this proof method. The return values are:</p>

<pre>  1   We constructed a primality proof, hence C&lt;n&gt; is definitely prime.
  0   We were unable to construct a proof, hence no conclusive result.
</pre>
<p>An answer of 0 might be because &quot;n&quot; is composite, but it could also be a failure to factor or find the right parameters. Typically you should use &quot;is_provable_prime&quot; and let it decide the method and returns definitely prime, probably prime, or definitely composite.</p> <h3>is_ecpp_prime</h3>
<pre>  say &quot;$n is definitely prime&quot; if is_ecpp_prime($n);
</pre>
<p>Takes a positive number as input, and returns 1 if the input passes the ECPP primality test. This is the Atkin-Morain Elliptic Curve Primality Proving algorithm. It is the fastest primality proving method in Math::Prime::Util.</p>
<p>This implementation uses a &quot;factor all strategy&quot; (FAS) with backtracking. A limited set of about 500 precalculated discriminants are used, which works well for inputs up to 300 digits, and for many inputs up to one thousand digits. Having a larger set will help with large numbers (a set of 2650 is available on github in the &quot;xt/&quot; directory). A future implementation may include code to generate class polynomials as needed.</p>
<p>This is a test specifically for this proof method. The return values are:</p>

<pre>  1   We constructed a primality proof, hence C&lt;n&gt; is definitely prime.
  0   We were unable to construct a proof, hence no conclusive result.
</pre>
<p>An answer of 0 might be because &quot;n&quot; is composite, but it could also be a failure to factor or find the right parameters. Typically you should use &quot;is_provable_prime&quot; and let it decide the method and returns definitely prime, probably prime, or definitely composite.</p> <h3>primes</h3>
<pre>  my $aref1 = primes( 1_000_000 );
  my $aref2 = primes( 2 ** 448, 2 ** 448 + 10000 );
  say join &quot;,&quot;, @{primes( 2**2048, 2**2048 + 10000 )};
</pre>
<p>Returns all the primes between the lower and upper limits (inclusive), with a lower limit of 2 if none is given.</p>
<p>An array reference is returned, matching the signature of the function of the same name in Math::Prime::Util.</p>
<p>Values above 64-bit are extra-strong BPSW probable primes.</p> <h3>prime_count</h3>
<p>Returns the number of primes up to &quot;n&quot; (single argument) or between &quot;lo&quot; and &quot;hi&quot; (two arguments). The values are inclusive.</p>
<p>The method is simple sieving followed by primality testing. This is appropriate for small ranges and is useful for very large arguments. The Math::Prime::Util module has much more sophisticated methods for 64-bit arguments.</p> <h3>prime_count_lower</h3> <h3>prime_count_upper</h3>
<p>Returns lower or upper bounds for the prime count of the input &quot;n&quot;.</p>
<p>Bounds use Dusart 2010, Büthe 2014, Büthe 2015, and Axler 2017.</p> <h3>sieve_primes</h3>
<pre>  my @primes = sieve_primes(2**100, 2**100 + 10000);
  my @candidates = sieve_primes(2**1000, 2**1000 + 10000, 40000);
</pre>
<p>Given two arguments &quot;low&quot; and &quot;high&quot;, this returns the primes in the interval (inclusive) as a list. It operates similar to primes, though must always have an lower and upper bound and returns a list.</p>
<p>With three arguments &quot;low&quot;, &quot;high&quot;, and &quot;limit&quot;, this does a partial sieve over the inclusive range and returns the list that pass the sieve. If &quot;limit&quot; is less than 2 then it is identical to the two-argument version, in that a primality test will be performed after sieving. Otherwise, sieving is performed up to and including &quot;limit&quot;.</p>
<p>The two-argument version is typically only used internally and adds little functionality. The three-argument version is quite useful for applications that want to apply their own primality or other tests, and wish to have a list of values in the range with no small factors. This is quite common for applications involving prime gaps.</p>
<p>Also see &quot;sieve_range&quot;.</p> <h3>sieve_range</h3>
<pre>  my @candidates = sieve_range(2**1000, 10000, 40000);
</pre>
<p>Given a start value &quot;n&quot;, and native unsigned integers &quot;width&quot; and &quot;depth&quot;, a sieve of maximum depth &quot;depth&quot; is done for the &quot;width&quot; consecutive numbers beginning with &quot;n&quot;. An array of offsets from the start is returned.</p>
<p>The returned list contains those offsets in the range &quot;n&quot; to &quot;n+width-1&quot; where &quot;n + offset&quot; has no prime factors less than or equal to &quot;depth&quot;.</p>
<p>This function is very similar to the three argument form of &quot;sieve_primes&quot;. The differences are using &quot;(n,width)&quot; instead of &quot;(low,high)&quot;, and most importantly returning small offsets from the start value rather than the values themselves. This can substantially reduce overhead for multi-thousand digit numbers.</p> <h3>sieve_twin_primes</h3>
<pre>  my @primes = sieve_twin_primes(2**1000, 2**1000 + 500000);
</pre>
<p>Given two arguments &quot;low&quot; and &quot;high&quot;, this returns each lower twin prime in the interval (inclusive). The result is a list, not a reference.</p>
<p>This does a partial sieve of the range, removes any non-twin candidates, then checks that each pair are both BPSW probable primes. This is substantially more efficient than sieving for all primes followed by removing those that are not twin primes.</p> <h3>sieve_prime_cluster</h3>
<pre>  # Find some prime septuplets
  my @s = sieve_prime_cluster(2**100, 2**100+1e12, 2,6,8,12,18,20);
</pre>
<p>Efficiently finds prime clusters between the first two arguments &quot;low&quot; and &quot;high&quot; (inclusive). The remaining arguments describe the cluster. The cluster values must be even, less than 31 bits, and strictly increasing. Given a cluster set &quot;C&quot;, the returned values are all primes in the range where &quot;p+c&quot; is prime for all &quot;c&quot; in the cluster set &quot;C&quot;.</p>
<p>The cluster is described as offsets from 0, with the implicit prime at 0. Hence an empty list is asking for all primes (the cluster &quot;p+0&quot;). A list with the single value 2 will find all twin primes (the cluster where &quot;p+0&quot; and &quot;p+2&quot; are prime). The list &quot;2,6,8&quot; will find prime quadruplets. Note that there is no requirement that the list denote a constellation (a cluster with minimal distance) -- the list &quot;42,92,606&quot; is just fine.</p>
<p>For long clusters, e.g. OEIS series A213601 &lt;http://oeis.org/A213601&gt; prime 12-tuplets, this will be immensely more efficient than filtering out the cluster from a list of primes. For that example, a range of &quot;10^13&quot; takes less than a second to search -- thousands of times faster than filtering results from primes or twin primes. Shorter clusters are not quite this efficient, and the overhead for returning large arrays should not be ignored.</p> <h3>next_prime</h3>
<pre>  $n = next_prime($n);
</pre>
<p>Returns the prime following the input number (the smallest prime number that is greater than the input number). The function &quot;is_prob_prime&quot; is used to determine when a prime is found, hence the result is a probable prime (using BPSW).</p>
<p>For large inputs this function is quite a bit faster than GMP's &quot;mpz_nextprime&quot; or Pari's &quot;nextprime&quot;.</p> <h3>prev_prime</h3>
<pre>  $n = prev_prime($n);
</pre>
<p>Returns the prime preceding the input number (the largest prime number that is less than the input number). 0 is returned if the input is 2 or lower. The function &quot;is_prob_prime&quot; is used to determine when a prime is found, hence the result is a probable prime (using BPSW).</p> <h3>surround_primes</h3>
<pre>  ($dprev, $dnext) = surround_primes($n);
</pre>
<p>Returns the distances to the previous and next primes of the input &quot;n&quot;. This is slightly more efficient than calling both &quot;prev_prime&quot; and &quot;next_prime&quot;, and returning the distances as native integers is more efficient with large inputs.</p>
<p>If an optional second argument &quot;d&quot; is given, and the input &quot;n&quot; is larger than &quot;2^64&quot;, then if a SPSP-2 is found in the range &quot;n-d&quot; to &quot;n+d&quot; (inclusive) then it will be returned with the other argument set to 0. Otherwise, the first SPSP-2 values found are returned. This feature is especially useful for prime gap searches as well as finding the nearest prime to a value.</p>
<p>Note that with a non-zero second argument, the values returned have not undergone a full BPSW test; just sieving and a SPSP-2 test.</p> <h3>next_twin_prime</h3>
<p>Returns the start of the next twin prime after the input &quot;n&quot;. The returned value will always be greater than the input. For a return value of &quot;t&quot;, both &quot;t&quot; and &quot;t+2&quot; will be a probable prime (using BPSW).</p> <h3>random_nbit_prime</h3>
<pre>  say &quot;random 512-bit prime: &quot;, random_nbit_prime(512);
</pre>
<p>Returns a randomly selected prime of exactly &quot;n&quot; bits. &quot;undef&quot; is returned if &quot;n&quot; is less than 2. The returned prime has passed the &quot;is_prob_prime&quot; (extra strong BPSW) test.</p> <h3>random_safe_prime</h3>
<p>Returns a randomly selected safe prime of exactly &quot;n&quot; bits. &quot;n&quot; must be at least 3. The returned value &quot;p&quot; will be of the form &quot;2q+1&quot; where &quot;q&quot; has passed the extra strong BPSW test. &quot;p&quot; is guaranteed to be a prime if &quot;q&quot; is prime.</p>
<p>Setting verbose level to 3 or higher will produce progress output not unlike &quot;openssl&quot;. A &quot;.&quot; for each candidate that passes pretests, a &quot;+&quot; for those where one is likely prime, and &quot;*&quot; when both are likely prime with only confirmation tests remaining.</p>
<p>This generates safe primes about 4-10x faster than &quot;openssl&quot;'s &quot;dhparam&quot;.</p> <h3>random_strong_prime</h3>
<pre>  say &quot;random 512-bit strong prime: &quot;, random_strong_prime(512);
</pre>
<p>Returns a randomly selected strong prime of exactly &quot;n&quot; bits. &quot;n&quot; must be at least 256. The returned prime has passed the &quot;is_prob_prime&quot; (extra strong BPSW) test.</p>
<p>Given the returned prime &quot;p&quot;, &quot;p+1&quot;, &quot;q=p-1&quot;, and &quot;q-1&quot; will all have a large factor. This makes using factoring methods such as p-1 and p+1 much harder. Gordon's algorithm is used. The value of using strong primes is questionable over proper random primes when the number of bits is at least 1024.</p> <h3>random_ndigit_prime</h3>
<pre>  say &quot;random 200-digit prime: &quot;, random_ndigit_prime(200);
</pre>
<p>Returns a randomly selected prime of exactly &quot;n&quot; digits. &quot;undef&quot; is returned if &quot;n&quot; is less than 1. The returned prime has passed the &quot;is_prob_prime&quot; (extra strong BPSW) test.</p> <h3>random_prime</h3>
<pre>  say random_prime(1000, 2000);  # prime between 1000 and 2000 inclusive
</pre>
<p>Returns a random prime in the interval &quot;[a,b]&quot; or &quot;undef&quot; if no prime is in the range. The returned prime has passed the &quot;is_prob_prime&quot; (extra strong BPSW) test.</p>
<p>The random prime functions use the internal CSPRNG for randomness. This is currently ISAAC-32 but will likely change to ChaCha20 in a later release.</p>
<p>This corresponds to Mathematica's &quot;RandomPrime[{min,max}]&quot; function. This is a superset of Pari's randomprime(n) function, where our interval API is more convenient for cryptographic functions.</p> <h3>random_maurer_prime</h3>
<pre>  say &quot;random 512-bit proven prime: &quot;, random_maurer_prime(512);
</pre>
<p>Returns an n-bit proven prime using Ueli Maurer's FastPrime algorithm (1995). This results in uniform random selection of a proven prime, though not every n-bit prime can be generated with this algorithm.</p>
<p>&quot;undef&quot; is returned if &quot;n&quot; is less than 2. As a safety check, internally the extra strong BPSW test is additionally run on each intermediate and the final result.</p> <h3>random_shawe_taylor_prime</h3>
<pre>  say &quot;random 512-bit proven prime: &quot;, random_shawe_taylor_prime(512);
</pre>
<p>Returns an n-bit proven prime using the Shawe-Taylor algorithm (1986) from section C.6 of FIPS 186-4, although using our CSPRNG rather than SHA-256. This is a slightly simpler and older (1986) method than Maurer's algorithm. It is a bit faster than Maurer's method but has a smaller subset of returned primes.</p>
<p>&quot;undef&quot; is returned if &quot;n&quot; is less than 2. As a safety check, internally the extra strong BPSW test is additionally run on each intermediate and the final result.</p> <h3>random_maurer_prime_with_cert</h3>
<p>Like &quot;random_maurer_prime&quot; but also returns a string certificate.</p> <h3>random_shawe_taylor_prime_with_cert</h3>
<p>Like &quot;random_shawe_taylor_prime&quot; but also returns a string certificate.</p> <h3>lucasu</h3>
<pre>  say &quot;Fibonacci($_) = &quot;, lucasu(1,-1,$_) for 0..100;
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, computes &quot;U_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;. These include the Fibonacci numbers (&quot;1,-1&quot;), the Pell numbers (&quot;2,-1&quot;), the Jacobsthal numbers (&quot;1,-2&quot;), the Mersenne numbers (&quot;3,2&quot;), and more.</p>
<p>This corresponds to OpenPFGW's &quot;lucasU&quot; function and gmpy2's &quot;lucasu&quot; function.</p> <h3>lucasv</h3>
<pre>  say &quot;Lucas($_) = &quot;, lucasv(1,-1,$_) for 0..100;
</pre>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, computes &quot;V_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;. These include the Lucas numbers (&quot;1,-1&quot;).</p>
<p>This corresponds to OpenPFGW's &quot;lucasV&quot; function and gmpy2's &quot;lucasv&quot; function.</p> <h3>lucasuv</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, and the non-negative integer &quot;k&quot;, return (&quot;U_k&quot; modulo &quot;n&quot;, &quot;V_k&quot; modulo &quot;n&quot;) for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;.</p> <h3>lucasumod</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, computes &quot;U_k&quot; modulo &quot;|n|&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;.</p> <h3>lucasvmod</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, computes &quot;V_k&quot; modulo &quot;|n|&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;.</p>
<p>This can be particularly efficient, especially if &quot;Q=1&quot;.</p> <h3>lucasuvmod</h3>
<p>Given integers &quot;P&quot;, &quot;Q&quot;, the non-negative integer &quot;k&quot;, and the integer &quot;n&quot;, returns (&quot;U_k&quot; modulo &quot;|n|&quot;, &quot;V_k&quot; modulo &quot;|n|&quot;) for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;.</p> <h3>lucas_sequence</h3>
<pre>  my($U, $V, $Qk) = lucas_sequence($n, $P, $Q, $k)
</pre>
<p>Computes &quot;U_k&quot;, &quot;V_k&quot;, and &quot;Q_k&quot; for the Lucas sequence defined by &quot;P&quot;,&quot;Q&quot;, modulo &quot;n&quot;. The modular Lucas sequence is used in a number of primality tests and proofs.</p>
<p>&quot;k&quot; must be non-negative, and &quot;n&quot; must be greater than zero. &quot;P&quot; and &quot;Q&quot; are restricted to native signed integers. The newer function &quot;lucasuvmod&quot; accepts bigint values.</p> <h3>primorial</h3>
<pre>  $p = primorial($n);
</pre>
<p>Given an unsigned integer argument, returns the product of the prime numbers which are less than or equal to &quot;n&quot;. This definition of &quot;n#&quot; follows OEIS series A034386 &lt;http://oeis.org/A034386&gt; and Wikipedia: Primorial definition for natural numbers &lt;http://en.wikipedia.org/wiki/Primorial#Definition_for_natural_numbers&gt;.</p> <h3>pn_primorial</h3>
<pre>  $p = pn_primorial($n)
</pre>
<p>Given an unsigned integer argument, returns the product of the first &quot;n&quot; prime numbers. This definition of &quot;p_n#&quot; follows OEIS series A002110 &lt;http://oeis.org/A002110&gt; and Wikipedia: Primorial definition for prime numbers &lt;http://en.wikipedia.org/wiki/Primorial#Definition_for_prime_numbers&gt;.</p>
<p>The two are related with the relationships:</p>

<pre>  pn_primorial($n)  ==   primorial( nth_prime($n) )
  primorial($n)     ==   pn_primorial( prime_count($n) )
</pre> <h3>factorial</h3>
<p>Given positive integer argument &quot;n&quot;, returns the factorial of &quot;n&quot;, defined as the product of the integers 1 to &quot;n&quot; with the special case of &quot;factorial(0) = 1&quot;. This corresponds to Pari's factorial(n) and Mathematica's &quot;Factorial[n]&quot; functions.</p> <h3>multifactorial</h3>
<p>Given two positive integer arguments &quot;n&quot; and &quot;m&quot;, returns &quot;n!^(m)&quot;, the multifactorial. &quot;m=1&quot; is the standard &quot;factorial&quot; while &quot;m=2&quot; is the double factorial. While the factorial is the product of all integers &quot;n&quot; and below, the multifactorial skips those without the same parity as &quot;n mod m&quot;. Hence</p>

<pre>  multifactorial(n,2) = n * (n-2) * (n-4) * ...
</pre>
<p>The multifactorials are the OEIS series (m=1) OEIS series A000142 &lt;http://oeis.org/A000142&gt;, (m=2) OEIS series A006882 &lt;http://oeis.org/A006882&gt;, (m=3) OEIS series A007661 &lt;http://oeis.org/A007661&gt;, (m=4) OEIS series A007662 &lt;http://oeis.org/A007662&gt;, ...</p>
<p>Also see Peter Luschny's excellent writeup &lt;http://oeis.org/wiki/User:Peter_Luschny/Multifactorials&gt;.</p> <h3>factorialmod</h3>
<p>Given positive integer &quot;n&quot; and integer &quot;m&quot;, returns &quot;n! mod |m|&quot;. This is much faster than computing the large factorial(n) followed by a mod operation.</p>
<p>The implementation is a modular product of prime powers, including grouping of like powers to reduce the number of exponentiations. While this is quite efficient, the fast multipoint evaluation method (see Johannson (2012), used in FLINT) is significantly better.</p> <h3>factorial_sum</h3>
<p>Given positive integer argument &quot;n&quot;, returns the factorial sum of &quot;n&quot;. This is defined as the sum of factorial(k) for &quot;0 .. n-1&quot;. These are equivalent, though this function is faster:</p>

<pre>  factorial_sum($n) == vecsum(map{ factorial($_) } 0..$n-1)
</pre>
<p>This is sometimes called the left factorial, confusingly also used for &quot;subfactorial&quot;. This is OEIS series A003422 &lt;http://oeis.org/A003422&gt;.</p> <h3>subfactorial</h3>
<p>Given positive integer argument &quot;n&quot;, returns the subfactorial of &quot;n&quot;. This is also called the derangement number, and occasionally the left factorial.</p>
<p>This is OEIS series A000166 &lt;http://oeis.org/A000166&gt;. This corresponds to Mathematica's &quot;Subfactorial[n]&quot; function.</p> <h3>falling_factorial</h3>
<p>Given two integers &quot;x&quot; and &quot;n&quot;, with &quot;n&quot; non-negative, returns the falling factorial of &quot;n&quot;.</p>

<pre>  falling_factorial(x,n) = x * (x-1) * (x-2) * ... * (x-(n-1))
</pre>
<p>This corresponds to Mathematica's &quot;FactorialPower[x,n]&quot; function.</p> <h3>rising_factorial</h3>
<p>Given two integers &quot;x&quot; and &quot;n&quot;, with &quot;n&quot; non-negative, returns the rising factorial of &quot;n&quot;.</p>

<pre>  rising_factorial(x,n) = x * (x+1) * (x+2) * ... * (x+(n-1))
</pre>
<p>This corresponds to Mathematica's &quot;Pochhammer[x,n]&quot; function.</p> <h3>gcd</h3>
<p>Given a list of integers, returns the greatest common divisor. This is often used to test for coprimality &lt;https://oeis.org/wiki/Coprimality&gt;. An empty list will return 0.</p> <h3>lcm</h3>
<p>Given a list of integers, returns the least common multiple. An empty list will return 1.</p> <h3>gcdext</h3>
<p>Given two integers &quot;x&quot; and &quot;y&quot;, returns &quot;u,v,d&quot; such that &quot;d = gcd(x,y)&quot; and &quot;u*x + v*y = d&quot;. This uses the extended Euclidian algorithm to compute the values satisfying Bézout's Identity.</p>
<p>This corresponds to Pari's &quot;gcdext&quot; function, which was renamed from &quot;bezout&quot; in Pari 2.6. The results will hence match &quot;bezout&quot; in Math::Pari.</p> <h3>chinese</h3>
<pre>  say chinese( [14,643], [254,419], [87,733] );  # 87041638
</pre>
<p>Solves a system of simultaneous congruences using the Chinese Remainder Theorem (with extension to non-coprime moduli). A list of &quot;[a,n]&quot; pairs are taken as input, each representing an equation &quot;x ≡ a mod |n|&quot;. If no solution exists, &quot;undef&quot; is returned. If a solution is returned, the modulus is equal to the lcm of all the given moduli (see &quot;lcm&quot;). In the standard case where all values of &quot;n&quot; are coprime, this is just the product. The &quot;n&quot; values must be non-zero integers, while the &quot;a&quot; values are integers.</p> <h3>chinese2</h3>
<p>Functions like &quot;chinese&quot; but returns two items: the remainder and the modulus. If a solution exists, the second value (the final modulus) is equal to the lcm of the absolute values of all the given moduli.</p>
<p>If no solution exists, both return values will be &quot;undef&quot;.</p> <h3>vecsum</h3>
<p>Returns the sum of all arguments, each of which must be an integer.</p> <h3>vecprod</h3>
<p>Returns the product of all arguments, each of which must be an integer.</p> <h3>kronecker</h3>
<p>Returns the Kronecker symbol &quot;(a|n)&quot; for two integers. The possible return values with their meanings for odd prime &quot;n&quot; are:</p>

<pre>   0   a = 0 mod n
   1   a is a quadratic residue modulo n (a = x^2 mod n for some x)
  -1   a is a quadratic non-residue modulo n
</pre>
<p>The Kronecker symbol is an extension of the Jacobi symbol to all integer values of &quot;n&quot; from the latter's domain of positive odd values of &quot;n&quot;. The Jacobi symbol is itself an extension of the Legendre symbol, which is only defined for odd prime values of &quot;n&quot;. This corresponds to Pari's &quot;kronecker(a,n)&quot; function and Mathematica's &quot;KroneckerSymbol[n,m]&quot; function.</p>
<p>If &quot;n&quot; is not an odd prime, then the result does not necessarily indicate whether &quot;a&quot; is a quadratic residue mod &quot;n&quot;. Using the function &quot;is_qr&quot; will return correct results for any &quot;n&quot;, though could be slower.</p> <h3>binomial</h3>
<p>Given integer arguments &quot;n&quot; and &quot;k&quot;, returns the binomial coefficient &quot;n*(n-1)*...*(n-k+1)/k!&quot;, also known as the choose function. Negative arguments use the Kronenburg extensions &lt;http://arxiv.org/abs/1105.3689/&gt;. This corresponds to Mathematica's &quot;Binomial[n,k]&quot; function, Pari's &quot;binomial(n,k)&quot; function, and GMP's &quot;mpz_bin_ui&quot; function.</p>
<p>The second argument &quot;k&quot; must fit in an unsigned long.</p>
<p>For negative arguments, this matches Mathematica. Pari does not implement the &quot;n &lt; 0, k &lt;= n&quot; extension and instead returns 0 for this case. GMP's API does not allow negative &quot;k&quot; but otherwise matches. &quot;Math::BigInt&quot; version 1.999816 and later supports negative arguments with similar semantics. Prior to this, &quot;n &lt; 0, k &gt; 0&quot; was undefined.</p> <h3>binomialmod</h3>
<p>Given integer arguments &quot;n&quot;, &quot;k&quot;, and &quot;m&quot;, returns &quot;binomial(n,k) mod m&quot; efficiently.</p>
<p>All requirements for binomial must be met including the size of k and the treatment of negative &quot;n&quot; and &quot;k&quot;.</p>
<p>The current implementation is not optimized, but can greatly reduce the overhead associated with the very large intermediate.</p> <h3>addreal =head2 subreal =head2 mulreal =head2 divreal</h3>
<p>Returns the corresponding basic math operation applied to the two inputs. An optional third argument indicates the number of significant digits (default 40) with the result rounded.</p> <h3>logreal</h3>
<p>Returns the natural logarithm of the input &quot;n&quot;. An optional second argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>For logreal(2) we use Formula 25 from Gourdon and Sebah (2010). For other values we use AGM (Sasaki and Kanada theta method). Performance is 100-1000x faster than Math::BigFloat's GMP backend. It is 10x slower than Pari/GP 2.10 and MPFR.</p>
<p>Negative inputs are returned as &quot;-log(-n)&quot;, which matches bignum. Pari/GP and Mathematica return &quot;log(-n) + Pi*i&quot;.</p> <h3>expreal</h3>
<p>Returns &quot;e^n&quot; for the input &quot;n&quot;. An optional second argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>The implementation computes sinh(n), then &quot;e^x&quot; from that.</p> <h3>powreal</h3>
<p>Returns &quot;x^n&quot; for the inputs &quot;x&quot; and &quot;n&quot;. An optional third argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>Like &quot;logreal&quot; and &quot;expreal&quot;, this is a basic math function that is not available from the GMP library but implemented in MPFR. Since the latter is not always available, this can be useful to have.</p>
<p>A negative &quot;x&quot; with non-integer &quot;n&quot; will return undef as the result is complex. &quot;x=0&quot; with negative &quot;n&quot; will also return undef as this is dividing by zero.</p> <h3>rootreal</h3>
<p>Returns the &quot;n&quot;-th root of &quot;x&quot; for the inputs &quot;n&quot; and &quot;x&quot;. An optional third argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>This is just powreal(x^(1/n), but allows &quot;n&quot; to be easily specified in full precision.</p>
<p>Asking for the 0-th root will return undef, as will negative &quot;x&quot; with roots other than 1 or -1.</p> <h3>agmreal</h3>
<p>Returns the Arithmetic-Geometric mean (AGM) of &quot;a&quot; and &quot;b&quot;. An optional third argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>Examples of use include elementary constants (e.g. &quot;Pi&quot; and &quot;e&quot;), logs, exponentials, trigonometric functions, elliptic integrals, computing pendulum periods, and more.</p>
<p>This corresponds to Pari's &quot;agm(x,y)&quot; function, limited to positive reals (Pari also handles negative, complex, p-adic, and power series arguments).</p> <h3>bernfrac</h3>
<p>Returns the Bernoulli number &quot;B_n&quot; for an integer argument &quot;n&quot;, as a rational number. Two values are returned, the numerator and denominator. B_1 = 1/2. This corresponds to Pari's bernfrac(n) and Mathematica's &quot;BernoulliB&quot; functions.</p> <h3>bernreal</h3>
<p>Returns the Bernoulli number &quot;B_n&quot; for an integer argument &quot;n&quot;, as a string floating point. An optional second argument indicates the number of significant digits to be used, with the result rounded. The default is 40 digits. This corresponds to Pari's &quot;bernreal&quot; function.</p> <h3>bernvec</h3>
<pre>  say join &quot;, &quot;, map { join &quot;/&quot; ,@$_; } bernvec(8);
  # 1/1, 1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510
</pre>
<p>Returns an array of Bernoulli numbers &quot;B_0, B_2, ..., B_2n&quot; for an integer argument &quot;n&quot;. Each array element is an 2-element array reference containing the numerator and denominator.</p>
<p>This will be faster than calling bernfrac for each value. The computed values are stored in a cache (not incremental), so later calls to to &quot;bernfrac&quot;, &quot;bernreal&quot;, &quot;bernvec&quot;, and &quot;powersum&quot; with an &quot;n&quot; in the range will be substantially faster.</p>
<p>When called in void context this just calculates and caches the values.</p>
<p>The cache is not thread aware.</p>
<p>This corresponds to Pari's bernvec(n) function, albeit noticeably slower.</p> <h3>harmfrac</h3>
<p>Returns the Harmonic number &quot;H_n&quot; for an integer argument &quot;n&quot;, as a rational number. Two values are returned, the numerator and denominator. numbers are the sum of reciprocals of the first &quot;n&quot; natural numbers: &quot;1 + 1/2 + 1/3 + ... + 1/n&quot;. This corresponds to Mathematica's &quot;HarmonicNumber&quot; function.</p> <h3>harmreal</h3>
<p>Returns the Harmonic number &quot;H_n&quot; for an integer argument &quot;n&quot;, as a string floating point. An optional second argument indicates the number of digits to be preserved past the decimal place, with a default of 40.</p> <h3>stirling</h3>
<pre>  say &quot;s(14,2) = &quot;, stirling(14, 2);
  say &quot;S(14,2) = &quot;, stirling(14, 2, 2);
</pre>
<p>Returns the Stirling numbers of either the first kind (default), the second kind, or the third kind (the unsigned Lah numbers), with the kind selected as an optional third argument. It takes two non-negative integer arguments &quot;n&quot; and &quot;k&quot; plus the optional &quot;type&quot;. This corresponds to Pari's &quot;stirling(n,k,{type})&quot; function and Mathematica's &quot;StirlingS1&quot; / &quot;StirlingS2&quot; functions.</p>
<p>Stirling numbers of the first kind are &quot;-1^(n-k)&quot; times the number of permutations of &quot;n&quot; symbols with exactly &quot;k&quot; cycles. Stirling numbers of the second kind are the number of ways to partition a set of &quot;n&quot; elements into &quot;k&quot; non-empty subsets. The Lah numbers are the number of ways to split a set of &quot;n&quot; elements into &quot;k&quot; non-empty lists.</p> <h3>zeta</h3>
<p>Given a positive integer or float &quot;n&quot;, returns the real Riemann Zeta value as a string floating point. An optional second argument indicates the number of digits past the decimal point (default 40).</p>
<p>The implementation is algorithm 2 of Borwein (1991). Performance with integer inputs is good, but floating point arguments with high precision will be slower than methods using MPFR. Math::Prime::Util will try to use Math::MPFR if possible.</p> <h3>li</h3>
<p>Given a positive integer or float &quot;n&quot;, returns the real Logarithmic Integral as a string floating point. An optional second argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>The implementation uses Ramanujan's series. This corresponds to Mathematica's &quot;Li&quot; function.</p> <h3>ei</h3>
<p>Given a positive integer or float &quot;n&quot;, returns the real Exponential Integral as a string floating point. An optional second argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>The implementation is simply li(exp(x)).</p> <h3>riemannr</h3>
<p>Given a positive integer or float &quot;n&quot;, returns the real Riemann R function as a string floating point. An optional second argument indicates the number of significant digits (default 40) with the result rounded.</p>
<p>The implementation is the standard Gram series. This corresponds to Mathematica's &quot;RiemannR&quot; function.</p> <h3>lambertw</h3>
<p>Given a float &quot;x&quot;, returns the principal branch of the Lambert W function. This solves for &quot;W&quot; in the equation &quot;x = W*exp(W)&quot;. The input must not be less than &quot;-1/e&quot;. This corresponds to Pari's &quot;lambertw&quot; function and Mathematica's &quot;ProductLog&quot; / &quot;LambertW&quot; function.</p> <h3>znorder</h3>
<pre>  $order = znorder(17, &quot;100000000000000000000000065&quot;);
</pre>
<p>Given two positive integers &quot;a&quot; and &quot;n&quot;, returns the multiplicative order of &quot;a&quot; modulo &quot;n&quot;. This is the smallest positive integer &quot;k&quot; such that &quot;a^k ≡ 1 mod n&quot;. Returns 1 if &quot;a = 1&quot;. Returns undef if &quot;a = 0&quot; or if &quot;a&quot; and &quot;n&quot; are not coprime, since no value will result in 1 mod n. This corresponds to Pari's &quot;znorder(Mod(a,n))&quot; function and Mathematica's &quot;MultiplicativeOrder[a,n]&quot; function.</p> <h3>znprimroot</h3>
<p>Given a positive integer &quot;n&quot;, returns the smallest primitive root of &quot;(Z/nZ)^*&quot;, or &quot;undef&quot; if no root exists. A root exists when &quot;totient($n) == carmichael_lambda($n)&quot;, which is true only if &quot;n one of {2, 4, p^k, 2p^k}&quot; for odd prime p.</p>
<p>OEIS A033948 &lt;http://oeis.org/A033948&gt; is a sequence of integers where the primitive root exists, while OEIS A046145 &lt;http://oeis.org/A046145&gt; is a list of the smallest primitive roots, which is what this function produces.</p>
<p>This is similar to Pari/GP's &quot;znprimroot&quot;, but our function always returns the smallest root. Pari/GP does not if &quot;n = 2p^k&quot;.</p> <h3>is_primitive_root</h3>
<p>Given two non-negative numbers &quot;a&quot; and &quot;n&quot;, returns 1 if &quot;a&quot; is a primitive root modulo &quot;|n|&quot;, and 0 if not. If &quot;a&quot; is a primitive root, then totient(n) is the smallest &quot;e&quot; for which &quot;a^e = 1 mod n&quot;.</p> <h3>is_semiprime</h3>
<p>Given a positive integer &quot;n&quot;, returns 1 if &quot;n&quot; is a semiprime, 0 otherwise. A semiprime is the product of exactly two primes.</p>
<p>The boolean result is the same as &quot;scalar(factor(n)) == 2&quot;, but this function performs shortcuts that can greatly speed up the operation.</p> <h3>is_almost_prime</h3>
<pre>  say is_almost_prime(6,2169229601);  # True if n has exactly 6 factors
</pre>
<p>Given positive integers &quot;k&quot; and &quot;n&quot;, returns 1 if &quot;n&quot; has exactly &quot;k&quot; prime factors, and 0 otherwise. With &quot;k=1&quot;, this is a standard primality test. With &quot;k=2&quot;, this is the same as &quot;is_semiprime&quot;.</p> <h3>is_smooth</h3>
<p>Given two non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns 1 if &quot;|n|&quot; is &quot;k&quot;-smooth, and 0 otherwise. This uses the OEIS definition: Returns true if no prime factors of &quot;n&quot; are larger than &quot;k&quot;.</p> <h3>is_rough</h3>
<p>Given two non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns 1 if &quot;|n|&quot; is &quot;k&quot;-rough, and 0 otherwise. This uses the OEIS definition: Returns true if no prime factors of &quot;n&quot; are smaller than &quot;k&quot;.</p> <h3>is_powerful</h3>
<p>Given an integer input &quot;n&quot; and an optional non-negative integer input &quot;k&quot;, returns 1 if &quot;n&quot; is &quot;k&quot;-powerful, and 0 otherwise. If &quot;k&quot; is omitted, &quot;k=2&quot; is used.</p>
<p>A k-powerful number is a positive integer where all prime factors appear at least &quot;k&quot; times. All positive integers are therefore 0- and 1-powerful. &quot;n=1&quot; is powerful for all &quot;k&quot;. 0 is returned for all negative or zero values of &quot;n&quot;.</p> <h3>is_practical</h3>
<p>Given a non-negative integer &quot;n&quot;, returns 1 if &quot;n&quot; is a practical number, and 0 otherwise. A practical number is a positive integer &quot;n&quot; such that all smaller positive integers can be represented as sums of distinct divisors of &quot;n&quot;. This is OEIS series A005153 &lt;http://oeis.org/A005153&gt;.</p> <h3>is_carmichael</h3>
<p>Given a positive integer &quot;n&quot;, returns 1 if &quot;n&quot; is a Carmichael number, 0 otherwise. These are composites that satisfy &quot;b^(n-1) ≡ 1 mod n&quot; for all &quot;1 &lt; b &lt; n&quot; relatively prime to &quot;n&quot;. Alternately Korselt's theorem says these are composites such that &quot;n&quot; is square-free and &quot;p-1&quot; divides &quot;n-1&quot; for all prime divisors &quot;p&quot; of &quot;n&quot;.</p>
<p>Inputs greater than 50 digits use a probabilistic test to avoid fully factoring the input.</p> <h3>is_fundamental</h3>
<p>Given a positive integer &quot;n&quot;, returns 1 if &quot;n&quot; is a fundamental discriminant, 0 otherwise.</p> <h3>is_totient</h3>
<p>Given an integer &quot;n&quot;, returns 1 if there exists an integer &quot;x&quot; where &quot;totient(x) == n&quot;.</p> <h3>is_polygonal</h3>
<p>Given integers &quot;x&quot; and &quot;s&quot;, return 1 if x is an s-gonal number, 0 otherwise. &quot;s&quot; must be greater than 2.</p> <h3>polygonal_nth</h3>
<p>Given integers &quot;x&quot; and &quot;s&quot;, return N if &quot;x&quot; is the &quot;N-th&quot; s-gonal number, 0 otherwise.</p> <h3>is_square_free</h3>
<p>Given integer &quot;n&quot;, returns 1 if &quot;|n|&quot; has no repeated factor.</p> <h3>is_powerfree</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns 1 if &quot;|n|&quot; has no divisor &quot;d^k&quot;, and returns 0 otherwise. This determines if &quot;|n|&quot; has any &quot;k&quot;-th (or higher) powers in the prime factorization. &quot;k&quot; defaults to 2.</p> <h3>next_powerfree</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the next k-powerfree integer. The result will be the smallest k-powerfree integer greater than &quot;n&quot;. &quot;k&quot; defaults to 2.</p> <h3>prev_powerfree</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the previous k-powerfree integer. The result will be the largest k-powerfree integer smaller than &quot;n&quot;, unless &quot;n &lt;= 1&quot;, in which case undef is returned. &quot;k&quot; defaults to 2.</p> <h3>powerfree_count</h3>
<p>Given an integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the number of k-powerfree positive integers less than or equal to &quot;n&quot;. &quot;k&quot; defaults to 2.</p> <h3>nth_powerfree</h3>
<p>Given a non-negative integer &quot;n&quot; and an optional non-negative integer &quot;k&quot;, returns the &quot;n&quot;-th k-powerfree number. If &quot;k&quot; is omitted, &quot;k=2&quot; is used. Returns undef if &quot;k&quot; is less than 2 or &quot;n=0&quot;. Returns 1 for &quot;n=1&quot;.</p> <h3>powerful_count</h3>
<pre>  my $npowerful3 = powerful_count(2**32, 3);
</pre>
<p>Given two non-negative integer inputs &quot;n&quot; and &quot;k&quot;, returns the total number of &quot;k&quot;-powerful numbers from 1 to &quot;n&quot; inclusive. If &quot;k&quot; is omitted or zero, &quot;k=2&quot; is used.</p> <h3>is_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns 1 if &quot;n&quot; is a perfect power, and 0 otherwise. That is, if &quot;n = c^k&quot; for some integers &quot;c&quot; and &quot;k&quot; with &quot;k&quot; greater than 1.</p>
<p>The results match the mpz_perfect_power_p(n) function of GMP 4.0+. Following GMP, SAGE, and FLINT, we treat -1, 0, and 1 as perfect powers.</p>
<p>For positive integers, this is OEIS series A001597 &lt;http://oeis.org/A001597&gt;.</p> <h3>next_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns the smallest perfect power greater than &quot;n&quot;. Similar in API to &quot;next_prime&quot;, but returns the next perfect power with exponent greater than 1. Starting from 0 this gives the sequence &quot;1,4,8,9,16,25,...&quot;.</p>
<p>Negative inputs are supported, with the result being the nearest value greater than &quot;n&quot; where &quot;is_perfect_power&quot; returns true.</p> <h3>prev_perfect_power</h3>
<p>Given an integer &quot;n&quot;, returns the greatest perfect power less than &quot;n&quot;. Similar in API to &quot;prev_prime&quot;, but returns the previous perfect power with exponent greater than 1.</p>
<p>Negative inputs are supported, with the result being the nearest value less than &quot;n&quot; where &quot;is_perfect_power&quot; returns true.</p> <h3>perfect_power_count</h3>
<p>Returns the number of perfect powers up to &quot;n&quot; (single argument) or between &quot;lo&quot; and &quot;hi&quot; (two arguments). The values are inclusive, and must be non-negative.</p>
<p>By convention, numbers less than 1 are not counted.</p>
<p>This is OEIS series A069623 &lt;http://oeis.org/A069623&gt;.</p> <h3>nth_perfect_power</h3>
<p>Given a non-negative integer &quot;n&quot;, returns the &quot;n&quot;-th perfect power.</p>
<p>Since the perfect power count can be calculated quite quickly, we use successive approximations with corrections provided by the count to calculate the &quot;n&quot;-th perfect power quite rapidly.</p>
<p>Similar to &quot;perfect_power_count&quot;, the convention is to exclude all integers less than 1. Hence &quot;n=0&quot; returns undef and &quot;n=1&quot; returns 1.</p> <h3>nth_perfect_power_approx</h3>
<p>Given a non-negative integer &quot;n&quot;, quickly returns a good estimate of the &quot;n&quot;-th perfect power.</p> <h3>prime_power_count</h3>
<p>Returns the number of positive prime powers up to &quot;n&quot; (single argument) or between &quot;lo&quot; and &quot;hi&quot; (two arguments). The values are inclusive.</p>
<p>This is OEIS series A025528 &lt;http://oeis.org/A025528&gt;.</p> <h3>powersum</h3> <h3>faulhaber_sum</h3>
<pre>  say powersum(111,18);
  # 41588295196841906092077874022002239896
</pre>
<p>Given &quot;n&quot; and &quot;p&quot;, returns the sum of the &quot;p&quot;-th powers of the first &quot;n&quot; positive integers. That is, the sum of &quot;k^p&quot; for &quot;k = 1 .. n&quot;. Bernoulli's formula using the Bernoulli numbers is used.</p>
<p>This uses the Bernoulli number cache. Hence if calling multiple times, the largest &quot;p&quot; value should be used first, or &quot;bernvec(p &gt;&gt; 1)&quot; should be called in void context first.</p>
<p>Additionally, because the cache is used, this is not thread safe in general. &quot;bernvec&quot; should be called once on a single thread, then future calls to &quot;powersum&quot; and the other functions can be safely done on multiple threads if and only if within that range.</p>
<p>&quot;powersum&quot; and &quot;faulhaber_sum&quot; are aliases for the same function.</p> <h3>sigma</h3>
<pre>  say &quot;Sum of divisors of $n:&quot;, sigma( $n );
  say &quot;sigma_2($n) = &quot;, sigma($n, 2);
  say &quot;Number of divisors: sigma_0($n) = &quot;, sigma($n, 0);
</pre>
<p>This function takes a positive integer as input and returns the sum of its divisors, including 1 and itself. An optional second argument &quot;k&quot; may be given, which will result in the sum of the &quot;k-th&quot; powers of the divisors to be returned.</p>
<p>This is known as the sigma function (see Hardy and Wright section 16.7, or OEIS A000203). The API is identical to Pari/GP's &quot;sigma&quot; function. This function is useful for calculating things like aliquot sums, abundant numbers, perfect numbers, etc.</p> <h3>ramanujan_tau</h3>
<p>Takes a positive integer as input and returns the value of Ramanujan's tau function. The result is a signed integer. This corresponds to Mathematica's &quot;RamanujanTau&quot; function and Pari's &quot;ramanujantau&quot; function.</p> <h3>valuation</h3>
<pre>  say &quot;$n is divisible by 2 &quot;, valuation($n,2), &quot; times.&quot;;
</pre>
<p>Given integers &quot;n&quot; and &quot;k&quot;, returns the numbers of times &quot;|n|&quot; is divisible by &quot;k&quot;. This is a very limited version of the algebraic valuation -- here it is just applied to integers.</p>
<p>&quot;k&quot; must be greater than 1. &quot;|n| = 0&quot; returns undef, and &quot;|n| = 1&quot; returns zero.</p>
<p>This corresponds to Pari and SAGE's &quot;valuation&quot; function.</p> <h3>is_qr</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, returns 1 if &quot;a&quot; is a quadratic residue modulo &quot;|n|&quot;, and 0 otherwise. A return value of 1 indicates there exists an &quot;x&quot; where &quot;a = x^2 mod |n|&quot;.</p>
<p>For odd primes, this is similar to checking &quot;a==0 || kronecker(a,n) == 1&quot;.</p>
<p>For all values, this will be equal to &quot;sqrtmod(a,n) != undef&quot;, with possibly better performance.</p>
<p>If &quot;n = 0&quot; the function returns undef.</p> <h3>hammingweight</h3>
<p>Given an integer &quot;n&quot;, returns the binary Hamming weight of abs(n). This is also called the population count, and is the number of 1s in the binary representation. This corresponds to Pari's &quot;hammingweight&quot; function for &quot;t_INT&quot; arguments.</p> <h3>moebius</h3>
<pre>  say &quot;$n is square free&quot; if moebius($n) != 0;
  $sum += moebius($_) for (1..200); say &quot;Mertens(200) = $sum&quot;;
  say &quot;Mertens(2000) = &quot;, vecsum(moebius(0,2000));
</pre>
<p>Returns μ(n), the Möbius function (also known as the Moebius, Mobius, or MoebiusMu function) for an integer input. This function is 1 if &quot;n = 1&quot;, 0 if &quot;n&quot; is not square free (i.e. &quot;n&quot; has a repeated factor), and &quot;-1^t&quot; if &quot;n&quot; is a product of &quot;t&quot; distinct primes. This is an important function in prime number theory. Like SAGE, we define &quot;moebius(0) = 0&quot; for convenience.</p>
<p>If called with two arguments, they define a range &quot;low&quot; to &quot;high&quot;, and the function returns an array with the value of the Möbius function for every n from low to high inclusive.</p> <h3>invmod</h3>
<pre>  say &quot;The inverse of 42 mod 2017 = &quot;, invmod(42,2017);
</pre>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return the inverse of &quot;a&quot; modulo &quot;n&quot;. If not defined, undef is returned. If defined, then the return value multiplied by &quot;a&quot; equals 1 modulo &quot;n&quot;.</p> <h3>sqrtmod</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return the square root of &quot;a&quot; mod &quot;|n|&quot;. If no square root exists, undef is returned. If defined, the return value &quot;r&quot; will always satisfy &quot;r^2 = a mod |n|&quot;.</p>
<p>If the modulus is prime, the function will always return &quot;r&quot;, the smaller of the two square roots (the other being &quot;-r mod |n|&quot;. If the modulus is composite, one of possibly many square roots will be returned, and it will not necessarily be the smallest.</p> <h3>negmod</h3>
<p>Given two integers &quot;a&quot; and &quot;n&quot;, return &quot;-a mod |n|&quot;.</p>
<p>This is similar to &quot;submod(0,$a,$n)&quot;.</p> <h3>addmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a+b) mod |n|&quot;. This is particularly useful when dealing with numbers that are larger than a half-word but still native size. No Perl bigint package is needed and this can be 10-200x faster than using one.</p>
<p>Like other mod functions, undef is returned if &quot;n=0&quot;.</p> <h3>submod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a-b) mod |n|&quot;. This is particularly useful when dealing with numbers that are larger than a half-word but still native size. No bigint package is needed and this can be 10-200x faster than using one.</p> <h3>mulmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a*b) mod |n|&quot;. This is particularly useful when &quot;n&quot; fits in a native integer. No bigint package is needed and this can be 10-200x faster than using one.</p> <h3>powmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a ** b) mod |n|&quot;. Typically binary exponentiation is used, so the process is very efficient. With native size inputs, no bigint library is needed.</p> <h3>divmod</h3>
<p>Given three integers &quot;a&quot;, &quot;b&quot;, and &quot;n&quot;, return &quot;(a/b) mod |n|&quot;. This is done as &quot;(a * (1/b mod |n|)) mod |n|&quot;. If &quot;n=0&quot; or no inverse of &quot;b mod |n|&quot; exists then undef if returned.</p> <h3>muladdmod</h3>
<p>Given four integers &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, and &quot;n&quot;, return &quot;(a*b+c) mod |n|&quot;.</p> <h3>mulsubmod</h3>
<p>Given four integers &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, and &quot;n&quot;, return &quot;(a*b-c) mod |n|&quot;.</p> <h3>consecutive_integer_lcm</h3>
<pre>  $lcm = consecutive_integer_lcm($n);
</pre>
<p>Given an unsigned integer argument, returns the least common multiple of all integers from 1 to &quot;n&quot;. This can be done by manipulation of the primes up to &quot;n&quot;, resulting in much faster and memory-friendly results than using factorials.</p> <h3>partitions</h3>
<p>Calculates the partition function p(n) for a non-negative integer input. This is the number of ways of writing the integer n as a sum of positive integers, without restrictions. This corresponds to Pari's &quot;numbpart&quot; function and Mathematica's &quot;PartitionsP&quot; function. The values produced in order are OEIS series A000041 &lt;http://oeis.org/A000041&gt;.</p>
<p>This uses a combinatorial calculation, which means it will not be very fast compared to Pari, Mathematica, or FLINT which use the Rademacher formula using multi-precision floating point. In 10 seconds, the pure Perl version can produce partitions(10_000) while with Math::Prime::Util::GMP it can do partitions(220_000). In contrast, in about 10 seconds Pari can solve numbpart(22_000_000).</p>
<p>If you want the enumerated partitions, see &quot;forpart&quot; in Math::Prime::Util or Integer::Partition. These are fast and memory efficient iterators, but not practical for producing the partition <i>number</i> for values over 100 or so.</p> <h3>numtoperm</h3>
<pre>  @p = numtoperm(10,654321);  # @p=(1,8,2,7,6,5,3,4,9,0)
</pre>
<p>Given a non-negative integer &quot;n&quot; and integer &quot;k&quot;, return the rank &quot;k&quot; lexicographic permutation of &quot;n&quot; elements. &quot;k&quot; will be interpreted as mod &quot;n!&quot;.</p> <h3>permtonum</h3>
<pre>  $k = permtonum([1,8,2,7,6,5,3,4,9,0]);  # $k = 654321
</pre>
<p>Given an array reference containing integers from 0 to &quot;n&quot;, returns the lexicographic permutation rank of the set. This is the inverse of the &quot;numtoperm&quot; function. All integers up to &quot;n&quot; must be present. The result will be between 0 and &quot;n!-1&quot;.</p> <h3>Pi</h3>
<p>Takes a positive integer argument &quot;n&quot; and returns the constant Pi with that many digits (including the leading 3). Rounding is performed.</p>
<p>The implementation uses either AGM or Ramanujan/Chudnovsky with binary splitting, depending on the number of digits. It is a little over 2x faster than MPFR, similar in speed to Pari/GP, but about 1.5x slower than Xue's Chudnovsky demo from the GMP web site. Specialized programs such as &quot;y-cruncher&quot; are even faster.</p>
<p>Note there is a non-trivial amount of overhead in turning the result into a string, as well as even more if using the ntheory module which further converts the result into a Math::BigFloat object.</p>
<p>Called in void context, this just calculates and caches the result.</p> <h3>Euler</h3>
<p>Takes a positive integer argument &quot;n&quot; and returns Euler's constant with that many digits. Rounding is performed.</p>
<p>The implementation is Brent-McMillan algorithm B, just like Pari/GP. Performance is about 3x faster than Pari/GP, but 2-10x slower than MPFR which uses binary splitting.</p>
<p>Called in void context, this just calculates and caches the result.</p> <h3>exp_mangoldt</h3>
<pre>  say &quot;exp(lambda($_)) = &quot;, exp_mangoldt($_) for 1 .. 100;
</pre>
<p>Returns EXP(Λ(n)), the exponential of the Mangoldt function (also known as von Mangoldt's function) for an integer value. The Mangoldt function is equal to log p if n is prime or a power of a prime, and 0 otherwise. We return the exponential so all results are integers. Hence the return value for &quot;exp_mangoldt&quot; is:</p>

<pre>   p   if n = p^m for some prime p and integer m &gt;= 1
   1   otherwise.
</pre> <h3>totient</h3>
<pre>  say &quot;The Euler totient of $n is &quot;, totient($n);
</pre>
<p>Returns φ(n), the Euler totient function (also called Euler's phi or phi function) for an integer value. This is an arithmetic function which counts the number of positive integers less than or equal to &quot;n&quot; that are relatively prime to &quot;n&quot;. Given the definition used, &quot;totient&quot; will return 0 for all &quot;n &lt; 1&quot;. This follows the logic used by SAGE. Mathematica and Pari return totient(-n) for &quot;n &lt; 0&quot;. Mathematica returns 0 for &quot;n = 0&quot;, Pari pre-2.6.2 raises and exception, and Pari 2.6.2 and newer returns 2.</p> <h3>jordan_totient</h3>
<pre>  say &quot;Jordan's totient J_$k($n) is &quot;, jordan_totient($k, $n);
</pre>
<p>Returns Jordan's totient function for a given integer value. Jordan's totient is a generalization of Euler's totient, where <br/> &quot;jordan_totient(1,$n) == euler_totient($n)&quot; This counts the number of k-tuples less than or equal to n that form a coprime tuple with n. As with &quot;totient&quot;, 0 is returned for all &quot;n &lt; 1&quot;. This function can be used to generate some other useful functions, such as the Dedekind psi function, where &quot;psi(n) = J(2,n) / J(1,n)&quot;.</p> <h3>carmichael_lambda</h3>
<p>Returns the Carmichael function (also called the reduced totient function, or Carmichael λ(n)) of a positive integer argument. It is the smallest positive integer &quot;m&quot; such that &quot;a^m = 1 mod n&quot; for every integer &quot;a&quot; coprime to &quot;n&quot;. This is OEIS series A002322 &lt;http://oeis.org/A002322&gt;.</p> <h3>liouville</h3>
<p>Returns λ(n), the Liouville function for a non-negative integer input. This is -1 raised to Ω(n) (the total number of prime factors).</p> <h3>prime_bigomega</h3>
<pre>  say &quot;$n has &quot;, prime_bigomega($n), &quot; total factors&quot;;
</pre>
<p>Returns Ω(|n|), the prime omega function returning the total number of prime factors of n including multiplicities. The result is identical to &quot;scalar(factor($n))&quot;.</p>
<p>This corresponds to Pari's &quot;bigomega&quot; function and Mathematica's &quot;PrimeOmega[n]&quot; function.</p> <h3>prime_omega</h3>
<pre>  say &quot;$n has &quot;, prime_omega($n), &quot; distinct factors&quot;;
</pre>
<p>Returns ω(|n|), the prime omega function returning the number of distinct prime factors of n. The result is identical to &quot;scalar(factor_exp($n))&quot;.</p>
<p>This corresponds to Pari's &quot;omega&quot; function and Mathematica's &quot;PrimeNu[n]&quot; function.</p> <h3>is_divisible</h3>
<p>Given integers &quot;n&quot; and &quot;d&quot;, returns 1 if &quot;n&quot; is exactly divisible by &quot;d&quot;, and 0 otherwise.</p>
<p>This corresponds to the GMP function &quot;mpz_divisible_p&quot;. This includes its semantics with &quot;d=0&quot; which returns 0 unless &quot;n=0&quot;.</p>
<p>More than one divisor can be given, e.g. &quot;is_divisible(1001,2,3,5,7)&quot;, allowing one to test multiple divisors with one call. The result is 1 if &quot;n&quot; is exactly divisible by any of the &quot;d&quot; values, and 0 if it is divisible by none of them.</p> <h3>is_congruent</h3>
<p>Given integers &quot;n&quot;, &quot;c&quot;, and &quot;d&quot;, returns 1 if &quot;n&quot; is congruent to &quot;c&quot; modulo &quot;d&quot;, and 0 otherwise.</p>
<p>This corresponds to the GMP function &quot;mpz_congruent_p&quot;. This includes its semantics with &quot;d=0&quot; which returns 0 unless &quot;n=c&quot;.</p> <h3>is_power</h3>
<pre>  say &quot;$n is a perfect square&quot; if is_power($n, 2);
  say &quot;$n is a perfect cube&quot; if is_power($n, 3);
  say &quot;$n is a &quot;, is_power($n), &quot;-th power&quot;;
</pre>
<p>Given a single positive integer input &quot;n&quot;, returns k if &quot;n = p^k&quot; for some integer &quot;p &gt; 1, k &gt; 1&quot;, and 0 otherwise. The k returned is the largest possible. This can be used in a boolean statement to determine if &quot;n&quot; is a perfect power.</p>
<p>If given two arguments &quot;n&quot; and &quot;k&quot;, returns 1 if &quot;n&quot; is a &quot;k-th&quot; power, and 0 otherwise. For example, if &quot;k=2&quot; then this detects perfect squares.</p>
<p>This corresponds to Pari/GP's &quot;ispower&quot; function, with the limitations of only integer arguments and no third argument may be given to return the root.</p> <h3>is_square</h3>
<p>Given a positive integer &quot;n&quot;, returns 1 if &quot;n&quot; is a perfect square, 0 otherwise. This is identical to &quot;is_power(n,2)&quot;.</p>
<p>This corresponds to Pari/GP's &quot;issquare&quot; function.</p> <h3>is_prime_power</h3>
<p>Given an integer input &quot;n&quot;, returns &quot;k&quot; if &quot;n = p^k&quot; for some prime p, and zero otherwise.</p>
<p>This corresponds to Pari/GP's &quot;isprimepower&quot; function.</p> <h3>sqrtint</h3>
<p>Returns the truncated integer part of the square root of &quot;n&quot;.</p>
<p>This corresponds to Pari/GP's &quot;sqrtint&quot; function.</p> <h3>rootint</h3>
<p>Given &quot;n&quot; and &quot;k&quot;, returns the truncated integer part of the &quot;k-th&quot; root of &quot;n&quot;.</p>
<p>This corresponds to Pari/GP's &quot;sqrtnint&quot; function.</p> <h3>logint</h3>
<p>Given &quot;n&quot; and &quot;b&quot;, returns the integer base-&quot;b&quot; logarithm of &quot;n&quot;. This is the largest integer &quot;e&quot; such that &quot;b^e &lt;= n&quot;.</p>
<p>This corresponds to Pari/GP's &quot;logint&quot; function.</p> <h3>powint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a^b&quot;. For &lt;0^0&gt; we return 1.</p>
<p>The exponent &quot;b&quot; is converted into an unsigned long.</p> <h3>mulint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a * b&quot;.</p> <h3>addint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a + b&quot;.</p> <h3>subint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns &quot;a - b&quot;.</p> <h3>divint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the quotient &quot;a / b&quot;.</p>
<p>Floor division is used, so q is rounded towards -inf and the remainder has the same sign as the divisor &quot;b&quot;. This is the same as modern &quot;bdiv&quot; in Math::BigInt and the GMP &quot;fdiv&quot; functions, but not the same as Pari/GP's &quot;\\&quot; operator.</p> <h3>cdivint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the quotient &quot;a / b&quot; when using ceiling division. The quotient is rounded up towards +infinity and the remainder will have the opposite sign as the divisor &quot;b&quot;.</p> <h3>modint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns the modulo &quot;a % b&quot;.</p>

<pre>    C&lt;r = a - b * floor(a / b)&gt;
</pre>
<p>Floor division is used, so q is rounded towards -inf and r has the same sign as the divisor &quot;b&quot;. This is the same as modern &quot;bmod&quot; in Math::BigInt and the GMP &quot;fdiv&quot; functions, but not the same as Pari/GP's &quot;%&quot; operator.</p> <h3>divrem</h3>
<pre>    my($quo, $rem) = divrem($a, $b);
</pre>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the Euclidean quotient and the Euclidean remainder.</p>
<p>This corresponds to Pari/GP's &quot;divrem&quot; function. There is no explicit function in Math::BigInt that gives this division method for signed inputs.</p> <h3>tdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the truncated quotient and the truncated remainder.</p>
<p>The resulting pair will match &quot;btdiv&quot; in Math::BigInt and &quot;btmod&quot; in Math::BigInt.</p> <h3>fdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the floor quotient and the floor remainder.</p> <h3>cdivrem</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns a list of two items: the ceiling quotient and the ceiling remainder.</p> <h3>lshiftint</h3>
<p>Given an integer &quot;n&quot; and an optional signed integer number of bits &quot;k&quot;, perform a left shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to multiplying by &quot;2^k&quot;.</p>
<p>This corresponds to Pari/GP's &quot;shift&quot; function with a positive number of bits, and Mathematica's &quot;BitShiftLeft&quot; function.</p> <h3>rshiftint</h3>
<p>Given an integer &quot;n&quot; and an optional signed integer number of bits &quot;k&quot;, perform a right shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to truncated division by &quot;2^k&quot;. With a negative &quot;n&quot;, the result is equal to &quot;-rshiftint(-n,k)&quot;.</p>
<p>This corresponds to Pari/GP's &quot;shift&quot; function with a negative number of bits, and Mathematica's &quot;BitShiftRight&quot; function. The result is equal to dividing by the power of 2 using &quot;tdivrem&quot; or GMP's &quot;mpz_tdiv_q_2exp&quot;.</p> <h3>rashiftint</h3>
<p>Given an integer &quot;n&quot; and an optional signed integer number of bits &quot;k&quot;, perform a signed arithmetic right shift of &quot;n&quot; by &quot;k&quot; bits. If the second argument is not provided, it is assumed to be 1. This is equivalent to floor division by &quot;2^k&quot;. For non-negative &quot;n&quot;, this is always equal to &quot;rshiftint&quot;.</p>
<p>With negative arguments it is similar to Math::BigInt#brsft, Python, and Java's BigInteger, which use floor division by &quot;2^k&quot;. The result is equal to dividing by the power of 2 using &quot;divint&quot; or GMP's &quot;mpz_fdiv_q_2exp&quot;.</p> <h3>absint</h3>
<p>Given integer &quot;n&quot;, return &quot;|n|&quot;, i.e. the absolute value of &quot;n&quot;.</p> <h3>negint</h3>
<p>Given integer &quot;n&quot;, return &quot;-n&quot;.</p> <h3>signint</h3>
<p>Given an integer &quot;n&quot;, returns the sign of &quot;n&quot;. Returns -1, 0, or 1 if &quot;n&quot; is negative, zero, or positive respectively.</p> <h3>cmpint</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, returns -1, 0, or 1 if &quot;a&quot; is respectively less than, equal to, or greater than &quot;b&quot;.</p> <h3>cmpabsint</h3>
<p>As &quot;cmpint&quot; but using the absolute values of &quot;a&quot; and &quot;b&quot;.</p> <h3>add1int</h3>
<p>Given integer &quot;n&quot;, return &quot;n+1&quot;.</p> <h3>sub1int</h3>
<p>Given integer &quot;n&quot;, return &quot;n-1&quot;.</p> <h3>setbit</h3>
<p>Given integer &quot;n&quot; and a positive integer bit position &quot;k&quot;, return &quot;n&quot; with bit &quot;k&quot; set.</p> <h3>clrbit</h3>
<p>Given integer &quot;n&quot; and a positive integer bit position &quot;k&quot;, return &quot;n&quot; with bit &quot;k&quot; cleared.</p> <h3>notbit</h3>
<p>Given integer &quot;n&quot; and a positive integer bit position &quot;k&quot;, return &quot;n&quot; with bit &quot;k&quot; complemented.</p> <h3>tstbit</h3>
<p>Given integer &quot;n&quot; and a positive integer bit position &quot;k&quot;, return the value of bit &quot;k&quot;.</p> <h3>bitand</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, return bitwise &quot;a AND b&quot;.</p> <h3>bitor</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, return bitwise &quot;a OR b&quot;.</p> <h3>bitxor</h3>
<p>Given integers &quot;a&quot; and &quot;b&quot;, return bitwise &quot;a XOR b&quot;.</p> <h3>bitnot</h3>
<p>Given integer &quot;n&quot;, return bitwise &quot;NOT n&quot;.</p> <h3>factor</h3>
<pre>  @factors = factor(640552686568398413516426919223357728279912327120302109778516984973296910867431808451611740398561987580967216226094312377767778241368426651540749005659);
  # Returns an array of 11 factors
</pre>
<p>Returns a list of prime factors of a positive number, in numerical order. The special cases of &quot;n = 0&quot; and &quot;n = 1&quot; will return &quot;n&quot;.</p>
<p>Like most advanced factoring programs, a mix of methods is used. This includes trial division for small factors, perfect power detection, Pollard's Rho, Pollard's P-1 with various smoothness and stage settings, Hart's OLF (a Fermat variant), ECM (elliptic curve method), and QS (quadratic sieve). Certainly improvements could be designed for this algorithm (suggestions are welcome).</p>
<p>In practice, this factors 26-digit semiprimes in under &quot;100ms&quot;, 36-digit semiprimes in under one second. Arbitrary integers are factored faster. It is many orders of magnitude faster than any other factoring module on CPAN circa 2013. It is comparable in speed to Math::Pari's &quot;factorint&quot; for most inputs.</p>
<p>If you want better factoring in general, I recommend looking at the standalone programs yafu &lt;http://sourceforge.net/projects/yafu/&gt;, msieve &lt;http://sourceforge.net/projects/msieve/&gt;, gmp-ecm &lt;http://ecm.gforge.inria.fr/&gt;, and GGNFS &lt;http://sourceforge.net/projects/ggnfs/&gt;.</p> <h3>divisors</h3>
<pre>  my @divisors = divisors(30);   # returns (1, 2, 3, 5, 6, 10, 15, 30)
</pre>
<p>Produces all the divisors of a positive number input, including 1 and the input number. The divisors are a power set of multiplications of the prime factors, returned as a sorted list with no duplications. The result is identical to that of Pari's &quot;divisors&quot; and Mathematica's &quot;Divisors[n]&quot; functions.</p>
<p>In scalar context this returns the sigma0 function (OEIS A000005), and is the same result as evaluating the returned array in scalar context (but much more efficient). The result then corresponds to Pari's &quot;numdiv&quot; and Mathematica's &quot;DivisorSigma[0,n]&quot; functions.</p>
<p>An optional second positive integer argument &quot;k&quot; indicates that the results should not include any value larger than &quot;k&quot;. This is especially useful when the number has thousands of divisors and we may only be interested in the small ones.</p> <h3>trial_factor</h3>
<pre>  my @factors = trial_factor($n);
  my @factors = trial_factor($n, 1000);
</pre>
<p>Given a positive number input, tries to discover a factor using trial division. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional divisor limit may be given as the second parameter. Factoring will stop when the input is a prime, one factor is found, or the input has been tested for divisibility with all primes less than or equal to the limit. If no limit is given, then &quot;2**31-1&quot; will be used.</p>
<p>This is a good and fast initial test, and will be very fast for small numbers (e.g. under 1 million). For larger numbers, faster methods for complete factoring have been known since the 17th century.</p>
<p>For inputs larger than about 1000 digits, a dynamic product/remainder tree is used, which is faster than GMP's native methods. This helps when pruning composites or looking for very small factors.</p> <h3>prho_factor</h3>
<pre>  my @factors = prho_factor($n);
  my @factors = prho_factor($n, 100_000_000);
</pre>
<p>Given a positive number input, tries to discover a factor using Pollard's Rho method. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional number of rounds may be given as the second parameter. Factoring will stop when the input is a prime, one factor has been found, or the number of rounds has been exceeded.</p>
<p>This is the Pollard Rho method with &quot;f = x^2 + 3&quot; and default rounds 64M. It is very good at finding small factors. Typically &quot;pbrent_factor&quot; will be preferred as it behaves similarly but runs quite a bit faster. They use different parameters however, so are not completely identical.</p> <h3>pbrent_factor</h3>
<pre>  my @factors = pbrent_factor($n);
  my @factors = pbrent_factor($n, 100_000_000);
</pre>
<p>Given a positive number input, tries to discover a factor using Pollard's Rho method with Brent's algorithm. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional number of rounds may be given as the second parameter. Factoring will stop when the input is a prime, one factor has been found, or the number of rounds has been exceeded.</p>
<p>This is the Pollard Rho method using Brent's modified cycle detection, delayed &quot;gcd&quot; computations, and backtracking. It is essentially Algorithm P''2 from Brent (1980). Parameters used are &quot;f = x^2 + 3&quot; and default rounds 64M. It is very good at finding small factors.</p> <h3>pminus1_factor</h3>
<pre>  my @factors = pminus1_factor($n);
  # Set B1 smoothness to 10M, second stage automatically set.
  my @factors = pminus1_factor($n, 10_000_000);
  # Run p-1 with B1 = 10M, B2 = 100M.
  my @factors = pminus1_factor($n, 10_000_000, 100_000_000);
</pre>
<p>Given a positive number input, tries to discover a factor using Pollard's &quot;p-1&quot; method. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional first stage smoothness factor (B1) may be given as the second parameter. This will be the smoothness limit B1 for the first stage, and will use &quot;10*B1&quot; for the second stage limit B2. If a third parameter is given, it will be used as the second stage limit B2. Factoring will stop when the input is a prime, one factor has been found, or the algorithm fails to find a factor with the given smoothness.</p>
<p>This is Pollard's &quot;p-1&quot; method using a default smoothness of 5M and a second stage of &quot;B2 = 10 * B1&quot;. It can quickly find a factor &quot;p&quot; of the input &quot;n&quot; if the number &quot;p-1&quot; factors into small primes. For example &quot;n = 22095311209999409685885162322219&quot; has the factor &quot;p = 3916587618943361&quot;, where &quot;p-1 = 2^7 * 5 * 47 * 59 * 3137 * 703499&quot;, so this method will find a factor in the first stage if &quot;B1 &gt;= 703499&quot; or in the second stage if &quot;B1 &gt;= 3137&quot; and &quot;B2 &gt;= 703499&quot;.</p>
<p>The implementation is written from scratch using the basic algorithm including a second stage as described in Montgomery 1987. It is faster than most simple implementations I have seen (many of which are written assuming native precision inputs), but slower than Ben Buhrow's code used in earlier versions of yafu &lt;http://sourceforge.net/projects/yafu/&gt;, and nowhere close to the speed of the version included with modern GMP-ECM with large B values (it is actually quite a bit faster than GMP-ECM with small smoothness values).</p> <h3>pplus1_factor</h3>
<pre>  my @factors = pplus1_factor($n);
</pre>
<p>Given a positive number input, tries to discover a factor using Williams' &quot;p+1&quot; method. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional first stage smoothness factor (B1) may be given as the second parameter. This will be the smoothness limit B1 for the first stage. Factoring will stop when the input is a prime, one factor has been found, or the algorithm fails to find a factor with the given smoothness.</p> <h3>cheb_factor</h3>
<pre>  my @factors = cheb_factor($n);
  my @factors = cheb_factor($n, 1_000);          # set B1 smoothness
</pre>
<p>Given a positive number input, tries to discover a factor using properties of Chebyshev polynomials (particularly that &quot;T_mn(x) = T_m(T_n(x))&quot;) and their relationship with the Lucas sequence. This works when &quot;p-1&quot; or &quot;p+1&quot; is smooth.</p> <h3>holf_factor</h3>
<pre>  my @factors = holf_factor($n);
  my @factors = holf_factor($n, 100_000_000);
</pre>
<p>Given a positive number input, tries to discover a factor using Hart's OLF method. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional number of rounds may be given as the second parameter. Factoring will stop when the input is a prime, one factor has been found, or the number of rounds has been exceeded.</p>
<p>This is Hart's One Line Factorization method, which is a variant of Fermat's algorithm. A premultiplier of 480 is used. It is very good at factoring numbers that are close to perfect squares, or small numbers. Very naive methods of picking RSA parameters sometimes yield numbers in this form, so it can be useful to run a few rounds to check. For example, the number:</p>

<pre>  18548676741817250104151622545580576823736636896432849057 \
  10984160646722888555430591384041316374473729421512365598 \
  29709849969346650897776687202384767704706338162219624578 \
  777915220190863619885201763980069247978050169295918863
</pre>
<p>was proposed by someone as an RSA key. It is indeed composed of two distinct prime numbers of similar bit length. Most factoring methods will take a <b>very</b> long time to break this. However one factor is almost exactly 5x larger than the other, allowing HOLF to factor this 222-digit semiprime in only a few milliseconds.</p> <h3>squfof_factor</h3>
<pre>  my @factors = squfof_factor($n);
  my @factors = squfof_factor($n, 100_000_000);
</pre>
<p>Given a positive number input, tries to discover a factor using Shanks' square forms factorization method (usually known as SQUFOF). The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional number of rounds may be given as the second parameter. Factoring will stop when the input is a prime, one factor has been found, or the number of rounds has been exceeded.</p>
<p>This is Daniel Shanks' SQUFOF (square forms factorization) algorithm. The particular implementation is a non-racing multiple-multiplier version, based on code ideas of Ben Buhrow and Jason Papadopoulos as well as many others. SQUFOF is often the preferred method for small numbers, and Math::Prime::Util as well as many other packages use it was the default method for native size (e.g. 32-bit or 64-bit) numbers after trial division. The GMP version used in this module will work for larger values, but my testing indicates it is generally slower than the &quot;prho&quot; and &quot;pbrent&quot; implementations.</p> <h3>ecm_factor</h3>
<pre>  my @factors = ecm_factor($n);
  my @factors = ecm_factor($n, 12500);      # B1 = 12500
  my @factors = ecm_factor($n, 12500, 10);  # B1 = 12500, curves = 10
</pre>
<p>Given a positive number input, tries to discover a factor using ECM. The resulting array will contain either two factors (it succeeded) or the original number (no factor was found). In either case, multiplying @factors yields the original input. An optional maximum smoothness may be given as the second parameter, which relates to the size of factor to search for. An optional third parameter indicates the number of random curves to use at each smoothness value being searched.</p>
<p>This is an implementation of Hendrik Lenstra's elliptic curve factoring method, usually referred to as ECM. The implementation is reasonable, using projective coordinates, Montgomery's PRAC heuristic for EC multiplication, and two stages. It is much slower than the latest GMP-ECM, but still quite useful for factoring reasonably sized inputs.</p> <h3>qs_factor</h3>
<pre>  my @factors = qs_factor($n);
</pre>
<p>Given a positive number input, tries to discover factors using QS (the quadratic sieve). The resulting array will contain one or more numbers such that multiplying @factors yields the original input. Typically multiple factors will be produced, unlike the other &quot;..._factor&quot; routines.</p>
<p>The current implementation is a modified version of SIMPQS, a predecessor to the QS in FLINT, and was written by William Hart in 2006. It will not operate on input less than 30 digits. The memory use for large inputs is more than desired, so other methods such as &quot;pbrent_factor&quot;, &quot;pminus1_factor&quot;, and &quot;ecm_factor&quot; are recommended to begin with to filter out small factors. However, it is substantially faster than the other methods on large inputs having large factors, and is the method of choice for 35+ digit semiprimes.</p> <h3>todigits</h3>
<p>Given an integer &quot;n&quot;, return an array of digits of &quot;|n|&quot;. An optional second integer argument specifies a base (default 10). For example, given a base of 2, this returns an array of binary digits of &quot;n&quot;. An optional third argument specifies a length for the returned array. The result will be either have upper digits truncated or have leading zeros added.</p>
<p>todigits(0) returns an empty array. The base must be at least 2, and is limited to an int. Length must be at least zero and is limited to an int.</p> <h3>fromdigits</h3>
<p>Takes an array reference of base &quot;b&quot; digits in &quot;MSB -&quot; LSB&gt; order, and an optional unsigned integer base &quot;b&quot; (default 10). Returns the equivalent base-10 integer.</p>
<p>Alternately, takes a string of digits in base &quot;b&quot; instead of the the array reference, with both lower and upper case denoting digits 11 through 36.</p>
<p>Each input digit must be an unsigned int. The base must be at least 2.</p> <h3>seed_csprng</h3>
<p>Takes a non-negative integer &quot;nbytes&quot; and a string &quot;data&quot; as input. These are used to seed the internal CSPRNG used for random functions, including the random prime functions. Ideally this is 16-256 bytes of good entropy.</p>
<p>Currently the CSPRNG is ISAAC-32, and the maximum number of seed bytes used is 1024. The CSPRNG will likely change to ChaCha20 in a later release.</p> <h3>is_csprng_well_seeded</h3>
<p>Returns true if the CSPRNG has been seeded with 16 or more bytes (128 bits). There is no measurement of how &quot;good&quot; the input was.</p>
<p>On startup the module will attempt to seed the CSPRNG from &quot;/dev/urandom&quot;, so this function will return true if that was successful, but false otherwise.</p> <h3>urandomb</h3>
<pre>  $n32 = urandomb(32);    # Classic irand32, returns a UV
  $n   = urandomb(1024);  # Random integer less than 2^1024
</pre>
<p>Given a number of bits &quot;b&quot;, returns a random unsigned integer less than &quot;2^b&quot;. The result will be uniformly distributed between 0 and &quot;2^b-1&quot; inclusive.</p>
<p>This is similar to the GMP function &quot;mpz_urandomb&quot;.</p> <h3>urandomm</h3>
<pre>  $n = urandomm(100);    # random integer in [0,99]
  $n = urandomm(1024);   # random integer in [0,1023]
</pre>
<p>Given a positive integer &quot;n&quot;, returns a random unsigned integer less than &quot;n&quot;. The results will be uniformly distributed between 0 and &quot;n-1&quot; inclusive.</p>
<p>This is similar to the GMP function &quot;mpz_urandomm&quot;.</p> <h3>urandomr</h3>
<pre>  $n  = urandomr(100, 110);        # Random number [100,110]
  $nb = urandomr(2**24,2**25-1);   # Random 25-bit number
  $nd = urandomr(10**24,10**25-1); # Random 25-digit number
</pre>
<p>Given values &quot;low&quot; and &quot;high&quot;, returns a uniform random unsigned integer in the range &quot;[low,high]&quot;. Both inputs must be non-negative. If &quot;low &gt; high&quot; then function will return &quot;undef&quot;. Note that the range is inclusive, so &quot;low&quot;, &quot;high&quot;, and each integer between them have an equal probability of appearing.</p> <h3>irand</h3>
<pre>  $n32 = irand;     # random 32-bit integer
</pre>
<p>Returns a random 32-bit integer using the CSPRNG.</p>
<p>Performance is similar to &quot;rand&quot; in Math::Random::MTwist and Math::Random::Xorshift. It is somewhat faster than casting system &quot;rand&quot; to a 32-bit int. It is noticeably faster than Math::Random::ISAAC, Math::Random::ISAAC::XS, Math::Random::MT, Math::Random::MT::Auto, and Crypt::PRNG.</p> <h3>irand64</h3>
<pre>  $n64 = irand64;   # random 64-bit integer
</pre>
<p>Returns a random 64-bit integer using the CSPRNG (on 64-bit Perl).</p> <h3>drand</h3>
<pre>  $f = drand;       # random floating point value in [0,1)
  $r = drand(25);   # random floating point value in [0,25)
</pre>
<p>Returns a random NV (Perl's native floating point) using the CSPRNG.</p>
<p>The number of bits returned is equal to the mantissa bits of the NV type used for the Perl build, with a max of 64. By default Perl uses doubles and the returned values have 53 bits. If Perl is built with long double support and the long doubles have a larger mantissa, then more bits are used.</p>
<p>This gives <i>substantially</i> better quality random numbers than the default Perl &quot;rand&quot; function. Among other things, on modern Perl's, &quot;rand&quot; uses drand48, which gives 32 bits of decent random values and 16 more bits of known patterns (e.g. the 48th bit alternates, the 47th has a period of 4, etc.). There are much better choices for standard random number generators, such as the Mersenne Twister from Math::Random::MTwist.</p>
<p>Performance is similar to &quot;rand&quot; in Math::Random::MTwist and Math::Random::Xorshift. It is 1.5 - 2x slower than core &quot;rand&quot; (as are the other modules).</p> <h3>random_bytes</h3>
<pre>  $str = random_bytes(32);     # 32 random bytes
</pre>
<p>Given an unsigned number &quot;n&quot; of bytes, returns a binary string filled with random data from the CSPRNG. Performance for getting 256 byte strings:</p>

<pre>    Module/Method                  Rate   Type
    -------------             ---------   ----------------------
    Data::Entropy::Algorithms    2027/s   CSPRNG - AES Counter
    Crypt::Random                6649/s   CSPRNG - /dev/urandom
    Bytes::Random                9217/s   drand48
    Bytes::Random::Secure       23043/s   CSPRNG - ISAAC
    Math::Random::ISAAC::XS     58377/s   CSPRNG - ISAAC
    rand+pack                   82977/s   drand48
    Crypt::PRNG                298567/s   CSPRNG - Fortuna
    Bytes::Random::XS          383354/s   drand48
    ntheory                    770364/s   CSPRNG - ChaCha20
    Math::Random::MTwist      1890151/s   Mersenne Twister
    Math::Prime::Util::GMP    2045715/s   CSPRNG - ISAAC
</pre>
<p>Each of the CSPRNG modules should be high quality. There are no known flaws in any of ISAAC, AES CTR, ChaCha20, or Fortuna. The industry seems to be standardizing on ChaCha20 (e.g. BSD, Linux, TLS).</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Math::Prime::Util Has many more functions, lots of fast code for dealing with native-precision arguments (including much faster primes using sieves), and will use this module when needed for big numbers. Using Math::Prime::Util rather than this module directly is recommended.</dt> 
 
<dt>Math::Primality (version 0.08) A Perl module with support for the strong Miller-Rabin test, strong Lucas-Selfridge test, the BPSW probable prime test, next_prime / prev_prime, the AKS primality test, and prime_count. It uses Math::GMPz to do all the calculations, so is faster than pure Perl bignums, but a lot slower than XS+GMP. The prime_count function is only usable for very small inputs, but the other functions are quite good for big numbers. Make sure to use version 0.05 or newer.</dt> 
 
<dt>Math::Pari Supports quite a bit of the same functionality (and much more). See &quot;SEE ALSO&quot; in Math::Prime::Util for more detailed information on how the modules compare.</dt> 
 
<dt>yafu &lt;http://sourceforge.net/projects/yafu/&gt;, msieve &lt;http://sourceforge.net/projects/msieve/&gt;, gmp-ecm &lt;http://ecm.gforge.inria.fr/&gt;, GGNFS &lt;http://sourceforge.net/projects/ggnfs/&gt; Good general purpose factoring utilities. These will be faster than this module, and <b>much</b> better as the factor increases in size.</dt> 
 
<dt>Primo &lt;http://www.ellipsa.eu/public/primo/primo.html&gt; is the state of the art in freely available (though not open source!) primality proving programs. If you have 1000+ digit numbers to prove, you want to use this.</dt> 
 
<dt>mpz_aprcl &lt;http://sourceforge.net/projects/mpzaprcl/&gt; Open source APR-CL primality proof implementation. Fast primality proving, though without certificates.</dt> 

</dl> <h2>REFERENCES</h2>
<dl> 
<dt>Robert Baillie and Samuel S. Wagstaff, Jr., &quot;Lucas Pseudoprimes&quot;, Mathematics of Computation, v35 n152, October 1980, pp 1391-1417. &lt;http://mpqs.free.fr/LucasPseudoprimes.pdf&gt;</dt> 
 
<dt>Daniel J. Bernstein, &quot;Proving Primality After Agrawal-Kayal-Saxena&quot;, preprint, Jan 2003. &lt;http://cr.yp.to/papers/aks.pdf&gt;</dt> 
 
<dt>Jon Grantham, &quot;Frobenius Pseudoprimes&quot;, Mathematics of Computation, v70 n234, March 2000, pp 873-891. &lt;http://www.ams.org/journals/mcom/2001-70-234/S0025-5718-00-01197-2/&gt;</dt> 
 
<dt>John Brillhart, D. H. Lehmer, and J. L. Selfridge, &quot;New Primality Criteria and Factorizations of 2^m +/- 1&quot;, Mathematics of Computation, v29, n130, Apr 1975, pp 620-647. &lt;http://www.ams.org/journals/mcom/1975-29-130/S0025-5718-1975-0384673-1/S0025-5718-1975-0384673-1.pdf&gt;</dt> 
 
<dt>Richard P. Brent, &quot;An improved Monte Carlo factorization algorithm&quot;, BIT 20, 1980, pp. 176-184. &lt;http://www.cs.ox.ac.uk/people/richard.brent/pd/rpb051i.pdf&gt;</dt> 
 
<dt>Peter L. Montgomery, &quot;Speeding the Pollard and Elliptic Curve Methods of Factorization&quot;, Mathematics of Computation, v48, n177, Jan 1987, pp 243-264. &lt;http://www.ams.org/journals/mcom/1987-48-177/S0025-5718-1987-0866113-7/&gt;</dt> 
 
<dt>Richard P. Brent, &quot;Parallel Algorithms for Integer Factorisation&quot;, in Number Theory and Cryptography, Cambridge University Press, 1990, pp 26-37. &lt;http://www.cs.ox.ac.uk/people/richard.brent/pd/rpb115.pdf&gt;</dt> 
 
<dt>Richard P. Brent, &quot;Some Parallel Algorithms for Integer Factorisation&quot;, in Proc. Third Australian Supercomputer Conference, 1999. (Note: there are multiple versions of this paper) &lt;http://www.cs.ox.ac.uk/people/richard.brent/pd/rpb193.pdf&gt;</dt> 
 
<dt>William B. Hart, &quot;A One Line Factoring Algorithm&quot;, preprint. &lt;http://wstein.org/home/wstein/www/home/wbhart/onelinefactor.pdf&gt;</dt> 
 
<dt>Daniel Shanks, &quot;SQUFOF notes&quot;, unpublished notes, transcribed by Stephen McMath. &lt;http://www.usna.edu/Users/math/wdj/mcmath/shanks_squfof.pdf&gt;</dt> 
 
<dt>Jason E. Gower and Samuel S. Wagstaff, Jr, &quot;Square Form Factorization&quot;, Mathematics of Computation, v77, 2008, pages 551-588. &lt;http://homes.cerias.purdue.edu/~ssw/squfof.pdf&gt;</dt> 
 
<dt>A.O.L. Atkin and F. Morain, &quot;Elliptic Curves and primality proving&quot;, Mathematics of Computation, v61, 1993, pages 29-68. &lt;http://www.ams.org/journals/mcom/1993-61-203/S0025-5718-1993-1199989-X/&gt;</dt> 
 
<dt>R.G.E. Pinch, &quot;Some Primality Testing Algorithms&quot;, June 1993. Describes the primality testing methods used by many CAS systems and how most were compromised. Gives recommendations for primality testing APIs. &lt;http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.33.4409&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>Jason Papadopoulos wrote the &quot;tinyqs&quot; code which is basically unchanged. William Hart wrote SIMPQS which is the basis for the QS code.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Obviously none of this would be possible without the mathematicians who created and published their work. Eratosthenes, Gauss, Euler, Riemann, Fermat, Lucas, Baillie, Pollard, Brent, Montgomery, Shanks, Hart, Wagstaff, Dixon, Pomerance, A.K. Lenstra, H. W. Lenstra Jr., Atkin, Knuth, etc.</p>
<p>The GNU GMP team, whose product allows me to concentrate on coding high-level algorithms and not worry about any of the details of how modular exponentiation and the like happen, and still get decent performance for my purposes.</p>
<p>Ben Buhrow and Jason Papadopoulos deserve special mention for their open source factoring tools, which are both readable and fast. In particular I am leveraging their work on SQUFOF in the current implementation. They are a huge resource to the community.</p>
<p>Jonathan Leto and Bob Kuo, who wrote and distributed the Math::Primality module on CPAN. Their implementation of BPSW provided the motivation I needed to do it in this module and Math::Prime::Util. I also used their module quite a bit for testing against.</p>
<p>Paul Zimmermann's papers and GMP-ECM code were of great value for my projective ECM implementation, as well as the many papers by Brent and Montgomery.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2026 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>SIMPQS Copyright 2006, William Hart. SIMPQS is distributed under GPL v2+.</p>
