---
title: "Math::Symbolic::MiscAlgebra(3)"
name: "math-symbolic-miscalgebra"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-miscalgebra/"
description: "Math::Symbolic::MiscAlgebra – Miscellaneous algebra routines like det()"
---

<p>Math::Symbolic::MiscAlgebra – Miscellaneous algebra routines like det()</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic qw/:all/;
  use Math::Symbolic::MiscAlgebra qw/:all/; # not loaded by Math::Symbolic
  
  @matrix = (['x*y', 'z*x', 'y*z'],['x', 'z', 'z'],['x', 'x', 'y']);
  $det = det @matrix;
  
  @vector = ('x', 'y', 'z');
  $solution = solve_linear(\@matrix, \@vector);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides several subroutines related to algebra such as computing the determinant of quadratic matrices, solving linear equation systems and computation of Bell Polynomials.</p>
<p>Please note that the code herein may or may not be refactored into the OO-interface of the Math::Symbolic module in the future.</p> <h3>EXPORT</h3>
<p>None by default.</p>
<p>You may choose to have any of the following routines exported to the calling namespace. ':all' tag exports all of the following:</p>

<pre>  det
  linear_solve
  bell_polynomial
</pre> <h2>SUBROUTINES</h2> <h3>det</h3>
<p><b>det()</b> computes the determinant of a matrix of Math::Symbolic trees (or strings that can be parsed as such). First argument must be a literal array: &quot;det @matrix&quot;, where @matrix is an n x n matrix.</p>
<p>Please note that calculating determinants of matrices using the straightforward Laplace algorithm is a slow (O(n!)) operation. This implementation cannot make use of the various optimizations resulting from the determinant properties since we are dealing with symbolic matrix elements. If you have a matrix of reals, it is strongly suggested that you use Math::MatrixReal or Math::Pari to get the determinant which can be calculated using LR decomposition much faster.</p>
<p>On a related note: Calculating the determinant of a 20x20 matrix would take over 77146 years if your Perl could do 1 million calculations per second. Given that we're talking about several method calls per calculation, that's much more than todays computers could do. On the other hand, if you'd be using this straightforward algorithm with numbers only and in C, you might be done in 26 years alright, so please go for the smarter route (better algorithm) instead if you have numbers only.</p> <h3>linear_solve</h3>
<p>Calculates the solutions x (vector) of a linear equation system of the form &quot;Ax = b&quot; with &quot;A&quot; being a matrix, &quot;b&quot; a vector and the solution &quot;x&quot; a vector. Due to implementation limitations, &quot;A&quot; must be a quadratic matrix and &quot;b&quot; must have a dimension that is equivalent to that of &quot;A&quot;. Furthermore, the determinant of &quot;A&quot; must be non-zero. The algorithm used is devised from Cramer's Rule and thus inefficient. The preferred algorithm for this task is Gaussian Elimination. If you have a matrix and a vector of real numbers, please consider using either Math::MatrixReal or Math::Pari instead.</p>
<p>First argument must be a reference to a matrix (array of arrays) of symbolic terms, second argument must be a reference to a vector (array) of symbolic terms. Strings will be automatically converted to Math::Symbolic trees. Returns a reference to the solution vector.</p> <h3>bell_polynomial</h3>
<p>This functions returns the nth Bell Polynomial. It uses memoization for speed increase.</p>
<p>First argument is the n. Second (optional) argument is the variable or variable name to use in the polynomial. Defaults to 'x'.</p>
<p>The Bell Polynomial is defined as follows:</p>

<pre>  phi_0  (x) = 1
  phi_n+1(x) = x * ( phi_n(x) + partial_derivative( phi_n(x), x ) )
</pre>
<p>Bell Polynomials are Exponential Polynimals with <b>phi_n</b>(1) = the nth bell number. Please refer to the <b>bell_number()</b> function in the Math::Symbolic::AuxFunctions module for a method of generating these numbers.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
