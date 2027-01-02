---
title: "Math::Symbolic::AuxFunctions(3)"
name: "math-symbolic-auxfunctions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-symbolic-auxfunctions/"
description: "Math::Symbolic::AuxFunctions – Auxiliary functions for Math::Symbolic hierarchy"
---

<p>Math::Symbolic::AuxFunctions – Auxiliary functions for Math::Symbolic hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Symbolic::AuxFunctions;
  
  Math::Symbolic::AuxFunctions::acos($x);
  # etc</code></pre><h2>DESCRIPTION</h2>
<p>This module contains implementations of some auxiliary functions that are used within the Math::Symbolic hierarchy of modules. In particular, this module holds all trigonometric functions used for numeric evaluation of trees by Math::Symbolic::Operator.</p> <h3>EXPORT</h3>
<p>None. On purpose. If I wished this module would pollute others' namespaces, I'd have put the functions right where they're used.</p> <h2>TRIGONOMETRIC FUNCTIONS</h2> <h3>tan</h3>
<p>Computes the tangent sin(x) / cos(x).</p> <h3>cot</h3>
<p>Computes the cotangent cos(x) / sin(x).</p> <h3>asin</h3>
<p>Computes the arc sine asin(z) = -i log(iz + sqrt(1-z*z)). Above formula is for complex numbers.</p> <h3>acos</h3>
<p>Computes the arc cosine acos(z) = -i log(z + sqrt(z*z-1)). Above formula is for complex numbers.</p> <h3>atan</h3>
<p>Computes the arc tangent atan(z) = i/2 log((i+z) / (i-z)). Above formula is for complex numbers.</p> <h3>acot</h3>
<p>Computes the arc cotangent ( atan( 1 / x ) ).</p> <h3>asinh</h3>
<p>Computes the arc hyperbolic sine asinh(z) = log(z + sqrt(z*z+1))</p> <h3>acosh</h3>
<p>Computes the arc hyperbolic cosine acosh(z) = log(z + sqrt(z*z-1)).</p> <h2>OTHER FUNCTIONS</h2> <h3>binomial_coeff</h3>
<p>Calculates the binomial coefficient n over k of its first two arguments (n, k).</p>
<p>Code taken from Orwant et al, &quot;Mastering Algorithms with Perl&quot;</p> <h3>bell_number</h3>
<p>The Bell numbers are defined as follows:</p>

<pre>  B_0   = 1
  B_n+1 = sum_k=0_to_n( B_k * binomial_coeff(n, k) )
</pre>
<p>This function uses memoization.</p> <h2>AUTHOR</h2>
<p>Please send feedback, bug reports, and support requests to the Math::Symbolic support mailing list: math-symbolic-support at lists dot sourceforge dot net. Please consider letting us know how you use Math::Symbolic. Thank you.</p>
<p>If you're interested in helping with the development or extending the module's functionality, please contact the developers' mailing list: math-symbolic-develop at lists dot sourceforge dot net.</p>
<p>List of contributors:</p>

<pre>  Steffen M�ller, symbolic-module at steffen-mueller dot net
  Stray Toaster, mwk at users dot sourceforge dot net
  Oliver Ebenh�h
</pre> <h2>SEE ALSO</h2>
<p>New versions of this module can be found on http://steffen-mueller.net or CPAN. The module development takes place on Sourceforge at http://sourceforge.net/projects/math-symbolic/</p>
<p>Math::Symbolic</p>
