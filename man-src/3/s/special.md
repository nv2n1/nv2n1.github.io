---
title: "special(3)"
name: "special"
section: "3"
letter: "s"
url: "/docs/linux/man/3-special/"
description: "math::special – Special mathematical functions"
---

<p>math::special – Special mathematical functions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require math::special ?0.5.3?</p><p>::math::special::eulerNumber index</p><p>::math::special::bernoulliNumber index</p><p>::math::special::Beta x y</p><p>::math::special::incBeta a b x</p><p>::math::special::regIncBeta a b x</p><p>::math::special::Gamma x</p><p>::math::special::digamma x</p><p>::math::special::erf x</p><p>::math::special::erfc x</p><p>::math::special::invnorm p</p><p>::math::special::J0 x</p><p>::math::special::J1 x</p><p>::math::special::Jn n x</p><p>::math::special::J1/2 x</p><p>::math::special::J-1/2 x</p><p>::math::special::I_n x</p><p>::math::special::cn u k</p><p>::math::special::dn u k</p><p>::math::special::sn u k</p><p>::math::special::elliptic_K k</p><p>::math::special::elliptic_E k</p><p>::math::special::exponential_Ei x</p><p>::math::special::exponential_En n x</p><p>::math::special::exponential_li x</p><p>::math::special::exponential_Ci x</p><p>::math::special::exponential_Si x</p><p>::math::special::exponential_Chi x</p><p>::math::special::exponential_Shi x</p><p>::math::special::fresnel_C x</p><p>::math::special::fresnel_S x</p><p>::math::special::sinc x</p><p>::math::special::legendre n</p><p>::math::special::chebyshev n</p><p>::math::special::laguerre alpha n</p><p>::math::special::hermite n</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements several so-called special functions, like the Gamma function, the Bessel functions and such.</p>
<p>Each function is implemented by a procedure that bears its name (well, in close approximation):</p>
<ul> <li>J0 for the zeroth-order Bessel function of the first kind</li> <li>J1 for the first-order Bessel function of the first kind</li> <li>Jn for the nth-order Bessel function of the first kind</li> <li>J1/2 for the half-order Bessel function of the first kind</li> <li>J-1/2 for the minus-half-order Bessel function of the first kind</li> <li>I_n for the modified Bessel function of the first kind of order n</li> <li>Gamma for the Gamma function, erf and erfc for the error function and the complementary error function</li> <li>fresnel_C and fresnel_S for the Fresnel integrals</li> <li>elliptic_K and elliptic_E (complete elliptic integrals)</li> <li>exponent_Ei and other functions related to the so-called exponential integrals</li> <li>legendre, hermite: some of the classical orthogonal polynomials.</li>
</ul> <h2>OVERVIEW</h2>
<p>In the following table several characteristics of the functions in this package are summarized: the domain for the argument, the values for the parameters and error bounds.</p> <pre>Family       | Function    | Domain x    | Parameter   | Error bound
-------------+-------------+-------------+-------------+--------------
Bessel       | J0, J1,     | all of R    | n = integer |   &lt; 1.0e-8
             | Jn          |             |             |  (|x|&lt;20, n&lt;20)
Bessel       | J1/2, J-1/2,|  x &gt; 0      | n = integer |   exact
Bessel       | I_n         | all of R    | n = integer |   &lt; 1.0e-6
             |             |             |             |
Elliptic     | cn          | 0 &lt;= x &lt;= 1 |     --      |   &lt; 1.0e-10
functions    | dn          | 0 &lt;= x &lt;= 1 |     --      |   &lt; 1.0e-10
             | sn          | 0 &lt;= x &lt;= 1 |     --      |   &lt; 1.0e-10
Elliptic     | K           | 0 &lt;= x &lt; 1  |     --      |   &lt; 1.0e-6
integrals    | E           | 0 &lt;= x &lt; 1  |     --      |   &lt; 1.0e-6
             |             |             |             |
Error        | erf         |             |     --      |
functions    | erfc        |             |             |
             |             |             |             |
Inverse      | invnorm     | 0 &lt; x &lt; 1   |     --      |   &lt; 1.2e-9
normal       |             |             |             |
distribution |             |             |             |
             |             |             |             |
