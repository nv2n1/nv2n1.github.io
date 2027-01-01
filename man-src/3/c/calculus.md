---
title: "calculus(3)"
name: "calculus"
section: "3"
letter: "c"
url: "/docs/linux/man/3-calculus/"
description: "math::calculus – Integration and ordinary differential equations"
---

<p>math::calculus – Integration and ordinary differential equations</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::calculus 1.1</p><p>::math::calculus::integral begin end nosteps func</p><p>::math::calculus::integralExpr begin end nosteps expression</p><p>::math::calculus::integral2D xinterval yinterval func</p><p>::math::calculus::integral2D_accurate xinterval yinterval func</p><p>::math::calculus::integral3D xinterval yinterval zinterval func</p><p>::math::calculus::integral3D_accurate xinterval yinterval zinterval func</p><p>::math::calculus::qk15 xstart xend func nosteps</p><p>::math::calculus::qk15_detailed xstart xend func nosteps</p><p>::math::calculus::eulerStep t tstep xvec func</p><p>::math::calculus::heunStep t tstep xvec func</p><p>::math::calculus::rungeKuttaStep t tstep xvec func</p><p>::math::calculus::boundaryValueSecondOrder coeff_func force_func leftbnd rightbnd nostep</p><p>::math::calculus::solveTriDiagonal acoeff bcoeff ccoeff dvalue</p><p>::math::calculus::newtonRaphson func deriv initval</p><p>::math::calculus::newtonRaphsonParameters maxiter tolerance</p><p>::math::calculus::regula_falsi f xb xe eps</p><p>::math::calculus::root_bisection f xb xe eps</p><p>::math::calculus::root_secant f xb xe eps</p><p>::math::calculus::root_brent f xb xe eps</p><p>::math::calculus::root_chandrupatla f xb xe eps</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements several simple mathematical algorithms:</p>
<ul> <li>The integration of a function over an interval</li> <li>The numerical integration of a system of ordinary differential equations.</li> <li>Estimating the root(s) of an equation of one variable.</li>
</ul>
<p>The package is fully implemented in Tcl. No particular attention has been paid to the accuracy of the calculations. Instead, well-known algorithms have been used in a straightforward manner.</p>
<p>This document describes the procedures and explains their usage.</p> <h2>PROCEDURES</h2>
<p>This package defines the following public procedures:</p>
<dl> 
<dt><b>::math::calculus::integral</b> <i>begin</i> <i>end</i> <i>nosteps</i> <i>func</i></dt> 
<dd>Determine the integral of the given function using the Simpson rule. The interval for the integration is [<i>begin</i>, <i>end</i>]. The remaining arguments are:</dd>
</dl> <dl> 
<dt><i>nosteps</i></dt> 
<dd>Number of steps in which the interval is divided.</dd> 
<dt><i>func</i></dt> 
<dd>Function to be integrated. It should take one single argument.</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::integralExpr</b> <i>begin</i> <i>end</i> <i>nosteps</i> <i>expression</i></dt> 
<dd>Similar to the previous proc, this one determines the integral of the given <i>expression</i> using the Simpson rule. The interval for the integration is [<i>begin</i>, <i>end</i>]. The remaining arguments are:</dd>
</dl> <dl> 
<dt><i>nosteps</i></dt> 
<dd>Number of steps in which the interval is divided.</dd> 
<dt><i>expression</i></dt> 
<dd>Expression to be integrated. It should use the variable &quot;x&quot; as the only variable (the &quot;integrate&quot;)</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::integral2D</b> <i>xinterval</i> <i>yinterval</i> <i>func</i></dt> 
 
<dt><b>::math::calculus::integral2D_accurate</b> <i>xinterval</i> <i>yinterval</i> <i>func</i></dt> 
<dd>The commands <b>integral2D</b> and <b>integral2D_accurate</b> calculate the integral of a function of two variables over the rectangle given by the first two arguments, each a list of three items, the start and stop interval for the variable and the number of steps. <p>The command <b>integral2D</b> evaluates the function at the centre of each rectangle, whereas the command <b>integral2D_accurate</b> uses a four-point quadrature formula. This results in an exact integration of polynomials of third degree or less.</p> <p>The function must take two arguments and return the function value.</p> </dd> 
<dt><b>::math::calculus::integral3D</b> <i>xinterval</i> <i>yinterval</i> <i>zinterval</i> <i>func</i></dt> 
 
