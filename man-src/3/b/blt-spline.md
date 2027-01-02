---
title: "blt::spline(3)"
name: "blt-spline"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-spline/"
description: "spline – Fit curves with spline interpolation"
---

<p>spline – Fit curves with spline interpolation</p> <h2>SYNOPSIS</h2>
<p>spline natural x y sx sy</p><p>spline quadratic x y sx sy</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>spline</b> command computes a spline fitting a set of data points (x and y vectors) and produces a vector of the interpolated images (y-coordinates) at a given set of x-coordinates.</p> <h2>INTRODUCTION</h2>
<p>Curve fitting has many applications. In graphs, curve fitting can be useful for displaying curves which are aesthetically pleasing to the eye. Another advantage is that you can quickly generate arbitrary points on the curve from a small set of data points.</p>
<p>A spline is a device used in drafting to produce smoothed curves. The points of the curve, known as <i>knots</i>, are fixed and the <i>spline</i>, typically a thin strip of wood or metal, is bent around the knots to create the smoothed curve. Spline interpolation is the mathematical equivalent. The curves between adjacent knots are piecewise functions such that the resulting spline runs exactly through all the knots. The order and coefficients of the polynominal determine the &quot;looseness&quot; or &quot;tightness&quot; of the curve fit from the line segments formed by the knots.</p>
<p>The <b>spline</b> command performs spline interpolation using cubic (&quot;natural&quot;) or quadratic polynomial functions. It computes the spline based upon the knots, which are given as x and y vectors. The interpolated new points are determined by another vector which represents the abscissas (x-coordinates) or the new points. The ordinates (y-coordinates) are interpolated using the spline and written to another vector.</p> <h2>EXAMPLE</h2>
<p>Before we can use the <b>spline</b> command, we need to create two BLT vectors which will represent the knots (x and y coordinates) of the data that we're going to fit. Obviously, both vectors must be the same length.</p> <pre>
# Create sample data of ten points. 
vector x(10) y(10)
for {set i 10} {$i &gt; 0} {incr i -1} {
    set x($i-1) [expr $i*$i]
    set y($i-1) [expr sin($i*$i*$i)]
}</pre> <p>We now have two vectors <b>x</b> and <b>y</b> representing the ten data points we're trying to fit. The order of the values of <b>x</b> must be monotonically increasing. We can use the vector's <b>sort</b> operation to sort the vectors.</p> <pre>
x sort y</pre> <p>The components of <b>x</b> are sorted in increasing order. The components of <b>y</b> are rearranged so that the original x,y coordinate pairings are retained.</p>
<p>A third vector is needed to indicate the abscissas (x-coordinates) of the new points to be interpolated by the spline. Like the x vector, the vector of abscissas must be monotonically increasing. All the abscissas must lie between the first and last knots (x vector) forming the spline.</p>
<p>How the abscissas are picked is arbitrary. But if we are going to plot the spline, we will want to include the knots too. Since both the quadratic and natural splines preserve the knots (an abscissa from the x vector will always produce the corresponding ordinate from the y vector), we can simply make the new vector a superset of <b>x</b>. It will contain the same coordinates as <b>x</b>, but also the abscissas of the new points we want interpolated. A simple way is to use the vector's <b>populate</b> operation.</p> <pre>
x populate sx 10</pre> <p>This creates a new vector <b>sx</b>. It contains the abscissas of <b>x</b>, but in addition <b>sx</b> will have ten evenly distributed values between each abscissa. You can interpolate any points you wish, simply by setting the vector values.</p>
<p>Finally, we generate the ordinates (the images of the spline) using the <b>spline</b> command. The ordinates are stored in a fourth vector.</p> <pre>
spline natural x y sx sy</pre> <p>This creates a new vector <b>sy</b>. It will have the same length as <b>sx</b>. The vectors <b>sx</b> and <b>sy</b> represent the smoothed curve which we can now plot.</p> <pre>
graph .graph
.graph element create original -x x -y x -color blue
.graph element create spline -x sx -y sy -color red
table . .graph</pre> <p>The <b>natural</b> operation employs a cubic interpolant when forming the spline. In terms of the draftmen's spline, a <i>natural spline</i> requires the least amount of energy to bend the spline (strip of wood), while still passing through each knot. In mathematical terms, the second derivatives of the first and last points are zero.</p>
<p>Alternatively, you can generate a spline using the <b>quadratic</b> operation. Quadratic interpolation produces a spline which follows the line segments of the data points much more closely.</p> <pre>
spline quadratic x y sx sy </pre>  <h2>OPERATIONS</h2>
<dl> 
<dt><b>spline natural </b><i>x y sx sy</i></dt> 
<dd>Computes a cubic spline from the data points represented by the vectors <i>x</i> and <i>y</i> and interpolates new points using vector <i>sx</i> as the x-coordinates. The resulting y-coordinates are written to a new vector <i>sy</i>. The vectors <i>x</i> and <i>y</i> must be the same length and contain at least three components. The order of the components of <i>x</i> must be monotonically increasing. <i>Sx</i> is the vector containing the x-coordinates of the points to be interpolated. No component of <i>sx</i> can be less than first component of <i>x</i> or greater than the last component. The order of the components of <i>sx</i> must be monotonically increasing. <i>Sy</i> is the name of the vector where the calculated y-coordinates will be stored. If <i>sy</i> does not already exist, a new vector will be created.</dd> 
<dt><b>spline quadratic </b><i>x y sx sy</i></dt> 
<dd>Computes a quadratic spline from the data points represented by the vectors <i>x</i> and <i>y</i> and interpolates new points using vector <i>sx</i> as the x-coordinates. The resulting y-coordinates are written to a new vector <i>sy</i>. The vectors <i>x</i> and <i>y</i> must be the same length and contain at least three components. The order of the components of <i>x</i> must be monotonically increasing. <i>Sx</i> is the vector containing the x-coordinates of the points to be interpolated. No component of <i>sx</i> can be less than first component of <i>x</i> or greater than the last component. The order of the components of <i>sx</i> must be monotonically increasing. <i>Sy</i> is the name of the vector where the calculated y-coordinates are stored. If <i>sy</i> does not already exist, a new vector will be created.</dd>
</dl> <h2>REFERENCES</h2>
<pre>Numerical Analysis
by R. Burden, J. Faires and A. Reynolds.	
Prindle, Weber &amp; Schmidt, 1981, pp. 112

Shape Preserving Quadratic Splines 
by D.F.Mcallister &amp; J.A.Roulier
Coded by S.L.Dodd &amp; M.Roulier N.C.State University.

</pre>
<p>The original code for the quadratric spline can be found in TOMS #574.</p> <h2>KEYWORDS</h2>
<p>spline, vector, graph</p>
