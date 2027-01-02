---
title: "Math::Cephes::Matrix(3)"
name: "math-cephes-matrix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-cephes-matrix/"
description: "Math::Cephes::Matrix – Perl interface to the cephes matrix routines"
---

<p>Math::Cephes::Matrix – Perl interface to the cephes matrix routines</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Cephes::Matrix qw(mat);
  # 'mat' is a shortcut for Math::Cephes::Matrix-&gt;new
  my $M = mat([ [1, 2, -1], [2, -3, 1], [1, 0, 3]]);
  my $C = mat([ [1, 2, 4], [2, 9, 2], [6, 2, 7]]);
  my $D = $M-&gt;add($C);          # D = M + C
  my $Dc = $D-&gt;coef;
  for (my $i=0; $i&lt;3; $i++) {
    print "row $i:\n";
    for (my $j=0; $j&lt;3; $j++) {
        print "\tcolumn $j: $Dc-&gt;[$i]-&gt;[$j]\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a layer on top of the basic routines in the cephes math library for operations on square matrices. In the following, a Math::Cephes::Matrix object is created as</p>

<pre>  my $M = Math::Cephes::Matrix-&gt;new($arr_ref);
</pre>
<p>where $arr_ref is a reference to an array of arrays, as in the following example:</p>

<pre>  $arr_ref = [ [1, 2, -1], [2, -3, 1], [1, 0, 3] ]
</pre>
<p>which represents</p>

<pre>     / 1   2  -1  \
     | 2  -3   1  |
     \ 1   0   3  /
</pre>
<p>A copy of a <i>Math::Cephes::Matrix</i> object may be done as</p>

<pre>  my $M_copy = $M-&gt;new();
</pre> <h3>Methods</h3>
<dl> 
<dt><i>coef</i>: get coefficients of the matrix</dt> 
<dd> <pre> SYNOPSIS:
 my $c = $M-&gt;coef;
 DESCRIPTION:
    </pre> <p>This returns an reference to an array of arrays containing the coefficients of the matrix.</p> </dd> 
<dt><i>clr</i>: set all coefficients equal to a value.</dt> 
<dd> <pre> SYNOPSIS:
 $M-&gt;clr($n);
 DESCRIPTION:
    </pre> <p>This sets all the coefficients of the matrix identically to <i>$n</i><i></i>. If <i></i><i>$n</i><i></i> is not given, a default of 0 is used.</p> </dd> 
<dt><i>add</i>: add two matrices</dt> 
<dd> <pre> SYNOPSIS:
 $P = $M-&gt;add($N);
 DESCRIPTION:
    </pre> <p>This sets $P equal to $M + $N.</p> </dd> 
<dt><i>sub</i>: subtract two matrices</dt> 
<dd> <pre> SYNOPSIS:
 $P = $M-&gt;sub($N);
 DESCRIPTION:
    </pre> <p>This sets $P equal to $M - $N.</p> </dd> 
<dt><i>mul</i>: multiply two matrices or a matrix and a vector</dt> 
<dd> <pre> SYNOPSIS:
 $P = $M-&gt;mul($N);
 DESCRIPTION:
    </pre> <p>This sets $P equal to $M * $N. This method can handle matrix multiplication, when $N is a matrix, as well as matrix-vector multiplication, where $N is an array reference representing a column vector.</p> </dd> 
<dt><i>div</i>: divide two matrices</dt> 
<dd> <pre> SYNOPSIS:
 $P = $M-&gt;div($N);
 DESCRIPTION:
    </pre> <p>This sets $P equal to $M * ($N)^(-1).</p> </dd> 
<dt><i>inv</i>: invert a matrix</dt> 
<dd> <pre> SYNOPSIS:
 $I = $M-&gt;inv();
 DESCRIPTION:
    </pre> <p>This sets $I equal to ($M)^(-1).</p> </dd> 
<dt><i>transp</i>: transpose a matrix</dt> 
<dd> <pre> SYNOPSIS:
 $T = $M-&gt;transp();
 DESCRIPTION:
    </pre> <p>This sets $T equal to the transpose of $M.</p> </dd> 
<dt><i>simq</i>: solve simultaneous equations</dt> 
<dd> <pre> SYNOPSIS:
 my $M = Math::Cephes::Matrix-&gt;new([ [1, 2, -1], [2, -3, 1], [1, 0, 3]]);
 my $B = [2, -1, 10];
 my $X = $M-&gt;simq($B);
 for (my $i=0; $i&lt;3; $i++) {
    print &quot;X[$i] is $X-&gt;[$i]\n&quot;;
  }
    </pre> <p>where $M is a <i>Math::Cephes::Matrix</i> object, $B is an input array reference, and $X is an output array reference.</p>  <pre> DESCRIPTION:
    </pre> <p>A set of N simultaneous equations may be represented in matrix form as</p>  <pre>  M X = B
    </pre> <p>where M is an N x N square matrix and X and B are column vectors of length N.</p> </dd> 
<dt><i>eigens</i>: eigenvalues and eigenvectors of a real symmetric matrix</dt> 
<dd> <pre> SYNOPSIS:
 my $S = Math::Cephes::Matrix-&gt;new([ [1, 2, 3], [2, 2, 3], [3, 3, 4]]);
 my ($E, $EV1) = $S-&gt;eigens();
 my $EV = $EV1-&gt;coef;
 for (my $i=0; $i&lt;3; $i++) {
   print &quot;For i=$i, with eigenvalue $E-&gt;[$i]\n&quot;;
   my $v = [];
   for (my $j=0; $j&lt;3; $j++) {
     $v-&gt;[$j] = $EV-&gt;[$i]-&gt;[$j];
   }
   print &quot;The eigenvector is @$v\n&quot;;
 }
    </pre> <p>where $M is a <i>Math::Cephes::Matrix</i> object representing a real symmetric matrix. $E is an array reference containing the eigenvalues of $M, and $EV is a <i>Math::Cephes::Matrix</i> object representing the eigenvalues, the <i>ith</i> row corresponding to the <i>ith</i> eigenvalue.</p>  <pre> DESCRIPTION:
    </pre> <p>If M is an N x N real symmetric matrix, and X is an N component column vector, the eigenvalue problem</p>  <pre>  M X = lambda X
    </pre> <p>will in general have N solutions, with X the eigenvectors and lambda the eigenvalues.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any to Randy Kobes &lt;randy@theoryx5.uwinnipeg.ca&gt;</p> <h2>COPYRIGHT</h2>
<p>The C code for the Cephes Math Library is Copyright 1984, 1987, 1989, 2002 by Stephen L. Moshier, and is available at http://www.netlib.org/cephes/. Direct inquiries to 30 Frost Street, Cambridge, MA 02140.</p>
<p>The perl interface is copyright 2000, 2002 by Randy Kobes. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
