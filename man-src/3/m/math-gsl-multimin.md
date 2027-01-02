---
title: "Math::GSL::Multimin(3)"
name: "math-gsl-multimin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-multimin/"
description: "Math::GSL::Multimin – Routines for finding minima of arbitrary multidimensional functions"
---

<p>Math::GSL::Multimin – Routines for finding minima of arbitrary multidimensional functions</p> <h2>SYNOPSIS</h2>
<p>This module is not yet implemented. Patches Welcome!</p><pre><code>use Math::GSL::Multimin qw /:all/;</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions in this module :</p>
<ul> <li>&quot;gsl_multimin_fdfminimizer_alloc&quot;</li> <li>&quot;gsl_multimin_fminimizer_alloc&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_set&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_free&quot;</li> <li>&quot;gsl_multimin_fminimizer_free&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_name&quot;</li> <li>&quot;gsl_multimin_fminimizer_name&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_iterate&quot;</li> <li>&quot;gsl_multimin_fminimizer_iterate&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_x&quot;</li> <li>&quot;gsl_multimin_fminimizer_x&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_minimum&quot;</li> <li>&quot;gsl_multimin_fminimizer_minimum&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_gradient&quot;</li> <li>&quot;gsl_multimin_fminimizer_size&quot;</li> <li>&quot;gsl_multimin_fdfminimizer_restart&quot;</li> <li>&quot;gsl_multimin_test_gradient&quot;</li> <li>&quot;gsl_multimin_test_size&quot;</li>
</ul>
<p>This module also includes the following constants :</p>
<ul> <li>$gsl_multimin_fdfminimizer_conjugate_fr</li> <li>$gsl_multimin_fdfminimizer_conjugate_pr</li> <li>$gsl_multimin_fdfminimizer_vector_bfgs2</li> <li>$gsl_multimin_fdfminimizer_vector_bfgs</li> <li>$gsl_multimin_fdfminimizer_steepest_descent</li> <li>$gsl_multimin_fminimizer_nmsimplex</li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