Exponential  | Ei          |  x != 0     |     --      |   &lt; 1.0e-10 (relative)
integrals    | En          |  x &gt;  0     |     --      |   as Ei
             | li          |  x &gt; 0      |     --      |   as Ei
             | Chi         |  x &gt; 0      |     --      |   &lt; 1.0e-8
             | Shi         |  x &gt; 0      |     --      |   &lt; 1.0e-8
             | Ci          |  x &gt; 0      |     --      |   &lt; 2.0e-4
             | Si          |  x &gt; 0      |     --      |   &lt; 2.0e-4
             |             |             |             |
Fresnel      | C           |  all of R   |     --      |   &lt; 2.0e-3
integrals    | S           |  all of R   |     --      |   &lt; 2.0e-3
             |             |             |             |
general      | Beta        | (see Gamma) |     --      |   &lt; 1.0e-9
             | Gamma       |  x != 0,-1, |     --      |   &lt; 1.0e-9
             |             |  -2, ...    |             |
             | incBeta     |             |  a, b &gt; 0   |   &lt; 1.0e-9
             | regIncBeta  |             |  a, b &gt; 0   |   &lt; 1.0e-9
             | digamma     |  x != 0,-1  |             |   &lt; 1.0e-9
             |             |  -2, ...    |             |
             |             |             |             |
             | sinc        |  all of R   |     --      |   exact
             |             |             |             |
orthogonal   | Legendre    |  all of R   | n = 0,1,... |   exact
polynomials  | Chebyshev   |  all of R   | n = 0,1,... |   exact
             | Laguerre    |  all of R   | n = 0,1,... |   exact
             |             |             | alpha el. R |
             | Hermite     |  all of R   | n = 0,1,... |   exact
