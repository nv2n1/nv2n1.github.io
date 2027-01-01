---
title: "rational_funcs(3)"
name: "rational_funcs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rational_funcs/"
description: "math::rationalfunctions – Polynomial functions"
---

<p>math::rationalfunctions – Polynomial functions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require math::rationalfunctions ?1.0.2?</p><p>::math::rationalfunctions::rationalFunction num den</p><p>::math::rationalfunctions::ratioCmd num den</p><p>::math::rationalfunctions::evalRatio rational x</p><p>::math::rationalfunctions::addRatio ratio1 ratio2</p><p>::math::rationalfunctions::subRatio ratio1 ratio2</p><p>::math::rationalfunctions::multRatio ratio1 ratio2</p><p>::math::rationalfunctions::divRatio ratio1 ratio2</p><p>::math::rationalfunctions::derivPolyn ratio</p><p>::math::rationalfunctions::coeffsNumerator ratio</p><p>::math::rationalfunctions::coeffsDenominator ratio</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package deals with rational functions of one variable:</p>
<ul> <li>the basic arithmetic operations are extended to rational functions</li> <li>computing the derivatives of these functions</li> <li>evaluation through a general procedure or via specific procedures)</li>
</ul> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::rationalfunctions::rationalFunction</b> <i>num</i> <i>den</i></dt> 
<dd>Return an (encoded) list that defines the rational function. A rational function</dd>
</dl> <pre>             1 + x^3
   f(x) = ------------
          1 + 2x + x^2
</pre> <dl> 
 
<dd>can be defined via:</dd>
</dl> <pre>   set f [::math::rationalfunctions::rationalFunction [list 1 0 0 1]  [list 1 2 1]]
</pre> <dl> 
<dt>list <i>num</i></dt> 
<dd>Coefficients of the numerator of the rational function (in ascending order)  </dd> 
<dt>list <i>den</i></dt> 
<dd>Coefficients of the denominator of the rational function (in ascending order)</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::ratioCmd</b> <i>num</i> <i>den</i></dt> 
<dd>Create a new procedure that evaluates the rational function. The name of the function is automatically generated. Useful if you need to evaluate the function many times, as the procedure consists of a single [expr] command.</dd>
</dl> <dl> 
<dt>list <i>num</i></dt> 
<dd>Coefficients of the numerator of the rational function (in ascending order)  </dd> 
<dt>list <i>den</i></dt> 
<dd>Coefficients of the denominator of the rational function (in ascending order)</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::evalRatio</b> <i>rational</i> <i>x</i></dt> 
<dd>Evaluate the rational function at x.</dd>
</dl> <dl> 
<dt>list <i>rational</i></dt> 
<dd>The rational function's definition (as returned by the rationalFunction command). order)</dd> 
<dt>float <i>x</i></dt> 
<dd>The coordinate at which to evaluate the function</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::addRatio</b> <i>ratio1</i> <i>ratio2</i></dt> 
<dd>Return a new rational function which is the sum of the two others.</dd>
</dl> <dl> 
<dt>list <i>ratio1</i></dt> 
<dd>The first rational function operand</dd> 
<dt>list <i>ratio2</i></dt> 
<dd>The second rational function operand</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::subRatio</b> <i>ratio1</i> <i>ratio2</i></dt> 
<dd>Return a new rational function which is the difference of the two others.</dd>
</dl> <dl> 
<dt>list <i>ratio1</i></dt> 
<dd>The first rational function operand</dd> 
<dt>list <i>ratio2</i></dt> 
<dd>The second rational function operand</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::multRatio</b> <i>ratio1</i> <i>ratio2</i></dt> 
<dd>Return a new rational function which is the product of the two others. If one of the arguments is a scalar value, the other rational function is simply scaled.</dd>
</dl> <dl> 
<dt>list <i>ratio1</i></dt> 
<dd>The first rational function operand or a scalar</dd> 
<dt>list <i>ratio2</i></dt> 
<dd>The second rational function operand or a scalar</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::divRatio</b> <i>ratio1</i> <i>ratio2</i></dt> 
<dd>Divide the first rational function by the second rational function and return the result. The remainder is dropped</dd>
</dl> <dl> 
<dt>list <i>ratio1</i></dt> 
<dd>The first rational function operand</dd> 
<dt>list <i>ratio2</i></dt> 
<dd>The second rational function operand</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::derivPolyn</b> <i>ratio</i></dt> 
<dd>Differentiate the rational function and return the result.</dd>
</dl> <dl> 
<dt>list <i>ratio</i></dt> 
<dd>The rational function to be differentiated</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::coeffsNumerator</b> <i>ratio</i></dt> 
<dd>Return the coefficients of the numerator of the rational function.</dd>
</dl> <dl> 
<dt>list <i>ratio</i></dt> 
<dd>The rational function to be examined</dd>
</dl> 
<dl> 
<dt><b>::math::rationalfunctions::coeffsDenominator</b> <i>ratio</i></dt> 
<dd>Return the coefficients of the denominator of the rational function.</dd>
</dl> <dl> 
<dt>list <i>ratio</i></dt> 
<dd>The rational function to be examined</dd>
</dl>  <h2>REMARKS ON THE IMPLEMENTATION</h2>
<p>The implementation of the rational functions relies on the math::polynomials package. For further remarks see the documentation on that package.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: rationalfunctions</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>math, rational functions</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
