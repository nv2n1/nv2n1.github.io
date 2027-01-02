---
title: "Math::Prime::Util::PP(3)"
name: "math-prime-util-pp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-pp/"
description: "Math::Prime::Util::PP – Pure Perl version of Math::Prime::Util"
---

<p>Math::Prime::Util::PP – Pure Perl version of Math::Prime::Util</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<p>The functionality is basically identical to Math::Prime::Util, as this module is just the Pure Perl implementation. This documentation will only note differences.</p><pre><code>  # Normally you would just import the functions you are using.
  # Nothing is exported by default.
  use Math::Prime::Util ':all';</code></pre><h2>DESCRIPTION</h2>
<p>Pure Perl implementations of prime number utilities that are normally handled with XS or GMP. Having the Perl implementations (1) provides examples, (2) allows the functions to run even if XS isn't available, and (3) gives big number support if Math::Prime::Util::GMP isn't available.</p>
<p>All routines should work with native integers or multi-precision numbers. To enable big numbers, use bigint:</p>

<pre>    use bigint;
    say prime_count_approx(1000000000000000000000000);
    # says 18435599767347541878147
</pre>
<p>Or string inputs:</p>

<pre>    say prime_count_approx(&quot;1000000000000000000000000&quot;);
    # identical output.
</pre>
<p>Some functions will be very slow. Math::Prime::Util::GMP has much faster versions of many of these functions. Alternately, Math::Pari has a lot of these types of functions.</p> <h2>LIMITATIONS</h2>
<p>The SQUFOF and P+1 factoring algorithms are not implemented yet.</p> <h2>PERFORMANCE</h2>
<p>Performance compared to the XS/C code is quite poor for many operations. Some operations that are relatively close for small and medium-size values:</p>

<pre>  next_prime / prev_prime
  is_prime / is_prob_prime
  is_strong_pseudoprime
  ExponentialIntegral / LogarithmicIntegral / RiemannR
</pre>
<p>Operations that are slower include:</p>

<pre>  primes
  random_prime / random_ndigit_prime
  factor / factor_exp / divisors
  nth_prime
  prime_count
  is_aks_prime
</pre>
<p>Performance improvement in this code is still possible. The prime sieve is over 2x faster than other pure Perl sieves, but it still has room for improvement.</p>
<p>Math::Prime::Util::GMP offers &quot;C+XS+GMP&quot; support for most of the important functions, and will be vastly faster for most operations. If you install that module, Math::Prime::Util will load it automatically, meaning you should not have to think about what code is actually being used (C, GMP, or Perl).</p>
<p>Memory use will generally be higher for the PP code, and in some cases <b>much</b> higher. Some of this may be addressed in a later release.</p>
<p>For small values (e.g. primes and prime counts under 10M) most of this will not matter.</p> <h2>SEE ALSO</h2>
<p>Math::Prime::Util</p>
<p>Math::Prime::Util::GMP</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
