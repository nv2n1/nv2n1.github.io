---
title: "Imager::Matrix2d(3)"
name: "imager-matrix2d"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-matrix2d/"
description: "Imager::Matrix2d – This class provides a simple wrapper around a reference to an array of 9 coefficients, treated as a matrix:"
---

<pre>  Imager::Matrix2d - simple wrapper for matrix construction
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Matrix2d;
  $m1 = Imager::Matrix2d-&gt;identity;
  $m2 = Imager::Matrix2d-&gt;rotate(radians=&gt;$angle, x=&gt;$cx, y=&gt;$cy);
  $m3 = Imager::Matrix2d-&gt;translate(x=&gt;$dx, y=&gt;$dy);
  $m4 = Imager::Matrix2d-&gt;shear(x=&gt;$sx, y=&gt;$sy);
  $m5 = Imager::Matrix2d-&gt;reflect(axis=&gt;$axis);
  $m6 = Imager::Matrix2d-&gt;scale(x=&gt;$xratio, y=&gt;$yratio);
  $m8 = Imager::Matric2d-&gt;matrix($v11, $v12, $v13,
                                 $v21, $v22, $v23,
                                 $v31, $v32, $v33);
  $m6 = $m1 * $m2;
  $m7 = $m1 + $m2;
  use Imager::Matrix2d qw(:handy);
  # various m2d_* functions imported 
  # where m2d_(.*) calls Imager::Matrix2d-&gt;$1()</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a simple wrapper around a reference to an array of 9 coefficients, treated as a matrix:</p>

<pre> [ 0, 1, 2,
   3, 4, 5,
   6, 7, 8 ]
</pre>
<p>Most of the methods in this class are constructors. The others are overloaded operators.</p>
<p>Note that since Imager represents images with y increasing from top to bottom, rotation angles are clockwise, rather than counter-clockwise.</p>
<dl> 
<dt><b>identity()</b></dt> 
<dd>Returns the identity matrix.</dd> 
<dt>rotate(radians=&gt;$angle)</dt> 
 
<dt>rotate(degrees=&gt;$angle)</dt> 
<dd>Creates a matrix that rotates around the origin, or around the point (x,y) if the 'x' and 'y' parameters are provided.</dd> 
<dt>translate(x=&gt;$dx, y=&gt;$dy)</dt> 
 
<dt>translate(x=&gt;$dx)</dt> 
 
<dt>translate(y=&gt;$dy)</dt> 
<dd>Translates by the specify amounts.</dd> 
<dt>shear(x=&gt;$sx, y=&gt;$sy)</dt> 
 
<dt>shear(x=&gt;$sx)</dt> 
 
<dt>shear(y=&gt;$sy)</dt> 
<dd>Shear by the given amounts.</dd> 
<dt>reflect(axis=&gt;$axis)</dt> 
<dd>Reflect around the given axis, either 'x' or 'y'.</dd> 
<dt>reflect(radians=&gt;$angle)</dt> 
 
<dt>reflect(degrees=&gt;$angle)</dt> 
<dd>Reflect around a line drawn at the given angle from the origin.</dd> 
<dt>scale(x=&gt;$xratio, y=&gt;$yratio)</dt> 
<dd>Scales at the given ratios. <p>You can also specify a center for the scaling with the &quot;cx&quot; and &quot;cy&quot; parameters.</p> </dd> 
<dt>matrix($v11, $v12, $v13, $v21, $v22, $v23, $v31, $v32, $v33)</dt> 
<dd>Create a matrix with custom coefficients.</dd> 
<dt>transform($x, $y)</dt> 
<dd>Transform a point the same way matrix_transform does.</dd> 
<dt>compose(matrix...)</dt> 
<dd>Compose several matrices together for use in transformation. <p>For example, for three matrices:</p>  <pre>  my $out = Imager::Matrix2d-&gt;compose($m1, $m2, $m3);
    </pre> <p>is equivalent to:</p>  <pre>  my $out = $m3 * $m2 * $m1;
    </pre> <p>Returns the identity matrix if no parameters are supplied.</p> <p>May return the supplied matrix if only one matrix is supplied.</p> </dd> 
<dt><b>_mult()</b></dt> 
<dd>Implements the overloaded '*' operator. Internal use. <p>Currently both the left and right-hand sides of the operator must be an Imager::Matrix2d.</p> <p>When composing a matrix for transformation you should multiply the matrices in the reverse order of the transformations:</p>  <pre>  my $shear = Imager::Matrix2d-&gt;shear(x =&gt; 0.1);
  my $rotate = Imager::Matrix2d-&gt;rotate(degrees =&gt; 45);
  my $shear_then_rotate = $rotate * $shear;
    </pre> <p>or use the compose method:</p>  <pre>  my $shear_then_rotate = Imager::Matrix2d-&gt;compose($shear, $rotate);
    </pre> </dd> 
<dt><b>_add()</b></dt> 
<dd>Implements the overloaded binary '+' operator. <p>Currently both the left and right sides of the operator must be Imager::Matrix2d objects.</p> </dd> 
<dt><b>_string()</b></dt> 
<dd>Implements the overloaded stringification operator. <p>This returns a string containing 3 lines of text with no terminating newline.</p> <p>I tried to make it fairly nicely formatted. You might disagree :)</p> </dd> 
<dt>_eq</dt> 
<dd>Implement the overloaded equality operator. <p>Provided for older perls that don't handle magic auto generation of eq from &quot;&quot;.</p> </dd>
</dl>
<p>The following functions are shortcuts to the various constructors.</p>
<p>These are not methods.</p>
<p>You can import these methods with:</p>

<pre>  use Imager::Matrix2d ':handy';
</pre>
<dl> 
<dt>m2d_identity</dt> 
 
<dt><b>m2d_rotate()</b></dt> 
 
<dt><b>m2d_translate()</b></dt> 
 
<dt><b>m2d_shear()</b></dt> 
 
<dt><b>m2d_reflect()</b></dt> 
 
<dt><b>m2d_scale()</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p> <h2>BUGS</h2>
<p>Needs a way to invert a matrix.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <b>Imager::Font</b>(3)</p>
<p>http://imager.perl.org/</p>