<dt><b>::math::calculus::integral3D_accurate</b> <i>xinterval</i> <i>yinterval</i> <i>zinterval</i> <i>func</i></dt> 
<dd>The commands <b>integral3D</b> and <b>integral3D_accurate</b> are the three-dimensional equivalent of <b>integral2D</b> and <b>integral3D_accurate</b>. The function <i>func</i> takes three arguments and is integrated over the block in 3D space given by three intervals.</dd> 
<dt><b>::math::calculus::qk15</b> <i>xstart</i> <i>xend</i> <i>func</i> <i>nosteps</i></dt> 
<dd>Determine the integral of the given function using the Gauss-Kronrod 15 points quadrature rule. The returned value is the estimate of the integral over the interval [<i>xstart</i>, <i>xend</i>]. The remaining arguments are:</dd>
</dl> <dl> 
<dt><i>func</i></dt> 
<dd>Function to be integrated. It should take one single argument.</dd> 
<dt>?nosteps?</dt> 
<dd>Number of steps in which the interval is divided. Defaults to 1.</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::qk15_detailed</b> <i>xstart</i> <i>xend</i> <i>func</i> <i>nosteps</i></dt> 
<dd>Determine the integral of the given function using the Gauss-Kronrod 15 points quadrature rule. The interval for the integration is [<i>xstart</i>, <i>xend</i>]. The procedure returns a list of four values:</dd>
</dl> <ul> <li>The estimate of the integral over the specified interval (I).</li> <li>An estimate of the absolute error in I.</li> <li>The estimate of the integral of the absolute value of the function over the interval.</li> <li>The estimate of the integral of the absolute value of the function minus its mean over the interval.</li>
</ul> <dl> 
 
<dd>The remaining arguments are:</dd>
</dl> <dl> 
<dt><i>func</i></dt> 
<dd>Function to be integrated. It should take one single argument.</dd> 
<dt>?nosteps?</dt> 
<dd>Number of steps in which the interval is divided. Defaults to 1.</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::eulerStep</b> <i>t</i> <i>tstep</i> <i>xvec</i> <i>func</i></dt> 
<dd>Set a single step in the numerical integration of a system of differential equations. The method used is Euler's.</dd>
</dl> <dl> 
<dt><i>t</i></dt> 
<dd>Value of the independent variable (typically time) at the beginning of the step.</dd> 
<dt><i>tstep</i></dt> 
<dd>Step size for the independent variable.</dd> 
<dt><i>xvec</i></dt> 
<dd>List (vector) of dependent values</dd> 
<dt><i>func</i></dt> 
<dd>Function of t and the dependent values, returning a list of the derivatives of the dependent values. (The lengths of xvec and the return value of &quot;func&quot; must match).</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::heunStep</b> <i>t</i> <i>tstep</i> <i>xvec</i> <i>func</i></dt> 
<dd>Set a single step in the numerical integration of a system of differential equations. The method used is Heun's.</dd>
</dl> <dl> 
<dt><i>t</i></dt> 
<dd>Value of the independent variable (typically time) at the beginning of the step.</dd> 
<dt><i>tstep</i></dt> 
<dd>Step size for the independent variable.</dd> 
<dt><i>xvec</i></dt> 
<dd>List (vector) of dependent values</dd> 
<dt><i>func</i></dt> 
<dd>Function of t and the dependent values, returning a list of the derivatives of the dependent values. (The lengths of xvec and the return value of &quot;func&quot; must match).</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::rungeKuttaStep</b> <i>t</i> <i>tstep</i> <i>xvec</i> <i>func</i></dt> 
<dd>Set a single step in the numerical integration of a system of differential equations. The method used is Runge-Kutta 4th order.</dd>
</dl> <dl> 
<dt><i>t</i></dt> 
<dd>Value of the independent variable (typically time) at the beginning of the step.</dd> 
<dt><i>tstep</i></dt> 
<dd>Step size for the independent variable.</dd> 
<dt><i>xvec</i></dt> 
<dd>List (vector) of dependent values</dd> 
<dt><i>func</i></dt> 
<dd>Function of t and the dependent values, returning a list of the derivatives of the dependent values. (The lengths of xvec and the return value of &quot;func&quot; must match).</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::boundaryValueSecondOrder</b> <i>coeff_func</i> <i>force_func</i> <i>leftbnd</i> <i>rightbnd</i> <i>nostep</i></dt> 
<dd>Solve a second order linear differential equation with boundary values at two sides. The equation has to be of the form (the &quot;conservative&quot; form):</dd>
</dl> <pre>         d      dy     d
         -- A(x)--  +  -- B(x)y + C(x)y  =  D(x)
         dx     dx     dx
