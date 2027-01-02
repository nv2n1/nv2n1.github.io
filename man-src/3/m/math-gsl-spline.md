---
title: "Math::GSL::Spline(3)"
name: "math-gsl-spline"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-spline/"
description: "Math::GSL::Spline – Splines"
---

<p>Math::GSL::Spline – Splines</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Spline qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>The functions described in the Interp module required the user to supply pointers to the x and y arrays on each call. The following functions are equivalent to the corresponding gsl_interp functions but maintain a copy of this data in the gsl_spline object. This removes the need to pass both xa and ya as arguments on each evaluation.</p>
<ul> <li>&quot;gsl_spline_alloc($T, $size)&quot;</li> <li>&quot;gsl_spline_init($spline, $xa, $ya, $size)&quot;</li> <li>gsl_spline_free($spline)</li> <li>gsl_spline_name($spline)</li> <li>gsl_spline_min_size($spline)</li> <li>&quot;gsl_spline_eval_e($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval_deriv_e($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval_deriv($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval_deriv2_e($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval_deriv2($spline, $x, $acc)&quot;</li> <li>&quot;gsl_spline_eval_integ_e($spline, $a, $b, $acc)&quot;</li> <li>&quot;gsl_spline_eval_integ($spline, $a, $b, $acc)&quot;</li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
