---
title: "Math::GSL::Min(3)"
name: "math-gsl-min"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-min/"
description: "Math::GSL::Min – 1-D Minimization"
---

<p>Math::GSL::Min – 1-D Minimization</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Min qw/:all/;
    use Math::GSL::Const qw/$M_PI/;
    my $m = gsl_min_fminimizer_alloc($gsl_min_fminimizer_goldensection);
    gsl_min_fminimizer_set_with_values($m,
        sub { cos($_[0]) },
        3, cos(3),
        0, cos(0),
        2*$M_PI, cos(2*$M_PI)
    );
    my $status  = gsl_min_fminimizer_iterate($m);
    my $x_min   = gsl_min_fminimizer_x_minimum($m);
    my $x_lower = gsl_min_fminimizer_x_lower($m);
    my $x_upper = gsl_min_fminimizer_x_upper($m);
    my $f_min   = gsl_min_fminimizer_f_minimum($m);
    my $f_lower = gsl_min_fminimizer_f_lower($m);
    my $f_upper = gsl_min_fminimizer_f_upper($m);</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions in this module :</p>
<ul> <li>gsl_min_fminimizer_alloc($type)</li> <li>&quot;gsl_min_fminimizer_free&quot; <p>Don't call this function explicitly. It will be called automatically in DESTROY for fminimizer.</p> </li> <li>&quot;gsl_min_fminimizer_set &quot; <p>Don't apply this function twice to the same fminimizer. It will cause a memory leak. Instead of this you should create new fminimizer.</p> </li> <li>&quot;gsl_min_fminimizer_set_with_values&quot; <p>Don't apply this function twice to the same fminimizer. It will cause a memory leak. Instead of this you should create new fminimizer.</p> </li> <li>gsl_min_fminimizer_iterate($m)</li> <li>&quot;gsl_min_fminimizer_name &quot;</li> <li>gsl_min_fminimizer_x_minimum($m)</li> <li>gsl_min_fminimizer_x_lower($m) </li> <li>gsl_min_fminimizer_x_upper($m) </li> <li>gsl_min_fminimizer_f_minimum($m)</li> <li>gsl_min_fminimizer_f_lower($m) </li> <li>gsl_min_fminimizer_f_upper($m) </li> <li>gsl_min_fminimizer_minimum($m) </li> <li>gsl_min_test_interval($m) </li> <li>gsl_min_find_bracket($m) </li>
</ul>
<p>This module also includes the following constants :</p>
<ul> <li>$gsl_min_fminimizer_brent</li> <li>$gsl_min_fminimizer_goldensection</li>
</ul>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