</pre> <dl> 
 
<dd>Ordinarily, such an equation would be written as:</dd>
</dl> <pre>             d2y        dy
         a(x)---  + b(x)-- + c(x) y  =  D(x)
             dx2        dx
</pre> <dl> 
 
<dd>The first form is easier to discretise (by integrating over a finite volume) than the second form. The relation between the two forms is fairly straightforward:</dd>
</dl> <pre>         A(x)  =  a(x)
         B(x)  =  b(x) - a'(x)
         C(x)  =  c(x) - B'(x)  =  c(x) - b'(x) + a''(x)
</pre> <dl> 
 
<dd>Because of the differentiation, however, it is much easier to ask the user to provide the functions A, B and C directly.</dd>
</dl> <dl> 
<dt><i>coeff_func</i></dt> 
<dd>Procedure returning the three coefficients (A, B, C) of the equation, taking as its one argument the x-coordinate.</dd> 
<dt><i>force_func</i></dt> 
<dd>Procedure returning the right-hand side (D) as a function of the x-coordinate.</dd> 
<dt><i>leftbnd</i></dt> 
<dd>A list of two values: the x-coordinate of the left boundary and the value at that boundary.</dd> 
<dt><i>rightbnd</i></dt> 
<dd>A list of two values: the x-coordinate of the right boundary and the value at that boundary.</dd> 
<dt><i>nostep</i></dt> 
<dd>Number of steps by which to discretise the interval. The procedure returns a list of x-coordinates and the approximated values of the solution.</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::solveTriDiagonal</b> <i>acoeff</i> <i>bcoeff</i> <i>ccoeff</i> <i>dvalue</i></dt> 
<dd>Solve a system of linear equations Ax = b with A a tridiagonal matrix. Returns the solution as a list.</dd>
</dl> <dl> 
<dt><i>acoeff</i></dt> 
<dd>List of values on the lower diagonal</dd> 
<dt><i>bcoeff</i></dt> 
<dd>List of values on the main diagonal</dd> 
<dt><i>ccoeff</i></dt> 
<dd>List of values on the upper diagonal</dd> 
<dt><i>dvalue</i></dt> 
<dd>List of values on the righthand-side</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::newtonRaphson</b> <i>func</i> <i>deriv</i> <i>initval</i></dt> 
<dd>Determine the root of an equation given by</dd>
</dl> <pre>    func(x) = 0
</pre> <dl> 
 
