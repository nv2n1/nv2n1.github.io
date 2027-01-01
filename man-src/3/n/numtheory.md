---
title: "numtheory(3)"
name: "numtheory"
section: "3"
letter: "n"
url: "/docs/linux/man/3-numtheory/"
description: "math::numtheory – Number Theory"
---

<p>math::numtheory – Number Theory</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require math::numtheory ?1.1.4?</p><p>math::numtheory::isprime N ?option value ...?</p><p>math::numtheory::firstNprimes N</p><p>math::numtheory::primesLowerThan N</p><p>math::numtheory::primeFactors N</p><p>math::numtheory::primesLowerThan N</p><p>math::numtheory::primeFactors N</p><p>math::numtheory::uniquePrimeFactors N</p><p>math::numtheory::factors N</p><p>math::numtheory::totient N</p><p>math::numtheory::moebius N</p><p>math::numtheory::legendre a p</p><p>math::numtheory::jacobi a b</p><p>math::numtheory::gcd m n</p><p>math::numtheory::lcm m n</p><p>math::numtheory::numberPrimesGauss N</p><p>math::numtheory::numberPrimesLegendre N</p><p>math::numtheory::numberPrimesLegendreModified N</p><p>math::numtheory::differenceNumberPrimesLegendreModified lower upper</p><p>math::numtheory::listPrimePairs lower upper step</p><p>math::numtheory::listPrimeProgressions lower upper step</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package is for collecting various number-theoretic operations, with a slight bias to prime numbers.</p>
<dl> 
<dt><b>math::numtheory::isprime</b> <i>N</i> ?<i>option</i> <i>value</i> ...?</dt> 
<dd>The <b>isprime</b> command tests whether the integer <i>N</i> is a prime, returning a boolean true value for prime <i>N</i> and a boolean false value for non-prime <i>N</i>. The formal definition of ´prime' used is the conventional, that the number being tested is greater than 1 and only has trivial divisors. <p>To be precise, the return value is one of <b>0</b> (if <i>N</i> is definitely not a prime), <b>1</b> (if <i>N</i> is definitely a prime), and <b>on</b> (if <i>N</i> is probably prime); the latter two are both boolean true values. The case that an integer may be classified as &quot;probably prime&quot; arises because the Miller-Rabin algorithm used in the test implementation is basically probabilistic, and may if we are unlucky fail to detect that a number is in fact composite. Options may be used to select the risk of such &quot;false positives&quot; in the test. <b>1</b> is returned for &quot;small&quot; <i>N</i> (which currently means <i>N</i> &lt; 118670087467), where it is known that no false positives are possible.</p> <p>The only option currently defined is:</p> </dd>
</dl> <dl> 
<dt><b>-randommr</b> <i>repetitions</i></dt> 
<dd>which controls how many times the Miller-Rabin test should be repeated with randomly chosen bases. Each repetition reduces the probability of a false positive by a factor at least 4. The default for <i>repetitions</i> is 4.</dd>
<dd>Unknown options are silently ignored.</dd></dl>
<dl> 
<dt><b>math::numtheory::firstNprimes</b> <i>N</i></dt> 
<dd>Return the first N primes</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number of primes to return</dd>
</dl> <dl> 
<dt><b>math::numtheory::primesLowerThan</b> <i>N</i></dt> 
<dd>Return the prime numbers lower/equal to N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Maximum number to consider</dd>
</dl> <dl> 
<dt><b>math::numtheory::primeFactors</b> <i>N</i></dt> 
<dd>Return a list of the prime numbers in the number N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number to be factorised</dd>
</dl> <dl> 
<dt><b>math::numtheory::primesLowerThan</b> <i>N</i></dt> 
<dd>Return the prime numbers lower/equal to N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Maximum number to consider</dd>
</dl> <dl> 
<dt><b>math::numtheory::primeFactors</b> <i>N</i></dt> 
<dd>Return a list of the prime numbers in the number N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number to be factorised</dd>
</dl> <dl> 
<dt><b>math::numtheory::uniquePrimeFactors</b> <i>N</i></dt> 
<dd>Return a list of the <i>unique</i> prime numbers in the number N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number to be factorised</dd>
</dl> <dl> 
<dt><b>math::numtheory::factors</b> <i>N</i></dt> 
<dd>Return a list of all <i>unique</i> factors in the number N, including 1 and N itself</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number to be factorised</dd>
</dl> <dl> 
<dt><b>math::numtheory::totient</b> <i>N</i></dt> 
<dd>Evaluate the Euler totient function for the number N (number of numbers relatively prime to N)</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number in question</dd>
</dl> <dl> 
<dt><b>math::numtheory::moebius</b> <i>N</i></dt> 
<dd>Evaluate the Moebius function for the number N</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number in question</dd>
</dl> <dl> 
<dt><b>math::numtheory::legendre</b> <i>a</i> <i>p</i></dt> 
<dd>Evaluate the Legendre symbol (a/p)</dd>
</dl> <dl> 
<dt>integer <i>a</i> (in)</dt> 
<dd>Upper number in the symbol</dd> 
<dt>integer <i>p</i> (in)</dt> 
<dd>Lower number in the symbol (must be non-zero)</dd>
</dl> <dl> 
<dt><b>math::numtheory::jacobi</b> <i>a</i> <i>b</i></dt> 
<dd>Evaluate the Jacobi symbol (a/b)</dd>
</dl> <dl> 
<dt>integer <i>a</i> (in)</dt> 
<dd>Upper number in the symbol</dd> 
<dt>integer <i>b</i> (in)</dt> 
<dd>Lower number in the symbol (must be odd)</dd>
</dl> <dl> 
<dt><b>math::numtheory::gcd</b> <i>m</i> <i>n</i></dt> 
<dd>Return the greatest common divisor of <i>m</i> and <i>n</i></dd>
</dl> <dl> 
<dt>integer <i>m</i> (in)</dt> 
<dd>First number</dd> 
<dt>integer <i>n</i> (in)</dt> 
<dd>Second number</dd>
</dl> <dl> 
<dt><b>math::numtheory::lcm</b> <i>m</i> <i>n</i></dt> 
<dd>Return the lowest common multiple of <i>m</i> and <i>n</i></dd>
</dl> <dl> 
<dt>integer <i>m</i> (in)</dt> 
<dd>First number</dd> 
<dt>integer <i>n</i> (in)</dt> 
<dd>Second number</dd>
</dl> <dl> 
<dt><b>math::numtheory::numberPrimesGauss</b> <i>N</i></dt> 
<dd>Estimate the number of primes according the formula by Gauss.</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number in question, should be larger than 0</dd>
</dl> <dl> 
<dt><b>math::numtheory::numberPrimesLegendre</b> <i>N</i></dt> 
<dd>Estimate the number of primes according the formula by Legendre.</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number in question, should be larger than 0</dd>
</dl> <dl> 
<dt><b>math::numtheory::numberPrimesLegendreModified</b> <i>N</i></dt> 
<dd>Estimate the number of primes according the modified formula by Legendre.</dd>
</dl> <dl> 
<dt>integer <i>N</i> (in)</dt> 
<dd>Number in question, should be larger than 0</dd>
</dl> <dl> 
<dt><b>math::numtheory::differenceNumberPrimesLegendreModified</b> <i>lower</i> <i>upper</i></dt> 
<dd>Estimate the number of primes between tow limits according the modified formula by Legendre.</dd>
</dl> <dl> 
<dt>integer <i>lower</i> (in)</dt> 
<dd>Lower limit for the primes, should be larger than 0</dd> 
<dt>integer <i>upper</i> (in)</dt> 
<dd>Upper limit for the primes, should be larger than 0</dd>
</dl> <dl> 
<dt><b>math::numtheory::listPrimePairs</b> <i>lower</i> <i>upper</i> <i>step</i></dt> 
<dd>Return a list of pairs of primes each differing by the given step.</dd>
</dl> <dl> 
<dt>integer <i>lower</i> (in)</dt> 
<dd>Lower limit for the primes, should be larger than 0</dd> 
<dt>integer <i>upper</i> (in)</dt> 
<dd>Upper limit for the primes, should be larger than the lower limit</dd> 
<dt>integer <i>step</i> (in)</dt> 
<dd>Step by which the primes should differ, defaults to 2</dd>
</dl> <dl> 
<dt><b>math::numtheory::listPrimeProgressions</b> <i>lower</i> <i>upper</i> <i>step</i></dt> 
<dd>Return a list of lists of primes each differing by the given step from the previous one.</dd>
</dl> <dl> 
<dt>integer <i>lower</i> (in)</dt> 
<dd>Lower limit for the primes, should be larger than 0</dd> 
<dt>integer <i>upper</i> (in)</dt> 
<dd>Upper limit for the primes, should be larger than the lower limit</dd> 
<dt>integer <i>step</i> (in)</dt> 
<dd>Step by which the primes should differ, defaults to 2</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: numtheory</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>number theory, prime</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010 Lars Hellström &lt;Lars dot Hellstrom at residenset dot net&gt;
</pre>
