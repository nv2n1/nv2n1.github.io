---
title: "Math::GSL::Roots(3)"
name: "math-gsl-roots"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-roots/"
description: "Math::GSL::Roots – Find roots of arbitrary 1-D functions"
---

<p>Math::GSL::Roots – Find roots of arbitrary 1-D functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Roots qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<ul> <li>gsl_root_fsolver_alloc($T) - <p>This function returns a pointer to a newly allocated instance of a solver of type $T. $T must be one of the constant included with this module. If there is insufficient memory to create the solver then the function returns a null pointer and the error handler is invoked with an error code of $GSL_ENOMEM.</p> </li> <li>gsl_root_fsolver_free($s) - <p>Don't call this function explicitly. It will be called automatically in DESTROY for fsolver.</p> </li> <li>&quot;gsl_root_fsolver_set($s, $fspec, $x_lower, $x_upper)&quot; - <p>This function initializes, or reinitializes, an existing solver $s to use the function described by $fspec and the initial search interval [$x_lower, $x_upper]. $fspec may either be</p> </li>
</ul> <ul> <li>a <i>coderef</i>, e.g.  <pre>  $fspec = sub { ... };
    </pre> <p>or</p>  <pre>  sub f { ... };
  $fspec = \&amp;f;
    </pre> </li> <li>an arrayref with elements [ <i>$coderef</i><i></i>, <i></i><i>$params</i><i></i> ]</li>
</ul> <p>The coderef is called as</p>

<pre>      &amp;$coderef( $x, $params );
</pre>
<p>and should return the function evaluated at &quot;$x, $params&quot;. For example, to find the root of a quadratic with run-time specified coefficients &quot;3, 2, 22&quot;,</p>

