---
title: "trig(3)"
name: "trig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trig/"
description: "math::trig – Trigonometric anf hyperbolic functions"
---

<p>math::trig – Trigonometric anf hyperbolic functions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::trig 1.1</p><p>::math::trig::radian_reduced angle</p><p>::math::trig::degree_reduced angle</p><p>::math::trig::cosec angle</p><p>::math::trig::sec angle</p><p>::math::trig::cotan angle</p><p>::math::trig::acosec value</p><p>::math::trig::asec value</p><p>::math::trig::acotan value</p><p>::math::trig::cosech value</p><p>::math::trig::sech value</p><p>::math::trig::cotanh value</p><p>::math::trig::asinh value</p><p>::math::trig::acosh value</p><p>::math::trig::atanh value</p><p>::math::trig::acosech value</p><p>::math::trig::asech value</p><p>::math::trig::acotanh value</p><p>::math::trig::sind angle</p><p>::math::trig::cosd angle</p><p>::math::trig::tand angle</p><p>::math::trig::cosecd angle</p><p>::math::trig::secd angle</p><p>::math::trig::cotand angle</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <i>math::trig</i> package defines a set of trigonomic and hyperbolic functions and their inverses. In addition it defines versions of the trigonomic functions that take arguments in degrees instead of radians.</p>
<p>For easy use these functions may be imported into the <i>tcl::mathfunc</i> namespace, so that they can be used directly in the <i>expr</i> command.</p> <h2>FUNCTIONS</h2>
<p>The functions <i>radian_reduced</i> and <i>degree_reduced</i> return a reduced angle, in respectively radians and degrees, in the intervals [0, 2pi) and [0, 360):</p>
<dl> 
<dt><b>::math::trig::radian_reduced</b> <i>angle</i></dt> 
<dd>Return the equivalent angle in the interval [0, 2pi).</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in radians)</dd>
</dl> <dl> 
<dt><b>::math::trig::degree_reduced</b> <i>angle</i></dt> 
<dd>Return the equivalent angle in the interval [0, 360).</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <p>The following trigonomic functions are defined in addition to the ones defined in the <i>expr</i> command:</p>
<dl> 
<dt><b>::math::trig::cosec</b> <i>angle</i></dt> 
<dd>Calculate the cosecant of the angle (1/cos(angle))</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in radians)</dd>
</dl> <dl> 
<dt><b>::math::trig::sec</b> <i>angle</i></dt> 
<dd>Calculate the secant of the angle (1/sin(angle))</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in radians)</dd>
</dl> <dl> 
<dt><b>::math::trig::cotan</b> <i>angle</i></dt> 
<dd>Calculate the cotangent of the angle (1/tan(angle))</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in radians)</dd>
</dl> <p>For these functions also the inverses are defined:</p>
<dl> 
<dt><b>::math::trig::acosec</b> <i>value</i></dt> 
<dd>Calculate the arc cosecant of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::asec</b> <i>value</i></dt> 
<dd>Calculate the arc secant of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::acotan</b> <i>value</i></dt> 
<dd>Calculate the arc cotangent of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <p>The following hyperbolic and inverse hyperbolic functions are defined:</p>
<dl> 
<dt><b>::math::trig::cosech</b> <i>value</i></dt> 
<dd>Calculate the hyperbolic cosecant of the value (1/sinh(value))</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::sech</b> <i>value</i></dt> 
<dd>Calculate the hyperbolic secant of the value (1/cosh(value))</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::cotanh</b> <i>value</i></dt> 
<dd>Calculate the hyperbolic cotangent of the value (1/tanh(value))</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::asinh</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic sine of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::acosh</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic cosine of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::atanh</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic tangent of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::acosech</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic cosecant of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::asech</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic secant of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <dl> 
<dt><b>::math::trig::acotanh</b> <i>value</i></dt> 
<dd>Calculate the arc hyperbolic cotangent of the value</dd>
</dl> <dl> 
<dt>float <i>value</i></dt> 
<dd>Value of the argument</dd>
</dl> <p>The following versions of the common trigonometric functions and their inverses are defined:</p>
<dl> 
<dt><b>::math::trig::sind</b> <i>angle</i></dt> 
<dd>Calculate the sine of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <dl> 
<dt><b>::math::trig::cosd</b> <i>angle</i></dt> 
<dd>Calculate the cosine of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in radians)</dd>
</dl> <dl> 
<dt><b>::math::trig::tand</b> <i>angle</i></dt> 
<dd>Calculate the cotangent of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <dl> 
<dt><b>::math::trig::cosecd</b> <i>angle</i></dt> 
<dd>Calculate the cosecant of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <dl> 
<dt><b>::math::trig::secd</b> <i>angle</i></dt> 
<dd>Calculate the secant of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <dl> 
<dt><b>::math::trig::cotand</b> <i>angle</i></dt> 
<dd>Calculate the cotangent of the angle (in degrees)</dd>
</dl> <dl> 
<dt>float <i>angle</i></dt> 
<dd>Angle (in degrees)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: trig</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>math, trigonometry</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2018 Arjen Markus
</pre>
