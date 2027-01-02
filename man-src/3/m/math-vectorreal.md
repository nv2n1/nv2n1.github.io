---
title: "Math::VectorReal(3)"
name: "math-vectorreal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-vectorreal/"
description: "Math::VectorReal – Module to handle 3D Vector Mathematics"
---

<p>Math::VectorReal – Module to handle 3D Vector Mathematics</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Math::VectorReal;
    $a = vector( 1, 2, .5 );
    print "Vector as string (MatrixReal default format)\n\$a =&gt; ", $a;
    print  $a-&gt;stringify("Formated Output   \$a =&gt; { %g, %g, %g }\n");
    # I hate newline in the default output format (defined as MatrixReal)
    $Math::VectorReal::FORMAT = "[ %.5f %.5f %.5f ]";
    print "Modified default output format   \$a =&gt; $a\n";
    print 'length     =&gt; ', $a-&gt;length, "\n";
    print 'normalised =&gt; ', $a-&gt;norm, "\n";
    use Math::VectorReal qw(:all);  # Include O X Y Z axis constant vectors
    print 'string concat   $a."**" = ', $a."**", "\n";
    print 'vector constant    X    = ',   X,    "\n";
    print 'subtraction     $a - Z  = ', $a - Z, "\n";
    print 'scalar divide   $a / 3  = ', $a / 3, "\n";
    print 'dot product     $a . Y  = ', $a . Y, "\n";
    print 'cross product   $a x Y  = ', $a x Y, "\n";
    print "Plane containing points X, \$a, Z (in anti-clockwise order)\n";
    ($n,$d) = plane( X, $a, Z ); # return normal and disance from O
    print '      normal      =    $n     = ', $n, "\n";
    print '  disance from O  =    $d     = ', $d, "\n";
    print ' Y axis intersect = $d/($n.Y) = ', $d/($n.Y), "\n";
    print "VectorReal and MatrixReal interaction\n\n";
    use Math::MatrixReal;  # Not required for pure vector math as above
    $r = $a-&gt;vector2matrix_row;  # convert to MatrixReal Row Vector
    $c = $a-&gt;vector2matrix_col;  # convert to MatrixReal Column Vector
    print 'Vector as a MatrixReal Row $r (vector -&gt; matrix) =&gt; ', "\n", $r;
    print 'Vector as a MatrixReal Col $c (vector -&gt; matrix) =&gt; ', "\n", $c;
    $nx = $a-&gt;norm;   $ny = $nx x Z;  $nz = $nx x $ny; # orthogonal vectors
    $R = vector_matrix( $nx, $ny, $nz );   # make the rotation matrix
    print 'Rotation Matrix from 3 Vectors   $R   =&gt; ',"\n", $R, "\n";
    print "Extract the Y row from the matrix as a VectorReal..\n";
    print '$R-&gt;matrix_row2vector(1) =&gt; ', $R-&gt;matrix_row2vector(1), "\n";
    print "Rotate a vector with above rotation matrix\n";
    print '$a * $R (vector -&gt; vector)',"\n", $a * $R, "\n";
    print "Rotate a MatrixReal column (post multiply)...\n";
    print "(NB: matrix must be transposed (~) to match column format)\n";
    print '~$R * $c (col_matrix -&gt; col_matrix) =&gt;',"\n", ~$R * $c, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Math::VectorReal&quot; package defines a 3D mathematical &quot;vector&quot;, in a way that is compatible with the previous CPAN module &quot;Math::MatrixReal&quot;. However it provides a more vector oriented set of mathematical functions and overload operators, to the &quot;MatrixReal&quot; package. For example the normal perl string functions &quot;x&quot; and &quot;.&quot; have been overloaded to allow vector cross and dot product operations. Vector math formula thus looks like vector math formula in perl programs using this package.</p>