<pre>  $f = sub {
             my ( $x, $params ) = @_;
             return $params-&gt;[0] + $x * $params-&gt;[1] + $x**2 * $params-&gt;[2];
           };
  $fspec = [ $f, [ 3, 2, 22 ];
  gsl_root_fsolver_set( $s, $fspec, $x_lower, $x_upper );
</pre>
<p>If there are no extra parameters, set $fspec to the function to be evaluated:</p>

<pre>  $fspec = sub {
             my ( $x ) = shift;
             return  $x + $x**2;
           };
  gsl_root_fsolver_set( $s, $fspec, $x_lower, $x_upper );
</pre>
<p>Don't apply &quot;gsl_root_fsolver_set&quot; twice to the same fsolver. It will cause a memory leak. Instead of this you should create new fsolver.</p> <ul> <li>gsl_root_fsolver_iterate($s) - <p>This function performs a single iteration of the solver $s. If the iteration encounters an unexpected problem then an error code will be returned (the Math::GSL::Errno has to be included),</p> <p>$GSL_EBADFUNC - The iteration encountered a singular point where the function or its derivative evaluated to Inf or NaN.</p> <p>$GSL_EZERODIV - The derivative of the function vanished at the iteration point, preventing the algorithm from continuing without a division by zero.</p> </li> <li>gsl_root_fsolver_name($s) - <p>This function returns the name of the solver use within the $s solver.</p> </li> <li>gsl_root_fsolver_root($s) - <p>This function returns the current estimate of the root for the solver $s.</p> </li> <li>gsl_root_fsolver_x_lower($s) - <p>This function returns the current lower value of the bracketing interval for the solver $s.</p> </li> <li>gsl_root_fsolver_x_upper($s) - <p>This function returns the current lower value of the bracketing interval for the solver $s.</p> </li> <li>gsl_root_fdfsolver_alloc($T) - <p>This function returns a pointer to a newly allocated instance of a derivative-based solver of type $T. If there is insufficient memory to create the solver then the function returns a null pointer and the error handler is invoked with an error code of $GSL_ENOMEM.</p> </li> <li>&quot;gsl_root_fdfsolver_set($s, $fspec, $root)&quot; - <p>This function initializes, or reinitializes, an existing fdfsolver $s to use the function and its derivatives specified by $fspec and the initial guess &quot;$root.&quot;</p> <p>$fspec may either be:</p> </li>
</ul> <ul> <li>A hashref with elements &quot;f&quot;, &quot;df&quot;, &quot;fdf&quot;.</li> <li>An arrayref with elements &quot;[ $hashref, $params ]&quot; <p>where $hashref has elements &quot;f&quot;, &quot;df&quot;, &quot;fdf&quot;;</p> </li>
</ul> <p>The hashref elements are</p>
<ul> <li>&quot;f&quot; <p>A coderef returning the value of the function at a given &quot;x&quot;. It is called as &quot;&amp;$f($x, $params)&quot;.</p> </li> <li>&quot;df&quot; <p>A coderef returning the value of the derivative of the function with respect to &quot;x&quot;. It is called as &quot;&amp;$df($x, $params)&quot;.</p> </li> <li>&quot;fdf&quot; <p>A coderef returning the value of the function and its derivative with respect to &quot;x&quot;. It is called as &quot;&amp;$fdf($x, $params)&quot;.</p> </li>
</ul> <p>For example, to find the root of a quadratic with run-time specified coefficients &quot;3, 2, 22&quot;,</p>

<pre>  $fdf = {
      f =&gt; sub {
          my ( $x, $params ) = @_;
          return $params-&gt;[0] + $x * $params-&gt;[1] + $x**2 * $params-&gt;[2];
      },
      df =&gt; sub {
          my ( $x, $params ) = @_;
          $params-&gt;[1] + 2 * $x * $params-&gt;[2];
      },
      fdf =&gt; sub {
          my ( $x, $params ) = @_;
          return
            $params-&gt;[0] + $x * $params-&gt;[1] + $x**2 * $params-&gt;[2],
            $params-&gt;[1] + 2 * $x * $params-&gt;[2];
      },
  };
  $fspec = [ $fdf, [ 3, 2, 22 ];
  gsl_root_fdsolver_set( $s, $fspec );
</pre>
<p>If there are no extra parameters, set $fspec to $fdf:</p>

<pre>  $fdf = {
      f =&gt; sub {
          my $x = shift;
          return $x + $x**2;
      },
      df =&gt; sub {
          my $x = shift;
          1 + 2 * $x;
      },
      fdf =&gt; sub {
          my $x = shift;
          return
            $x + $x**2,
            1 + 2 * $x;
      },
  };
  gsl_root_fdfsolver_set( $s, $fdf );
</pre>
<p>Don't apply &quot;gsl_root_fdffsolver_set&quot; twice to the same fdfsolver. It will cause a memory leak. Instead of this you should create new fdfsolver.</p> <ul> <li>gsl_root_fdfsolver_iterate($s) - <p>This function performs a single iteration of the solver $s. If the iteration encounters an unexpected problem then an error code will be returned (the Math::GSL::Errno has to be included),</p> <p>$GSL_EBADFUNC - The iteration encountered a singular point where the function or its derivative evaluated to Inf or NaN. $GSL_EZERODIV - The derivative of the function vanished at the iteration point, preventing the algorithm from continuing without a division by zero.</p> </li> <li>gsl_root_fdfsolver_free($s) - <p>Don't call this function explicitly. It will be called automatically in DESTROY for fdfsolver.</p> </li> <li>gsl_root_fdfsolver_name($s) - <p>This function returns the name of the solver use within the $s solver.</p> </li> <li>gsl_root_fdfsolver_root($s) - <p>This function returns the current estimate of the root for the solver $s.</p> </li> <li>&quot;gsl_root_test_interval($x_lower, $x_upper, $epsabs, $epsrel)&quot; - <p>This function tests for the convergence of the interval [$x_lower, $x_upper] with absolute error epsabs and relative error $epsrel. The test returns $GSL_SUCCESS if the following condition is achieved,</p>  <pre>    |a - b| &lt; epsabs + epsrel min(|a|,|b|)
 when the interval x = [a,b] does not include the origin. If the interval
 includes the origin then \min(|a|,|b|) is replaced by zero (which is the
 minimum value of |x| over the interval). This ensures that the relative error
 is accurately estimated for roots close to the origin.  This condition on the
 interval also implies that any estimate of the root r in the interval
 satisfies the same condition with respect to the true root r^*,
    |r - r^*| &lt; epsabs + epsrel r^*
  assuming that the true root r^* is contained within the interval.
    </pre> </li> <li>&quot;gsl_root_test_residual($f, $epsabs)&quot; - <p>This function tests the residual value $f against the absolute error bound $epsabs. The test returns $GSL_SUCCESS if the following condition is achieved,</p>  <pre>    |$f| &lt; $epsabs
    </pre> <p>and returns $GSL_CONTINUE otherwise. This criterion is suitable for situations where the precise location of the root, x, is unimportant provided a value can be found where the residual, |f(x)|, is small enough.</p> </li> <li>&quot;gsl_root_test_delta($x1, $x0, $epsabs, $epsrel)&quot; - <p>This function tests for the convergence of the sequence ..., $x0, $x1 with absolute error $epsabs and relative error $epsrel. The test returns $GSL_SUCCESS if the following condition is achieved,</p>  <pre>    |x_1 - x_0| &lt; epsabs + epsrel |x_1|
    </pre> <p>and returns $GSL_CONTINUE otherwise.</p> </li>
</ul>
<p>This module also includes the following constants :</p>
<ul> <li>$gsl_root_fsolver_bisection - <p>The bisection algorithm is the simplest method of bracketing the roots of a function. It is the slowest algorithm provided by the library, with linear convergence. On each iteration, the interval is bisected and the value of the function at the midpoint is calculated. The sign of this value is used to determine which half of the interval does not contain a root. That half is discarded to give a new, smaller interval containing the root. This procedure can be continued indefinitely until the interval is sufficiently small. At any time the current estimate of the root is taken as the midpoint of the interval.</p> </li> <li>$gsl_root_fsolver_brent - <p>The Brent-Dekker method (referred to here as Brent's method) combines an interpolation strategy with the bisection algorithm. This produces a fast algorithm which is still robust. On each iteration Brent's method approximates the function using an interpolating curve. On the first iteration this is a linear interpolation of the two endpoints. For subsequent iterations the algorithm uses an inverse quadratic fit to the last three points, for higher accuracy. The intercept of the interpolating curve with the x-axis is taken as a guess for the root. If it lies within the bounds of the current interval then the interpolating point is accepted, and used to generate a smaller interval. If the interpolating point is not accepted then the algorithm falls back to an ordinary bisection step. The best estimate of the root is taken from the most recent interpolation or bisection.</p> </li> <li>$gsl_root_fsolver_falsepos - <p>The false position algorithm is a method of finding roots based on linear interpolation. Its convergence is linear, but it is usually faster than bisection. On each iteration a line is drawn between the endpoints (a,f(a)) and (b,f(b)) and the point where this line crosses the x-axis taken as a &quot;midpoint&quot;. The value of the function at this point is calculated and its sign is used to determine which side of the interval does not contain a root. That side is discarded to give a new, smaller interval containing the root. This procedure can be continued indefinitely until the interval is sufficiently small. The best estimate of the root is taken from the linear interpolation of the interval on the current iteration.</p> </li> <li>$gsl_root_fdfsolver_newton - <p>Newton's Method is the standard root-polishing algorithm. The algorithm begins with an initial guess for the location of the root. On each iteration, a line tangent to the function f is drawn at that position. The point where this line crosses the x-axis becomes the new guess. The iteration is defined by the following sequence, x_{i+1} = x_i - f(x_i)/f'(x_i) Newton's method converges quadratically for single roots, and linearly for multiple roots.</p> </li> <li>$gsl_root_fdfsolver_secant - <p>The secant method is a simplified version of Newton's method which does not require the computation of the derivative on every step. On its first iteration the algorithm begins with Newton's method, using the derivative to compute a first step,</p>  <pre>    x_1 = x_0 - f(x_0)/f'(x_0)
    </pre> <p>Subsequent iterations avoid the evaluation of the derivative by replacing it with a numerical estimate, the slope of the line through the previous two points,</p>  <pre>    x_{i+1} = x_i f(x_i) / f'_{est}
    </pre> <p>where</p>  <pre>    f'_{est} = (f(x_i) - f(x_{i-1})/(x_i - x_{i-1})
    </pre> <p>When the derivative does not change significantly in the vicinity of the root the secant method gives a useful saving. Asymptotically the secant method is faster than Newton's method whenever the cost of evaluating the derivative is more than 0.44 times the cost of evaluating the function itself. As with all methods of computing a numerical derivative the estimate can suffer from cancellation errors if the separation of the points becomes too small.</p> <p>On single roots, the method has a convergence of order (1 + \sqrt 5)/2 (approximately 1.62). It converges linearly for multiple roots.</p> </li> <li>$gsl_root_fdfsolver_steffenson - <p>The Steffenson Method provides the fastest convergence of all the routines. It combines the basic Newton algorithm with an Aitken “delta-squared” acceleration. If the Newton iterates are x_i then the acceleration procedure generates a new sequence R_i:</p>  <pre>    R_i = x_i - (x_{i+1} - x_i)^2 / (x_{i+2} - 2 x_{i+1} + x_{i})
    </pre> <p>which converges faster than the original sequence under reasonable conditions. The new sequence requires three terms before it can produce its first value so the method returns accelerated values on the second and subsequent iterations. On the first iteration it returns the ordinary Newton estimate. The Newton iterate is also returned if the denominator of the acceleration term ever becomes zero.</p> <p>As with all acceleration procedures this method can become unstable if the function is not well-behaved.</p> </li>
</ul>
<p>For more information about these functions, we refer you to the official GSL documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