<dd>using the method of Newton-Raphson. The procedure takes the following arguments:</dd>
</dl> <dl> 
<dt><i>func</i></dt> 
<dd>Procedure that returns the value the function at x</dd> 
<dt><i>deriv</i></dt> 
<dd>Procedure that returns the derivative of the function at x</dd> 
<dt><i>initval</i></dt> 
<dd>Initial value for x</dd>
</dl> 
<dl> 
<dt><b>::math::calculus::newtonRaphsonParameters</b> <i>maxiter</i> <i>tolerance</i></dt> 
<dd>Set the numerical parameters for the Newton-Raphson method:</dd>
</dl> <dl> 
<dt><i>maxiter</i></dt> 
<dd>Maximum number of iteration steps (defaults to 20)</dd> 
<dt><i>tolerance</i></dt> 
<dd>Relative precision (defaults to 0.001)</dd>
</dl> <dl> 
<dt><b>::math::calculus::regula_falsi</b> <i>f</i> <i>xb</i> <i>xe</i> <i>eps</i></dt> 
<dd>Return an estimate of the zero or one of the zeros of the function contained in the interval [xb,xe]. The error in this estimate is of the order of eps*abs(xe-xb), the actual error may be slightly larger. <p>The method used is the so-called <i>regula falsi</i> or <i>false position</i> method. It is a straightforward implementation. The method is robust, but requires that the interval brackets a zero or at least an uneven number of zeros, so that the value of the function at the start has a different sign than the value at the end.</p> <p>In contrast to Newton-Raphson there is no need for the computation of the function's derivative.</p> </dd>
</dl> <dl> 
<dt>command <i>f</i></dt> 
<dd>Name of the command that evaluates the function for which the zero is to be returned</dd> 
<dt>float <i>xb</i></dt> 
<dd>Start of the interval in which the zero is supposed to lie</dd> 
<dt>float <i>xe</i></dt> 
<dd>End of the interval</dd> 
<dt>float <i>eps</i></dt> 
<dd>Relative allowed error (defaults to 1.0e-4)</dd>
</dl> <dl> 
<dt><b>::math::calculus::root_bisection</b> <i>f</i> <i>xb</i> <i>xe</i> <i>eps</i></dt> 
<dd>Return an estimate of the zero or one of the zeros of the function contained in the interval [xb,xe]. The error in this estimate is of the order of eps*abs(xe-xb), the actual error may be slightly larger. <p>The method used is the so-called <i>bisection</i>. For properties: see the <i>regula falsi</i> procedure.</p> </dd>
</dl> <dl> 
<dt>command <i>f</i></dt> 
<dd>Name of the command that evaluates the function for which the zero is to be returned</dd> 
<dt>float <i>xb</i></dt> 
<dd>Start of the interval in which the zero is supposed to lie</dd> 
<dt>float <i>xe</i></dt> 
<dd>End of the interval</dd> 
<dt>float <i>eps</i></dt> 
<dd>Relative allowed error (defaults to 1.0e-7)</dd>
</dl> <dl> 
<dt><b>::math::calculus::root_secant</b> <i>f</i> <i>xb</i> <i>xe</i> <i>eps</i></dt> 
<dd>Return an estimate of the zero or one of the zeros of the function contained in the interval [xb,xe]. The error in this estimate is of the order of eps*abs(xe-xb), the actual error may be slightly larger. <p>The method used is the so-called <i>secant</i> method. For properties: see the <i>regula falsi</i> procedure. Note that this method is not guaranteed to produce a zero, but it is fast.</p> </dd>
</dl> <dl> 
<dt>command <i>f</i></dt> 
<dd>Name of the command that evaluates the function for which the zero is to be returned</dd> 
<dt>float <i>xb</i></dt> 
<dd>Start of the interval in which the zero is supposed to lie</dd> 
<dt>float <i>xe</i></dt> 
<dd>End of the interval</dd> 
<dt>float <i>eps</i></dt> 
<dd>Relative allowed error (defaults to 1.0e-7)</dd>
</dl> <dl> 
<dt><b>::math::calculus::root_brent</b> <i>f</i> <i>xb</i> <i>xe</i> <i>eps</i></dt> 
<dd>Return an estimate of the zero or one of the zeros of the function contained in the interval [xb,xe]. The error in this estimate is of the order of eps*abs(xe-xb), the actual error may be slightly larger. <p>The method used is the so-called <i>Brent</i> method. For properties: see the <i>regula falsi</i> procedure.</p> </dd>
</dl> <dl> 
<dt>command <i>f</i></dt> 
<dd>Name of the command that evaluates the function for which the zero is to be returned</dd> 
<dt>float <i>xb</i></dt> 
<dd>Start of the interval in which the zero is supposed to lie</dd> 
<dt>float <i>xe</i></dt> 
<dd>End of the interval</dd> 
<dt>float <i>eps</i></dt> 
<dd>Relative allowed error (defaults to 1.0e-7)</dd>
</dl> <dl> 
<dt><b>::math::calculus::root_chandrupatla</b> <i>f</i> <i>xb</i> <i>xe</i> <i>eps</i></dt> 
<dd>Return an estimate of the zero or one of the zeros of the function contained in the interval [xb,xe]. The error in this estimate is of the order of eps*abs(xe-xb), the actual error may be slightly larger. <p>The method used is the so-called <i>Chandrupatla</i> method. It is a variant of the Brent method and is reputed to be faster. See <i>https://www.embeddedrelated.com/showarticle/855.php</i> for a discussion.</p> </dd>
</dl> <dl> 
<dt>command <i>f</i></dt> 
<dd>Name of the command that evaluates the function for which the zero is to be returned</dd> 
<dt>float <i>xb</i></dt> 
<dd>Start of the interval in which the zero is supposed to lie</dd> 
<dt>float <i>xe</i></dt> 
<dd>End of the interval</dd> 
<dt>float <i>eps</i></dt> 
<dd>Relative allowed error (defaults to 1.0e-7)</dd>
</dl> <p><i>Notes:</i></p>
<p>Several of the above procedures take the <i>names</i> of procedures as arguments. To avoid problems with the <i>visibility</i> of these procedures, the fully-qualified name of these procedures is determined inside the calculus routines. For the user this has only one consequence: the named procedure must be visible in the calling procedure. For instance:</p> <pre>    namespace eval ::mySpace {
       namespace export calcfunc
       proc calcfunc { x } { return $x }
    }
    #
    # Use a fully-qualified name
    #
    namespace eval ::myCalc {
       proc detIntegral { begin end } {
          return [integral $begin $end 100 ::mySpace::calcfunc]
       }
    }
    #
    # Import the name
    #
    namespace eval ::myCalc {
       namespace import ::mySpace::calcfunc
       proc detIntegral { begin end } {
          return [integral $begin $end 100 calcfunc]
       }
    }