<p>While this package is compatible with Math::MatrixReal, you DO NOT need to have that package to perform purely vector orientated calculations. You will need it however if you wish to do matrix operations with these vectors. The interface has been designed with this package flexibility in mind.</p>
<p>The vectors are defined in the same way as a &quot;row&quot; &quot;Math::MatrixReal&quot; matrix, instead of that packages choice of &quot;column&quot; definition for vector operations. Such vectors are multiplied to matices with the vector on the left and the matrix on the right. EG: v * M -&gt; 'v</p>
<p>Not only is this the way I prefer to handle vectors, but it is the way most graphics books use vectors. As a bonus it results in no overload conflicts between this package and that of Math::MatrixReal, (the left objects overload operator is called to do the mathematics). It also is a lot simpler than &quot;MatrixReal&quot; column vector methods, which were designed for equation solving rather than 3D geometry operations.</p>
<p>The <b>vector_matrix()</b> function provided, simplifies the creation a &quot;MatrixReal&quot; object from 3 (usually orthogonal) vectors. This with its vector orientated math operators makes it very easy to define orthogonal rotation matrices from &quot;Math::VectorReal&quot; objects. See a rough example in the synopsis above, or in the file &quot;matrix_test&quot; in the packages source.</p>
<p>NOTE: the 6th element the &quot;Math::MatrixReal&quot; array object is used to hold the length of the vector so that it can be re-used without needing to be re-calculated all the time. This means the expensive <b>sqrt()</b> function, need not be called unless nessary. This usage should not effect the direct use of these objects in the &quot;Math::MatrixReal&quot; functions.</p> <h2>CONSTANTS</h2>
<p>Four constant vectors are available for export (using an &quot;:all&quot; tag). these are</p>

<pre>    0 = [ 0 0 0 ]   the zero vector or origin
    X = [ 1 0 0 ]   |
    Y = [ 0 1 0 ]    &gt; Unit axis vectors
    Z = [ 0 0 1 ]   |