</pre><p><i>Note:</i> Some of the error bounds are estimated, as no &quot;formal&quot; bounds were available with the implemented approximation method, others hold for the auxiliary functions used for estimating the primary functions.</p><p>The following well-known functions are currently missing from the package:</p>
<ul> <li>Bessel functions of the second kind (Y_n, K_n)</li> <li>Bessel functions of arbitrary order (and hence the Airy functions)</li> <li>Chebyshev polynomials of the second kind (U_n)</li> <li>The incomplete gamma function</li>
</ul> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::special::eulerNumber</b> <i>index</i></dt> 
<dd>Return the index'th Euler number (note: these are integer values). As the size of these numbers grows very fast, only a limited number are available.</dd>
</dl> <dl> 
<dt>int <i>index</i></dt> 
<dd>Index of the number to be returned (should be between 0 and 54)</dd>
</dl> 
<dl> 
<dt><b>::math::special::bernoulliNumber</b> <i>index</i></dt> 
<dd>Return the index'th Bernoulli number. As the size of the numbers grows very fast, only a limited number are available.</dd>
</dl> <dl> 
<dt>int <i>index</i></dt> 
<dd>Index of the number to be returned (should be between 0 and 52)</dd>
</dl> 
<dl> 
<dt><b>::math::special::Beta</b> <i>x</i> <i>y</i></dt> 
<dd>Compute the Beta function for arguments &quot;x&quot; and &quot;y&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>First argument for the Beta function</dd> 
<dt>float <i>y</i></dt> 
<dd>Second argument for the Beta function</dd>
</dl> 
<dl> 
<dt><b>::math::special::incBeta</b> <i>a</i> <i>b</i> <i>x</i></dt> 
<dd>Compute the incomplete Beta function for argument &quot;x&quot; with parameters &quot;a&quot; and &quot;b&quot;</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>First parameter for the incomplete Beta function, a &gt; 0</dd> 
<dt>float <i>b</i></dt> 
<dd>Second parameter for the incomplete Beta function, b &gt; 0</dd> 
<dt>float <i>x</i></dt> 
<dd>Argument for the incomplete Beta function</dd>
</dl> 
<dl> 
<dt><b>::math::special::regIncBeta</b> <i>a</i> <i>b</i> <i>x</i></dt> 
<dd>Compute the regularized incomplete Beta function for argument &quot;x&quot; with parameters &quot;a&quot; and &quot;b&quot;</dd>
</dl> <dl> 
<dt>float <i>a</i></dt> 
<dd>First parameter for the incomplete Beta function, a &gt; 0</dd> 
<dt>float <i>b</i></dt> 
<dd>Second parameter for the incomplete Beta function, b &gt; 0</dd> 
<dt>float <i>x</i></dt> 
<dd>Argument for the regularized incomplete Beta function</dd>
</dl> 
<dl> 
<dt><b>::math::special::Gamma</b> <i>x</i></dt> 
<dd>Compute the Gamma function for argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Gamma function</dd>
</dl> 
<dl> 
<dt><b>::math::special::digamma</b> <i>x</i></dt> 
<dd>Compute the digamma function (psi) for argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the digamma function</dd>
</dl> 
<dl> 
<dt><b>::math::special::erf</b> <i>x</i></dt> 
<dd>Compute the error function for argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the error function</dd>
</dl> 
<dl> 
<dt><b>::math::special::erfc</b> <i>x</i></dt> 
<dd>Compute the complementary error function for argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the complementary error function</dd>
</dl> 
<dl> 
<dt><b>::math::special::invnorm</b> <i>p</i></dt> 
<dd>Compute the inverse of the normal distribution function for argument &quot;p&quot;</dd>
</dl> <dl> 
<dt>float <i>p</i></dt> 
<dd>Argument for the inverse normal distribution function (p must be greater than 0 and lower than 1)</dd>
</dl> 
<dl> 
<dt><b>::math::special::J0</b> <i>x</i></dt> 
<dd>Compute the zeroth-order Bessel function of the first kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Bessel function</dd>
</dl> <dl> 
<dt><b>::math::special::J1</b> <i>x</i></dt> 
<dd>Compute the first-order Bessel function of the first kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Bessel function</dd>
</dl> <dl> 
<dt><b>::math::special::Jn</b> <i>n</i> <i>x</i></dt> 
<dd>Compute the nth-order Bessel function of the first kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>integer <i>n</i></dt> 
<dd>Order of the Bessel function</dd> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Bessel function</dd>
</dl> <dl> 
<dt><b>::math::special::J1/2</b> <i>x</i></dt> 
<dd>Compute the half-order Bessel function of the first kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Bessel function</dd>
</dl> <dl> 
<dt><b>::math::special::J-1/2</b> <i>x</i></dt> 
<dd>Compute the minus-half-order Bessel function of the first kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the Bessel function</dd>
</dl> <dl> 
<dt><b>::math::special::I_n</b> <i>x</i></dt> 
<dd>Compute the modified Bessel function of the first kind of order n for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>int <i>x</i></dt> 
<dd>Positive integer order of the function</dd> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::cn</b> <i>u</i> <i>k</i></dt> 
<dd>Compute the elliptic function <i>cn</i> for the argument &quot;u&quot; and parameter &quot;k&quot;.</dd>
</dl> <dl> 
<dt>float <i>u</i></dt> 
<dd>Argument for the function</dd> 
<dt>float <i>k</i></dt> 
<dd>Parameter</dd>
</dl> <dl> 
<dt><b>::math::special::dn</b> <i>u</i> <i>k</i></dt> 
<dd>Compute the elliptic function <i>dn</i> for the argument &quot;u&quot; and parameter &quot;k&quot;.</dd>
</dl> <dl> 
<dt>float <i>u</i></dt> 
<dd>Argument for the function</dd> 
<dt>float <i>k</i></dt> 
<dd>Parameter</dd>
</dl> <dl> 
<dt><b>::math::special::sn</b> <i>u</i> <i>k</i></dt> 
<dd>Compute the elliptic function <i>sn</i> for the argument &quot;u&quot; and parameter &quot;k&quot;.</dd>
</dl> <dl> 
<dt>float <i>u</i></dt> 
<dd>Argument for the function</dd> 
<dt>float <i>k</i></dt> 
<dd>Parameter</dd>
</dl> <dl> 
<dt><b>::math::special::elliptic_K</b> <i>k</i></dt> 
<dd>Compute the complete elliptic integral of the first kind for the argument &quot;k&quot;</dd>
</dl> <dl> 
<dt>float <i>k</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::elliptic_E</b> <i>k</i></dt> 
<dd>Compute the complete elliptic integral of the second kind for the argument &quot;k&quot;</dd>
</dl> <dl> 
<dt>float <i>k</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_Ei</b> <i>x</i></dt> 
<dd>Compute the exponential integral of the second kind for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x != 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_En</b> <i>n</i> <i>x</i></dt> 
<dd>Compute the exponential integral of the first kind for the argument &quot;x&quot; and order n</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Order of the integral (n &gt;= 0)</dd> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt;= 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_li</b> <i>x</i></dt> 
<dd>Compute the logarithmic integral for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt; 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_Ci</b> <i>x</i></dt> 
<dd>Compute the cosine integral for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt; 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_Si</b> <i>x</i></dt> 
<dd>Compute the sine integral for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt; 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_Chi</b> <i>x</i></dt> 
<dd>Compute the hyperbolic cosine integral for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt; 0)</dd>
</dl> <dl> 
<dt><b>::math::special::exponential_Shi</b> <i>x</i></dt> 
<dd>Compute the hyperbolic sine integral for the argument &quot;x&quot;</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function (x &gt; 0)</dd>
</dl> <dl> 
<dt><b>::math::special::fresnel_C</b> <i>x</i></dt> 
<dd>Compute the Fresnel cosine integral for real argument x</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::fresnel_S</b> <i>x</i></dt> 
<dd>Compute the Fresnel sine integral for real argument x</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::sinc</b> <i>x</i></dt> 
<dd>Compute the sinc function for real argument x</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>Argument for the function</dd>
</dl> <dl> 
<dt><b>::math::special::legendre</b> <i>n</i></dt> 
<dd>Return the Legendre polynomial of degree n (see <b>THE ORTHOGONAL POLYNOMIALS</b>)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Degree of the polynomial</dd>
</dl> 
<dl> 
<dt><b>::math::special::chebyshev</b> <i>n</i></dt> 
<dd>Return the Chebyshev polynomial of degree n (of the first kind)</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Degree of the polynomial</dd>
</dl> 
<dl> 
<dt><b>::math::special::laguerre</b> <i>alpha</i> <i>n</i></dt> 
<dd>Return the Laguerre polynomial of degree n with parameter alpha</dd>
</dl> <dl> 
<dt>float <i>alpha</i></dt> 
<dd>Parameter of the Laguerre polynomial</dd> 
<dt>int <i>n</i></dt> 
<dd>Degree of the polynomial</dd>
</dl> 
<dl> 
<dt><b>::math::special::hermite</b> <i>n</i></dt> 
<dd>Return the Hermite polynomial of degree n</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Degree of the polynomial</dd>
</dl>  <h2>THE ORTHOGONAL POLYNOMIALS</h2>
<p>For dealing with the classical families of orthogonal polynomials, the package relies on the <i>math::polynomials</i> package. To evaluate the polynomial at some coordinate, use the <i>evalPolyn</i> command:</p> <pre>   set leg2 [::math::special::legendre 2]
   puts &quot;Value at x=$x: [::math::polynomials::evalPolyn $leg2 $x]&quot;
</pre> <p>The return value from the <i>legendre</i> and other commands is actually the definition of the corresponding polynomial as used in that package.</p> <h2>REMARKS ON THE IMPLEMENTATION</h2>
<p>It should be noted, that the actual implementation of J0 and J1 depends on straightforward Gaussian quadrature formulas. The (absolute) accuracy of the results is of the order 1.0e-4 or better. The main reason to implement them like that was that it was fast to do (the formulas are simple) and the computations are fast too.</p>
<p>The implementation of J1/2 does not suffer from this: this function can be expressed exactly in terms of elementary functions.</p>
<p>The functions J0 and J1 are the ones you will encounter most frequently in practice.</p>
<p>The computation of I_n is based on Miller's algorithm for computing the minimal function from recurrence relations.</p>
<p>The computation of the Gamma and Beta functions relies on the combinatorics package, whereas that of the error functions relies on the statistics package.</p>
<p>The computation of the complete elliptic integrals uses the AGM algorithm.</p>
<p>Much information about these functions can be found in:</p>
<p>Abramowitz and Stegun: <i>Handbook of Mathematical Functions</i> (Dover, ISBN 486-61272-4)</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: special</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Bessel functions, error function, math, special functions</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
