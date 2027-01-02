---
title: "Math::GSL::PowInt(3)"
name: "math-gsl-powint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-powint/"
description: "Math::GSL::PowInt – Integer Power functions"
---

<p>Math::GSL::PowInt – Integer Power functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::PowInt qw /gsl_pow_2 gsl_pow_4 gsl_pow_int/;
    print '2**4  = ' . gsl_pow_2(4) . "\n";
    print '4**7  = ' . gsl_pow_4(7) . "\n";
    print '17**5 = ' . gsl_pow_int(17,5) . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the GSL Integer Power functions, which allow one to quickly compute a given integer raised to any real number. It contains gsl_pow_2 to gsl_pow_9 and gsl_pow_int. If you need a power higher than 9, you can use gsl_pow_int, which takes a base as the first argument and power being raised to as the second argument.</p>
<p>You can also write</p>
<p>&quot;use Math::GSL::PowInt qw/:all/;&quot;</p>
<p>to use all available functions of the module.</p> <h2>PURPOSE</h2>
<p>This module doesn't provide much performance improvement over the Perl builtin '**' operator, but is included for completeness.</p> <h2>BENCHMARKS</h2>
<p>DANAJ has included some benchmarks in a bug report &lt;https://rt.cpan.org/Ticket/Display.html?id=96440&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
