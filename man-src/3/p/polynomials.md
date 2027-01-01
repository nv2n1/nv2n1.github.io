---
title: "polynomials(3)"
name: "polynomials"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polynomials/"
description: "math::polynomials – Polynomial functions"
---

<p>math::polynomials – Polynomial functions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5?</p><p>package require math::polynomials ?1.0.2?</p><p>::math::polynomials::polynomial coeffs</p><p>::math::polynomials::polynCmd coeffs</p><p>::math::polynomials::evalPolyn polynomial x</p><p>::math::polynomials::addPolyn polyn1 polyn2</p><p>::math::polynomials::subPolyn polyn1 polyn2</p><p>::math::polynomials::multPolyn polyn1 polyn2</p><p>::math::polynomials::divPolyn polyn1 polyn2</p><p>::math::polynomials::remainderPolyn polyn1 polyn2</p><p>::math::polynomials::derivPolyn polyn</p><p>::math::polynomials::primitivePolyn polyn</p><p>::math::polynomials::degreePolyn polyn</p><p>::math::polynomials::coeffPolyn polyn index</p><p>::math::polynomials::allCoeffsPolyn polyn</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package deals with polynomial functions of one variable:</p>
<ul> <li>the basic arithmetic operations are extended to polynomials</li> <li>computing the derivatives and primitives of these functions</li> <li>evaluation through a general procedure or via specific procedures)</li>
</ul> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::polynomials::polynomial</b> <i>coeffs</i></dt> 
<dd>Return an (encoded) list that defines the polynomial. A polynomial</dd>
</dl> <pre>   f(x) = a + b.x + c.x**2 + d.x**3
</pre> <dl> 
 
<dd>can be defined via:</dd>
</dl> <pre>   set f [::math::polynomials::polynomial [list $a $b $c $d]
</pre> <dl> 
<dt>list <i>coeffs</i></dt> 
<dd>Coefficients of the polynomial (in ascending order)</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::polynCmd</b> <i>coeffs</i></dt> 
<dd>Create a new procedure that evaluates the polynomial. The name of the polynomial is automatically generated. Useful if you need to evualuate the polynomial many times, as the procedure consists of a single [expr] command.</dd>
</dl> <dl> 
<dt>list <i>coeffs</i></dt> 
<dd>Coefficients of the polynomial (in ascending order) or the polynomial definition returned by the <i>polynomial</i> command.</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::evalPolyn</b> <i>polynomial</i> <i>x</i></dt> 
<dd>Evaluate the polynomial at x.</dd>
</dl> <dl> 
<dt>list <i>polynomial</i></dt> 
<dd>The polynomial's definition (as returned by the polynomial command). order)</dd> 
<dt>float <i>x</i></dt> 
<dd>The coordinate at which to evaluate the polynomial</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::addPolyn</b> <i>polyn1</i> <i>polyn2</i></dt> 
<dd>Return a new polynomial which is the sum of the two others.</dd>
</dl> <dl> 
<dt>list <i>polyn1</i></dt> 
<dd>The first polynomial operand</dd> 
<dt>list <i>polyn2</i></dt> 
<dd>The second polynomial operand</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::subPolyn</b> <i>polyn1</i> <i>polyn2</i></dt> 
<dd>Return a new polynomial which is the difference of the two others.</dd>
</dl> <dl> 
<dt>list <i>polyn1</i></dt> 
<dd>The first polynomial operand</dd> 
<dt>list <i>polyn2</i></dt> 
<dd>The second polynomial operand</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::multPolyn</b> <i>polyn1</i> <i>polyn2</i></dt> 
<dd>Return a new polynomial which is the product of the two others. If one of the arguments is a scalar value, the other polynomial is simply scaled.</dd>
</dl> <dl> 
<dt>list <i>polyn1</i></dt> 
<dd>The first polynomial operand or a scalar</dd> 
<dt>list <i>polyn2</i></dt> 
<dd>The second polynomial operand or a scalar</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::divPolyn</b> <i>polyn1</i> <i>polyn2</i></dt> 
<dd>Divide the first polynomial by the second polynomial and return the result. The remainder is dropped</dd>
</dl> <dl> 
<dt>list <i>polyn1</i></dt> 
<dd>The first polynomial operand</dd> 
<dt>list <i>polyn2</i></dt> 
<dd>The second polynomial operand</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::remainderPolyn</b> <i>polyn1</i> <i>polyn2</i></dt> 
<dd>Divide the first polynomial by the second polynomial and return the remainder.</dd>
</dl> <dl> 
<dt>list <i>polyn1</i></dt> 
<dd>The first polynomial operand</dd> 
<dt>list <i>polyn2</i></dt> 
<dd>The second polynomial operand</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::derivPolyn</b> <i>polyn</i></dt> 
<dd>Differentiate the polynomial and return the result.</dd>
</dl> <dl> 
<dt>list <i>polyn</i></dt> 
<dd>The polynomial to be differentiated</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::primitivePolyn</b> <i>polyn</i></dt> 
<dd>Integrate the polynomial and return the result. The integration constant is set to zero.</dd>
</dl> <dl> 
<dt>list <i>polyn</i></dt> 
<dd>The polynomial to be integrated</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::degreePolyn</b> <i>polyn</i></dt> 
<dd>Return the degree of the polynomial.</dd>
</dl> <dl> 
<dt>list <i>polyn</i></dt> 
<dd>The polynomial to be examined</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::coeffPolyn</b> <i>polyn</i> <i>index</i></dt> 
<dd>Return the coefficient of the term of the index'th degree of the polynomial.</dd>
</dl> <dl> 
<dt>list <i>polyn</i></dt> 
<dd>The polynomial to be examined</dd> 
<dt>int <i>index</i></dt> 
<dd>The degree of the term</dd>
</dl> 
<dl> 
<dt><b>::math::polynomials::allCoeffsPolyn</b> <i>polyn</i></dt> 
<dd>Return the coefficients of the polynomial (in ascending order).</dd>
</dl> <dl> 
<dt>list <i>polyn</i></dt> 
<dd>The polynomial in question</dd>
</dl> <h2>REMARKS ON THE IMPLEMENTATION</h2>
<p>The implementation for evaluating the polynomials at some point uses Horn's rule, which guarantees numerical stability and a minimum of arithmetic operations. To recognise that a polynomial definition is indeed a correct definition, it consists of a list of two elements: the keyword &quot;POLYNOMIAL&quot; and the list of coefficients in descending order. The latter makes it easier to implement Horner's rule.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: polynomials</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>math, polynomial functions</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
