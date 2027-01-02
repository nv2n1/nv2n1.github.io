---
title: "Math::Spline(3)"
name: "math-spline"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-spline/"
description: "Math::Spline – This package provides cubic spline interpolation of numeric data."
---

<pre>    Math::Spline  - Cubic Spline Interpolation of data
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Math::Spline;
    $spline = Math::Spline-&gt;new(\@x,\@y)
    $y_interp=$spline-&gt;evaluate($x);
    use Math::Spline qw(spline linsearch binsearch);
    use Math::Derivative qw(Derivative2);
    @y2=Derivative2(\@x,\@y);
    $index=binsearch(\@x,$x);
    $index=linsearch(\@x,$x,$index);
    $y_interp=spline(\@x,\@y,\@y2,$index,$x);</code></pre><h2>DESCRIPTION</h2>
<p>This package provides cubic spline interpolation of numeric data. The data is passed as references to two arrays containing the x and y ordinates. It may be used as an exporter of the numerical functions or, more easily as a class module.</p>
<p>The <b>Math::Spline</b> class constructor <b>new</b> takes references to the arrays of x and y ordinates of the data. An interpolation is performed using the <b>evaluate</b> method, which, when given an x ordinate returns the interpolate y ordinate at that value.</p>
<p>The <b>spline</b> function takes as arguments references to the x and y ordinate array, a reference to the 2nd derivatives (calculated using <b>Derivative2</b>, the low index of the interval in which to interpolate and the x ordinate in that interval. Returned is the interpolated y ordinate. Two functions are provided to look up the appropriate index in the array of x data. For random calls <b>binsearch</b> can be used - give a reference to the x ordinates and the x loopup value it returns the low index of the interval in the data in which the value lies. Where the lookups are strictly in ascending sequence (e.g. if interpolating to produce a higher resolution data set to draw a curve) the <b>linsearch</b> function may more efficiently be used. It performs like <b>binsearch</b>, but requires a third argument being the previous index value, which is incremented if necessary.</p> <h2>NOTE</h2>
<p>requires Math::Derivative module</p> <h2>EXAMPLE</h2>
<pre>    require Math::Spline;
    my @x=(1,3,8,10);
    my @y=(1,2,3,4);                                                
    $spline = Math::Spline-&gt;new(\@x,\@y);
    print $spline-&gt;evaluate(5).&quot;\n&quot;;
</pre>
<p>produces the output</p>
<p>2.44</p> <h2>HISTORY</h2>
<p>$Log: Spline.pm,v $ Revision 1.1 1995/12/26 17:28:17 willijar Initial revision</p> <h2>BUGS</h2>
<p>Bug reports or constructive comments are welcome.</p> <h2>AUTHOR</h2>
<p>John A.R. Williams &lt;J.A.R.Williams@aston.ac.uk&gt;</p> <h2>SEE ALSO</h2>
<p>&quot;Numerical Recipies: The Art of Scientific Computing&quot; W.H. Press, B.P. Flannery, S.A. Teukolsky, W.T. Vetterling. Cambridge University Press. ISBN 0 521 30811 9.</p>
