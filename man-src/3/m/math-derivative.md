---
title: "Math::Derivative(3)"
name: "math-derivative"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-derivative/"
description: "Math::Derivative – Numeric 1st and 2nd order differentiation"
---

<p>Math::Derivative – Numeric 1st and 2nd order differentiation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::Derivative qw(:all);
    @dydx = forwarddiff(\@x, \@y);
    @dydx = centraldiff(\@x, \@y);
    @dydx = Derivative1(\@x, \@y);     # A synonym for centraldiff()
    @d2ydx2 = Derivative2(\@x, \@y, $yd0, $ydn);</code></pre><h2>DESCRIPTION</h2>
<p>This Perl package exports functions that numerically approximate first and second order differentiation on vectors of data. The accuracy of the approximation will depend upon the differences between the successive values in the X array.</p> <h3>FUNCTIONS</h3>
<p>The functions may be imported by name or by using the tag &quot;:all&quot;.</p>
<p><i></i><b><i>forwarddiff()</i></b><i></i></p>

<pre>    @dydx = forwarddiff(\@x, \@y);
</pre>
<p>Take the references to two arrays containing the x and y ordinates of the data, and return an array of approximate first derivatives at the given x ordinates, using the forward difference approximation.</p>
<p>The last term is actually formed using a backward difference formula, there being no array item to subtract from at the end of the array. If you want to use derivatives strictly formed from the forward difference formula, use only the values from [0 .. #y-1], e.g.:</p>

<pre>    @dydx = (forwarddiff(\@x, \@y))[0 .. $#y-1];
</pre>
<p>or, more simply,</p>

<pre>    @dydx = forwarddiff(\@x, \@y);
    pop @dydx;
</pre>
<p><i></i><b><i>centraldiff()</i></b><i></i></p>

<pre>    @dydx = centraldiff(\@x, \@y);
</pre>
<p>Take the references to two arrays containing the x and y ordinates of the data, and return an array of approximate first derivatives at the given x ordinates.</p>
<p>The algorithm used three data points to calculate the derivative, except at the end points, where by necessity the forward difference algorithm is used instead. If you want to use derivatives strictly formed from the central difference formula, use only the values from [1 .. #y-1], e.g.:</p>

<pre>    @dydx = (centraldiff(\@x, \@y))[1 .. $#y-1];
</pre>
<p><i></i><b><i>Derivative2()</i></b><i></i></p>

<pre>    @d2ydx2 = Derivative2(\@x, \@y);
</pre>
<p>or</p>

<pre>    @d2ydx2 = Derivative2(\@x, \@y, $yp0, $ypn);
</pre>
<p>Take references to two arrays containing the x and y ordinates of the data and return an array of approximate second derivatives at the given x ordinates.</p>
<p>You may optionally give values to use as the first derivatives at the start and end points of the data. If you don't, first derivative values will be assumed to be zero.</p>
<p><i></i><b><i>Derivative1()</i></b><i></i></p>
<p>A synonym for <b>centraldiff()</b>.</p> <h2>REFERENCES</h2>
<p>&lt;http://www.holoborodko.com/pavel/numerical-methods/numerical-derivative/central-differences/&gt;</p>
<p>&lt;http://www.robots.ox.ac.uk/~sjrob/Teaching/EngComp/ecl6.pdf&gt;</p> <h2>AUTHOR</h2>
<p>John A.R. Williams <b>J.A.R.Williams@aston.ac.uk</b></p>
<p>John M. Gamble <b>jgamble@cpan.org</b> (current maintainer)</p>