</pre> <p>Enhancements for the second-order boundary value problem:</p>
<ul> <li>Other types of boundary conditions (zero gradient, zero flux)</li> <li>Other schematisation of the first-order term (now central differences are used, but upstream differences might be useful too).</li> <li>The various root finding methods differ in robustness, ease of use and convergence rates. While the Newton-Raphson method is quite fast (quadratic convergence), it is not guaranteed to produce an answer. The methods that bracket the root, require two starting points, but except for the secant method are guaranteed to deliver a good estimate.</li>
</ul> <h2>EXAMPLES</h2>
<p>Let us take a few simple examples:</p>
<p>Integrate x over the interval [0,100] (20 steps):</p> <pre>proc linear_func { x } { return $x }
puts &quot;Integral: [::math::calculus::integral 0 100 20 linear_func]&quot;
</pre><p>For simple functions, the alternative could be:</p><pre>puts &quot;Integral: [::math::calculus::integralExpr 0 100 20 {$x}]&quot;
</pre><p>Do not forget the braces!</p><p>The differential equation for a dampened oscillator:</p>
 <pre>x'' + rx' + wx = 0
</pre> <p>can be split into a system of first-order equations:</p>
 <pre>x' = y
y' = -ry - wx
</pre> <p>Then this system can be solved with code like this:</p>
 <pre>proc dampened_oscillator { t xvec } {
   set x  [lindex $xvec 0]
   set x1 [lindex $xvec 1]
   return [list $x1 [expr {-$x1-$x}]]
}
set xvec   { 1.0 0.0 }
set t      0.0
set tstep  0.1
for { set i 0 } { $i &lt; 20 } { incr i } {
   set result [::math::calculus::eulerStep $t $tstep $xvec dampened_oscillator]
   puts &quot;Result ($t): $result&quot;
   set t      [expr {$t+$tstep}]
   set xvec   $result
}
</pre> <p>Suppose we have the boundary value problem:</p>
 <pre>    Dy'' + ky = 0
    x = 0: y = 1
    x = L: y = 0
</pre> <p>This boundary value problem could originate from the diffusion of a decaying substance.</p>
<p>It can be solved with the following fragment:</p>
 <pre>   proc coeffs { x } { return [list $::Diff 0.0 $::decay] }
   proc force  { x } { return 0.0 }
   set Diff   1.0e-2
   set decay  0.0001
   set length 100.0
   set y [::math::calculus::boundaryValueSecondOrder \
      coeffs force {0.0 1.0} [list $length 0.0] 100]
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: calculus</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>romberg</p> <h2>KEYWORDS</h2>
<p>calculus, differential equations, integration, math, roots</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002,2003,2004 Arjen Markus
</pre>
