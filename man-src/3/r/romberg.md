---
title: "romberg(3)"
name: "romberg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-romberg/"
description: "math::calculus::romberg – Romberg integration"
---

<p>math::calculus::romberg – Romberg integration</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::calculus 0.6</p><p>::math::calculus::romberg f a b ?-option value...?</p><p>::math::calculus::romberg_infinity f a b ?-option value...?</p><p>::math::calculus::romberg_sqrtSingLower f a b ?-option value...?</p><p>::math::calculus::romberg_sqrtSingUpper f a b ?-option value...?</p><p>::math::calculus::romberg_powerLawLower gamma f a b ?-option value...?</p><p>::math::calculus::romberg_powerLawUpper gamma f a b ?-option value...?</p><p>::math::calculus::romberg_expLower f a b ?-option value...?</p><p>::math::calculus::romberg_expUpper f a b ?-option value...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>romberg</b> procedures in the <b>math::calculus</b> package perform numerical integration of a function of one variable. They are intended to be of &quot;production quality&quot; in that they are robust, precise, and reasonably efficient in terms of the number of function evaluations.</p> <h2>PROCEDURES</h2>
<p>The following procedures are available for Romberg integration:</p>
<dl> 
<dt><b>::math::calculus::romberg</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates an analytic function over a given interval.</dd> 
<dt><b>::math::calculus::romberg_infinity</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates an analytic function over a half-infinite interval.</dd> 
<dt><b>::math::calculus::romberg_sqrtSingLower</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates a function that is expected to be analytic over an interval except for the presence of an inverse square root singularity at the lower limit.</dd> 
<dt><b>::math::calculus::romberg_sqrtSingUpper</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates a function that is expected to be analytic over an interval except for the presence of an inverse square root singularity at the upper limit.</dd> 
<dt><b>::math::calculus::romberg_powerLawLower</b> <i>gamma</i> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates a function that is expected to be analytic over an interval except for the presence of a power law singularity at the lower limit.</dd> 
<dt><b>::math::calculus::romberg_powerLawUpper</b> <i>gamma</i> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates a function that is expected to be analytic over an interval except for the presence of a power law singularity at the upper limit.</dd> 
<dt><b>::math::calculus::romberg_expLower</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates an exponentially growing function; the lower limit of the region of integration may be arbitrarily large and negative.</dd> 
<dt><b>::math::calculus::romberg_expUpper</b> <i>f</i> <i>a</i> <i>b</i> ?<i>-option value</i>...?</dt> 
<dd>Integrates an exponentially decaying function; the upper limit of the region of integration may be arbitrarily large.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>f</i></dt> 
<dd>Function to integrate. Must be expressed as a single Tcl command, to which will be appended a single argument, specifically, the abscissa at which the function is to be evaluated. The first word of the command will be processed with <b>namespace which</b> in the caller's scope prior to any evaluation. Given this processing, the command may local to the calling namespace rather than needing to be global.</dd> 
<dt><i>a</i></dt> 
<dd>Lower limit of the region of integration.</dd> 
<dt><i>b</i></dt> 
<dd>Upper limit of the region of integration. For the <b>romberg_sqrtSingLower</b>, <b>romberg_sqrtSingUpper</b>, <b>romberg_powerLawLower</b>, <b>romberg_powerLawUpper</b>, <b>romberg_expLower</b>, and <b>romberg_expUpper</b> procedures, the lower limit must be strictly less than the upper. For the other procedures, the limits may appear in either order.</dd> 
<dt><i>gamma</i></dt> 
<dd>Power to use for a power law singularity; see section <b>IMPROPER INTEGRALS</b> for details.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-abserror</b> <i>epsilon</i></dt> 
<dd>Requests that the integration machinery proceed at most until the estimated absolute error of the integral is less than <i>epsilon</i>. The error may be seriously over- or underestimated if the function (or any of its derivatives) contains singularities; see section <b>IMPROPER INTEGRALS</b> for details. Default is 1.0e-08.</dd> 
<dt><b>-relerror</b> <i>epsilon</i></dt> 
<dd>Requests that the integration machinery proceed at most until the estimated relative error of the integral is less than <i>epsilon</i>. The error may be seriously over- or underestimated if the function (or any of its derivatives) contains singularities; see section <b>IMPROPER INTEGRALS</b> for details. Default is 1.0e-06.</dd> 
<dt><b>-maxiter</b> <i>m</i></dt> 
<dd>Requests that integration terminate after at most <i>n</i> triplings of the number of evaluations performed. In other words, given <i>n</i> for <b>-maxiter</b>, the integration machinery will make at most 3**<i>n</i> evaluations of the function. Default is 14, corresponding to a limit approximately 4.8 million evaluations. (Well-behaved functions will seldom require more than a few hundred evaluations.)</dd> 
<dt><b>-degree</b> <i>d</i></dt> 
<dd>Requests that an extrapolating polynomial of degree <i>d</i> be used in Romberg integration; see section <b>DESCRIPTION</b> for details. Default is 4. Can be at most <i>m</i>-1.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>romberg</b> procedure performs Romberg integration using the modified midpoint rule. Romberg integration is an iterative process. At the first step, the function is evaluated at the midpoint of the region of integration, and the value is multiplied by the width of the interval for the coarsest possible estimate. At the second step, the interval is divided into three parts, and the function is evaluated at the midpoint of each part; the sum of the values is multiplied by three. At the third step, nine parts are used, at the fourth twenty-seven, and so on, tripling the number of subdivisions at each step.</p>
<p>Once the interval has been divided at least <i>d</i> times, a polynomial is fitted to the integrals estimated in the last <i>d</i>+1 divisions. The integrals are considered to be a function of the square of the width of the subintervals (any good numerical analysis text will discuss this process under &quot;Romberg integration&quot;). The polynomial is extrapolated to a step size of zero, computing a value for the integral and an estimate of the error.</p>
<p>This process will be well-behaved only if the function is analytic over the region of integration; there may be removable singularities at either end of the region provided that the limit of the function (and of all its derivatives) exists as the ends are approached. Thus, <b>romberg</b> may be used to integrate a function like f(x)=sin(x)/x over an interval beginning or ending at zero.</p>
<p>Note that <b>romberg</b> will either fail to converge or else return incorrect error estimates if the function, or any of its derivatives, has a singularity anywhere in the region of integration (except for the case mentioned above). Care must be used, therefore, in integrating a function like 1/(1-x**2) to avoid the places where the derivative is singular.</p> <h2>IMPROPER INTEGRALS</h2>
<p>Romberg integration is also useful for integrating functions over half-infinite intervals or functions that have singularities. The trick is to make a change of variable to eliminate the singularity, and to put the singularity at one end or the other of the region of integration. The <b>math::calculus</b> package supplies a number of <b>romberg</b> procedures to deal with the commoner cases.</p>
<dl> 
<dt><b>romberg_infinity</b></dt> 
<dd>Integrates a function over a half-infinite interval; either <i>a</i> or <i>b</i> may be infinite. <i>a</i> and <i>b</i> must be of the same sign; if you need to integrate across the axis, say, from a negative value to positive infinity, use <b>romberg</b> to integrate from the negative value to a small positive value, and then <b>romberg_infinity</b> to integrate from the positive value to positive infinity. The <b>romberg_infinity</b> procedure works by making the change of variable u=1/x, so that the integral from a to b of f(x) is evaluated as the integral from 1/a to 1/b of f(1/u)/u**2.</dd> 
<dt><b>romberg_powerLawLower</b> and <b>romberg_powerLawUpper</b></dt> 
<dd>Integrate a function that has an integrable power law singularity at either the lower or upper bound of the region of integration (or has a derivative with a power law singularity there). These procedures take a first parameter, <i>gamma</i>, which gives the power law. The function or its first derivative are presumed to diverge as (x-<i>a</i>)**(-<i>gamma</i>) or (<i>b</i>-x)**(-<i>gamma</i>). <i>gamma</i> must be greater than zero and less than 1. <p>These procedures are useful not only in integrating functions that go to infinity at one end of the region of integration, but also functions whose derivatives do not exist at the end of the region. For instance, integrating f(x)=pow(x,0.25) with the origin as one end of the region will result in the <b>romberg</b> procedure greatly underestimating the error in the integral. The problem can be fixed by observing that the first derivative of f(x), f'(x)=x**(-3/4)/4, goes to infinity at the origin. Integrating using <b>romberg_powerLawLower</b> with <i>gamma</i> set to 0.75 gives much more orderly convergence.</p> <p>These procedures operate by making the change of variable u=(x-a)**(1-gamma) (<b>romberg_powerLawLower</b>) or u=(b-x)**(1-gamma) (<b>romberg_powerLawUpper</b>).</p> <p>To summarize the meaning of gamma:</p> </dd>
</dl> <ul> <li>If f(x) ~ x**(-a) (0 &lt; a &lt; 1), use gamma = a</li> <li>If f'(x) ~ x**(-b) (0 &lt; b &lt; 1), use gamma = b</li>
</ul> <dl> 
<dt><b>romberg_sqrtSingLower</b> and <b>romberg_sqrtSingUpper</b></dt> 
<dd>These procedures behave identically to <b>romberg_powerLawLower</b> and <b>romberg_powerLawUpper</b> for the common case of <i>gamma</i>=0.5; that is, they integrate a function with an inverse square root singularity at one end of the interval. They have a simpler implementation involving square roots rather than arbitrary powers.</dd> 
<dt><b>romberg_expLower</b> and <b>romberg_expUpper</b></dt> 
<dd>These procedures are for integrating a function that grows or decreases exponentially over a half-infinite interval. <b>romberg_expLower</b> handles exponentially growing functions, and allows the lower limit of integration to be an arbitrarily large negative number. <b>romberg_expUpper</b> handles exponentially decaying functions and allows the upper limit of integration to be an arbitrary large positive number. The functions make the change of variable u=exp(-x) and u=exp(x) respectively.</dd>
</dl> <h2>OTHER CHANGES OF VARIABLE</h2>
<p>If you need an improper integral other than the ones listed here, a change of variable can be written in very few lines of Tcl. Because the Tcl coding that does it is somewhat arcane, we offer a worked example here.</p>
<p>Let's say that the function that we want to integrate is f(x)=exp(x)/sqrt(1-x*x) (not a very natural function, but a good example), and we want to integrate it over the interval (-1,1). The denominator falls to zero at both ends of the interval. We wish to make a change of variable from x to u so that dx/sqrt(1-x**2) maps to du. Choosing x=sin(u), we can find that dx=cos(u)*du, and sqrt(1-x**2)=cos(u). The integral from a to b of f(x) is the integral from asin(a) to asin(b) of f(sin(u))*cos(u).</p>
<p>We can make a function <b>g</b> that accepts an arbitrary function <b>f</b> and the parameter u, and computes this new integrand.</p> <pre>proc g { f u } {
    set x [expr { sin($u) }]
    set cmd $f; lappend cmd $x; set y [eval $cmd]
    return [expr { $y / cos($u) }]
}
</pre><p>Now integrating <b>f</b> from <i>a</i> to <i>b</i> is the same as integrating <b>g</b> from <i>asin(a)</i> to <i>asin(b)</i>. It's a little tricky to get <b>f</b> consistently evaluated in the caller's scope; the following procedure does it.</p><pre>proc romberg_sine { f a b args } {
    set f [lreplace $f 0 0 [uplevel 1 [list namespace which [lindex $f 0]]]]
    set f [list g $f]
    return [eval [linsert $args 0 romberg $f [expr { asin($a) }] [expr { asin($b) }]]]
}
</pre><p>This <b>romberg_sine</b> procedure will do any function with sqrt(1-x*x) in the denominator. Our sample function is f(x)=exp(x)/sqrt(1-x*x):</p><pre>proc f { x } {
    expr { exp($x) / sqrt( 1. - $x*$x ) }
}
</pre><p>Integrating it is a matter of applying <b>romberg_sine</b> as we would any of the other <b>romberg</b> procedures:</p><pre>foreach { value error } [romberg_sine f -1.0 1.0] break
puts [format &quot;integral is %.6g +/- %.6g&quot; $value $error]
integral is 3.97746 +/- 2.3557e-010
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: calculus</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>math::calculus, math::interpolate</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Kevin B. Kenny &lt;kennykb@acm.org&gt;. All rights reserved. Redistribution permitted under the terms of the Open Publication License &lt;http://www.opencontent.org/openpub/&gt;
</pre>