</pre> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new(x,y,z)</dt> 
<dd>Create a new vector with the values of &quot;x&quot;, &quot;y&quot;, &quot;z&quot; returning the appropriate object.</dd> 
<dt>vector(x,y,z)</dt> 
<dd>As &quot;new&quot; but is a exported function which does not require a package reference to create a &quot;Math::VectorReal&quot; object.</dd> 
<dt><b>clone()</b></dt> 
<dd>Return a completely new copy of the referring &quot;Math::VectorReal&quot; object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>array()</b></dt> 
<dd>Return the x,y,z elements of the referring vector are an array of values.</dd> 
<dt>x()</dt> 
<dd>Return the x element of the referring vector.</dd> 
<dt>y()</dt> 
<dd>Return the y element of the referring vector.</dd> 
<dt>z()</dt> 
<dd>Return the z element of the referring vector.</dd> 
<dt>stringify( [ FORMAT ] )</dt> 
<dd>Return the referring verctor as a string. The &quot;FORMAT&quot; if given is used to sprintf format the vector. This is used for all VectorReal to String conversions. <p>By default this format is the same as it would be for a &quot;Math::MatrixReal&quot; object, &quot;[ %#19.12E %#19.12E %#19.12E ]\n&quot;. Note that this includes a newline character!.</p> <p>However unlike &quot;Math::MatrixReal&quot; you can assign a new default sprintf format by assigning it to the packages $FORMAT variable. For Example</p>  <pre>   $Math::VectorReal::FORMAT = &quot;{ %g, %g, %g }&quot;
    </pre> <p>Which is a good format to output vectors for use by the POVray (Persistence of Vision Raytracer) program.</p> </dd> 
<dt><b>length()</b></dt> 
<dd>Return the length of the given vector. As a side effect the length is saved into that vectors object to avoid the use of the expensive <b>sqrt()</b> function.</dd> 
<dt><b>norm()</b></dt> 
<dd>Normalise the Vector. That is scalar divide the vector by its length, so that it becomes of length one. Normal vectors are commonly use to define directions, without scale, or orientation of a 3 dimensional plane.</dd> 
<dt>plane( v1, v2, v3 )</dt> 
<dd>Given three points defined counter clockwise on a plane, return an array in which the first element is the planes normal unit vector, and the second its distance from the origin, along that vector. NOTE: the distance may be negitive, in which case the origon is above the defined plane in 3d space.</dd> 
<dt>vector_matrix( nx, ny, nz )</dt> 
<dd>Given the new location for the X, Y and Z vectors, concatanate them together (row wise) to create a &quot;Math::MatrixReal&quot; translation matrix. For example if the 3 vectors are othogonal to each other, the matrix created will be a rotation matrix to rotate the X, Y and Z axis to the given vectors. See above for an example.</dd>
</dl> <h2>VECTOR/MATRIX CONVERSION</h2>
<p>The following functions provide links between the &quot;Math::VectorReal&quot; and &quot;Math::MatrixReal&quot; packages.</p>
<p>NOTE: While this package is closely related to &quot;Math::MatrixReal&quot;, it does NOT require that that package to be installed unless you actually want to perform matrix operations.</p>
<p>Also the overload operations will automatically handle vector/matrix mathematics (See below).</p> <h3>Vector to Matrix Conversion</h3>
<dl> 
<dt>vector2matrix_row( [CLASS] )</dt> 
 
<dt>vector2matrix_col( [CLASS] )</dt> 
<dd>Convert &quot;Math::VectorReal&quot; objects to a &quot;Math::MatrixReal&quot; objects. Optional argument defines the object class to be returned (defaults to &quot;Math::MatrixReal&quot;). <p>Note that as a &quot;Math::VectorReal&quot; is internally equivelent to a &quot;Math::MatrixReal&quot; row matrix, &quot;vector2matrix_row&quot; is essentually just a bless operation, which is NOT required to use with &quot;Math::MatrixReal&quot; functions.</p> <p>The &quot;vector2matrix_col&quot; performs the required transpose to convert the &quot;Math::VectorReal&quot; object into a &quot;Math::MatrixReal&quot; version of a vector (a column matrix).</p> </dd>
</dl> <h3>Matrix to Vector Conversion</h3>
<dl> 
<dt>matrix_row2vector( [ROW] )</dt> 
 
<dt>matrix_col2vector( [COLUMN] )</dt> 
<dd>When referred to by a &quot;Math::MatrixReal&quot; object, extracts the vector from the matrix. the optional argument defines which row or column of the matrix is to be extracted as a &quot;Math::VectorReal&quot; vector.</dd>
</dl> <h2>OPERATOR OVERLOADING</h2>
<p>Overload operations are provided to perform the usual string conversion, addition, subtraction, unary minus, scalar multiplation &amp; division. On top of this however the multiply have been expanded to look for and execute &quot;MatrixReal&quot; multiplation.</p>
<p>The Main purpose of this package however was to provide the special vector product operations: dot product &quot;.&quot; and cross product &quot;x&quot;. In perl these operations are normally used for string operations, but if either argument is a &quot;VectorReal&quot; object, the operation will attempt the approprate vector math operation instead.</p>
<p>Note however that if one side of the dot &quot;.&quot; operator is already a string, then the vector will be converted to a sting and a string concatantion will be performed. The cross operator &quot;x&quot; will just <b>croak()</b> as it is non-sensical to either repeat the string conversion of a vector, OR to repeat a string, vector, times!</p>
<p>Overloaded operator summery... <br/> neg unary minus - multiply vector by -1 <br/> &quot;&quot; automatic string conversion using <b>stringify()</b> function <br/> + vector addition <br/> - vector subtraction <br/> / scalar division (left argument must be the vector) <br/> * scalar multiplication OR MatrixReal multiplication <br/> x vector/cross product of two vectors <br/> . dot product of two vectors OR vector/string concatanation</p>
<p>Possible future addition '~' to transpose a &quot;VectorReal&quot; into a &quot;MatrixReal&quot; column vector (as per that operator on &quot;MatrixReal&quot; objects). It was not added as it just did not seem to be needed.</p> <h2>SEE ALSO</h2>
<p>The &quot;Math::MatrixReal&quot; CPAN Module by Steffen Beyer and the &quot;Math::MatrixReal-Ext1&quot; CPAN extension by Mike South</p> <h2>AUTHOR</h2>
<p>Anthony Thyssen &lt;<i>anthony@cit.gu.edu.au</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Anthony Thyssen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. I would appreciate any suggestions however.</p>
