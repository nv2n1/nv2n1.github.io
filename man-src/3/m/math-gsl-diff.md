---
title: "Math::GSL::Diff(3)"
name: "math-gsl-diff"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-diff/"
description: "Math::GSL::Diff – Numerical differentiation routines"
---

<p>Math::GSL::Diff – Numerical differentiation routines</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Diff qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>&quot;gsl_diff_central&quot;</dt> 
<dd>This function computes the numerical derivative of the function f at the point x using an adaptive central difference algorithm. The result is an array where the first position is an error code (0 for success), the second is derivative value, and the third is an estimate of its absolute error.  <pre>   my ($success, $result, $error) =
         gsl_diff_central(sub { return $_[0] ** 1.5 }, 2.0);
    </pre> </dd> 
<dt>&quot;gsl_diff_backward&quot;</dt> 
<dd>This function computes the numerical derivative of the function f at the point x using an adaptive forward difference algorithm. Its usage is similar to &quot;gsl_diff_central&quot;.  <pre>   my ($success, $result, $error) =
          gsl_diff_backward(sub { return $_[0] ** 1.5 }, 0.0);
    </pre> </dd> 
<dt>&quot;gsl_diff_forward&quot;</dt> 
<dd>This function computes the numerical derivative of the function f at the point x using an adaptive backward difference algorithm. Its usage is similar to &quot;gsl_diff_central&quot;.  <pre>   my ($success, $result, $error) =
          gsl_diff_forward(sub { return $_[0] ** 1.5 }, 1.0);
    </pre> </dd>
</dl>  <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
