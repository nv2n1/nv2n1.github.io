---
title: "Math::MatrixReal(3)"
name: "math-matrixreal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-matrixreal/"
description: "Math::MatrixReal – Matrix of Reals"
---

<p>Math::MatrixReal – Matrix of Reals</p>
<p>Implements the data type &quot;matrix of real numbers&quot; (and consequently also &quot;vector of real numbers&quot;).</p> <h2>SYNOPSIS</h2>
<pre><code>my $a = Math::MatrixReal-&gt;new_random(5, 5);
my $b = $a-&gt;new_random(10, 30, { symmetric=&gt;1, bounded_by=&gt;[-1,1] });
my $c = $b * $a ** 3;
my $d = $b-&gt;new_from_rows( [ [ 5, 3 ,4], [3, 4, 5], [ 2, 4, 1 ] ] );
print $a;
my $row = ($a * $b)-&gt;row(3);
my $col = (5*$c)-&gt;col(2);
my $transpose = ~$c;
my $transpose = $c-&gt;transpose;
my $inverse = $a-&gt;inverse;
my $inverse = 1/$a;
my $inverse = $a ** -1;
my $determinant= $a-&gt;det;</code></pre><dl> 
<dt>•</dt> 
<dd>$matrix-&gt;display_precision($integer) <p>Sets the default precision when matrices are printed or stringified. $matrix-&gt;<b>display_precision</b>(0) will only show the integer part of all the entries of $matrix and $matrix-&gt;<b>display_precision()</b> will return to the default scientific display notation. This method does not effect the precision of the calculations.</p> </dd>
</dl><h2>FUNCTIONS</h2> <h3>Constructor Methods And Such</h3>
<ul> <li>use Math::MatrixReal; <p>Makes the methods and overloaded operators of this module available to your program.</p> </li> <li>$new_matrix = new Math::MatrixReal($rows,$columns); <p>The matrix object constructor method. A new matrix of size $rows by $columns will be created, with the value 0.0 for all elements.</p> <p>Note that this method is implicitly called by many of the other methods in this module.</p> </li> <li>$new_matrix = $some_matrix-&gt;new($rows,$columns); <p>Another way of calling the matrix object constructor method.</p> <p>Matrix $some_matrix is not changed by this in any way.</p> </li> <li>$new_matrix = $matrix-&gt;new_from_cols( [ $column_vector|$array_ref|$string, ... ] ) <p>Creates a new matrix given a reference to an array of any of the following:</p> </li>
</ul> <ul> <li>column vectors ( n by 1 Math::MatrixReal matrices )</li> <li>references to arrays</li> <li>strings properly formatted to create a column with Math::MatrixReal's new_from_string command</li>
</ul> <p>You may mix and match these as you wish. However, all must be of the same dimension--no padding happens automatically. Example:</p>

<pre>    my $matrix = Math::MatrixReal-&gt;new_from_cols( [ [1,2], [3,4] ] );
    print $matrix;
</pre>
<p>will print</p>

<pre>    [  1.000000000000E+00  3.000000000000E+00 ]
    [  2.000000000000E+00  4.000000000000E+00 ]
</pre> <dl> 
<dt>•</dt> 
<dd>new_from_rows( [ $row_vector|$array_ref|$string, ... ] ) <p>Creates a new matrix given a reference to an array of any of the following:</p> </dd>
</dl> <ul> <li>row vectors ( 1 by n Math::MatrixReal matrices )</li> <li>references to arrays</li> <li>strings properly formatted to create a row with Math::MatrixReal's new_from_string command</li>
</ul> <p>You may mix and match these as you wish. However, all must be of the same dimension--no padding happens automatically. Example:</p>

<pre>        my $matrix = Math::MatrixReal-&gt;new_from_rows( [ [1,2], [3,4] ] );
        print $matrix;
</pre>
<p>will print</p>

<pre>        [  1.000000000000E+00  2.000000000000E+00 ]
        [  3.000000000000E+00  4.000000000000E+00 ]
</pre> <ul> <li>$new_matrix = Math::MatrixReal-&gt;new_random($rows, $cols, %options ); <p>This method allows you to create a random matrix with various properties controlled by the %options matrix, which is optional. The default values of the %options matrix are { integer =&gt; 0, symmetric =&gt; 0, tridiagonal =&gt; 0, diagonal =&gt; 0, bounded_by =&gt; [0,10] } .</p>  <pre> Example: 
    $matrix = Math::MatrixReal-&gt;new_random(4, { diagonal =&gt; 1, integer =&gt; 1 }  );
    print $matrix;
    </pre> <p>will print a 4x4 random diagonal matrix with integer entries between zero and ten, something like</p>  <pre>    [  5.000000000000E+00  0.000000000000E+00  0.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  2.000000000000E+00  0.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  0.000000000000E+00  1.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  0.000000000000E+00  0.000000000000E+00  8.000000000000E+00 ]
    </pre> </li> <li>$new_matrix = Math::MatrixReal-&gt;new_diag( $array_ref ); <p>This method allows you to create a diagonal matrix by only specifying the diagonal elements. Example:</p>  <pre>    $matrix = Math::MatrixReal-&gt;new_diag( [ 1,2,3,4 ] );
    print $matrix;
    </pre> <p>will print</p>  <pre>    [  1.000000000000E+00  0.000000000000E+00  0.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  2.000000000000E+00  0.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  0.000000000000E+00  3.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  0.000000000000E+00  0.000000000000E+00  4.000000000000E+00 ]
    </pre> </li> <li>$new_matrix = Math::MatrixReal-&gt;new_tridiag( $lower, $diag, $upper ); <p>This method allows you to create a tridiagonal matrix by only specifying the lower diagonal, diagonal and upper diagonal, respectively.</p>  <pre>    $matrix = Math::MatrixReal-&gt;new_tridiag( [ 6, 4, 2 ], [1,2,3,4], [1, 8, 9] );
    print $matrix;
    </pre> <p>will print</p>  <pre>    [  1.000000000000E+00  1.000000000000E+00  0.000000000000E+00  0.000000000000E+00 ]
    [  6.000000000000E+00  2.000000000000E+00  8.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00  4.000000000000E+00  3.000000000000E+00  9.000000000000E+00 ]
    [  0.000000000000E+00  0.000000000000E+00  2.000000000000E+00  4.000000000000E+00 ]
    </pre> </li> <li>$new_matrix = Math::MatrixReal-&gt;new_from_string($string); <p>This method allows you to read in a matrix from a string (for instance, from the keyboard, from a file or from your code).</p> <p>The syntax is simple: each row must start with &quot;&quot;[ &quot;&quot; and end with &quot;&quot; ]\n&quot;&quot; (&quot;&quot;\n&quot;&quot; being the newline character and &quot;&quot; &quot;&quot; a space or tab) and contain one or more numbers, all separated from each other by spaces or tabs.</p> <p>Additional spaces or tabs can be added at will, but no comments.</p> <p>Examples:</p>  <pre>  $string = &quot;[ 1 2 3 ]\n[ 2 2 -1 ]\n[ 1 1 1 ]\n&quot;;
  $matrix = Math::MatrixReal-&gt;new_from_string($string);
  print &quot;$matrix&quot;;
    </pre> <p>By the way, this prints</p>  <pre>  [  1.000000000000E+00  2.000000000000E+00  3.000000000000E+00 ]
  [  2.000000000000E+00  2.000000000000E+00 -1.000000000000E+00 ]
  [  1.000000000000E+00  1.000000000000E+00  1.000000000000E+00 ]
    </pre> <p>But you can also do this in a much more comfortable way using the shell-like &quot;here-document&quot; syntax:</p>  <pre>  $matrix = Math::MatrixReal-&gt;new_from_string(&lt;&lt;'MATRIX');
  [  1  0  0  0  0  0  1  ]
  [  0  1  0  0  0  0  0  ]
  [  0  0  1  0  0  0  0  ]
  [  0  0  0  1  0  0  0  ]
  [  0  0  0  0  1  0  0  ]
  [  0  0  0  0  0  1  0  ]
  [  1  0  0  0  0  0 -1  ]
  MATRIX
    </pre> <p>You can even use variables in the matrix:</p>  <pre>  $c1 =   2  /  3;
  $c2 =  -2  /  5;
  $c3 =  26  /  9;
  $matrix = Math::MatrixReal-&gt;new_from_string(&lt;&lt;&quot;MATRIX&quot;);
      [   3    2    0   ]
      [   0    3    2   ]
      [  $c1  $c2  $c3  ]
  MATRIX
    </pre> <p>(Remember that you may use spaces and tabs to format the matrix to your taste)</p> <p>Note that this method uses exactly the same representation for a matrix as the &quot;stringify&quot; operator &quot;&quot;: this means that you can convert any matrix into a string with &quot;$string = &quot;$matrix&quot;;&quot; and read it back in later (for instance from a file!).</p> <p>Note however that you may suffer a precision loss in this process because only 13 digits are supported in the mantissa when printed!!</p> <p>If the string you supply (or someone else supplies) does not obey the syntax mentioned above, an exception is raised, which can be caught by &quot;eval&quot; as follows:</p>  <pre>  print &quot;Please enter your matrix (in one line): &quot;;
  $string = &lt;STDIN&gt;;
  $string =~ s/\\n/\n/g;
  eval { $matrix = Math::MatrixReal-&gt;new_from_string($string); };
  if ($@)
  {
      print &quot;$@&quot;;
      # ...
      # (error handling)
  }
  else
  {
      # continue...
  }
    </pre> <p>or as follows:</p>  <pre>  eval { $matrix = Math::MatrixReal-&gt;new_from_string(&lt;&lt;&quot;MATRIX&quot;); };
  [   3    2    0   ]
  [   0    3    2   ]
  [  $c1  $c2  $c3  ]
  MATRIX
  if ($@)
  # ...
    </pre> <p>Actually, the method shown above for reading a matrix from the keyboard is a little awkward, since you have to enter a lot of &quot;\n&quot;'s for the newlines.</p> <p>A better way is shown in this piece of code:</p>  <pre>  while (1)
  {
      print &quot;\nPlease enter your matrix &quot;;
      print &quot;(multiple lines, &lt;ctrl-D&gt; = done):\n&quot;;
      eval { $new_matrix =
          Math::MatrixReal-&gt;new_from_string(join('',&lt;STDIN&gt;)); };
      if ($@)
      {
          $@ =~ s/\s+at\b.*?$//;
          print &quot;${@}Please try again.\n&quot;;
      }
      else { last; }
  }
    </pre> <p>Possible error messages of the &quot;<b>new_from_string()</b>&quot; method are:</p>  <pre>  Math::MatrixReal::new_from_string(): syntax error in input string
  Math::MatrixReal::new_from_string(): empty input string
    </pre> <p>If the input string has rows with varying numbers of columns, the following warning will be printed to STDERR:</p>  <pre>  Math::MatrixReal::new_from_string(): missing elements will be set to zero!
    </pre> <p>If everything is okay, the method returns an object reference to the (newly allocated) matrix containing the elements you specified.</p> </li> <li>$new_matrix = $some_matrix-&gt;<b>shadow()</b>; <p>Returns an object reference to a <b>NEW</b> but <b>EMPTY</b> matrix (filled with zero's) of the <b>SAME SIZE</b> as matrix &quot;$some_matrix&quot;.</p> <p>Matrix &quot;$some_matrix&quot; is not changed by this in any way.</p> </li> <li>$matrix1-&gt;copy($matrix2); <p>Copies the contents of matrix &quot;$matrix2&quot; to an <b>ALREADY EXISTING</b> matrix &quot;$matrix1&quot; (which must have the same size as matrix &quot;$matrix2&quot;!).</p> <p>Matrix &quot;$matrix2&quot; is not changed by this in any way.</p> </li> <li>$twin_matrix = $some_matrix-&gt;<b>clone()</b>; <p>Returns an object reference to a <b>NEW</b> matrix of the <b>SAME SIZE</b> as matrix &quot;$some_matrix&quot;. The contents of matrix &quot;$some_matrix&quot; have <b>ALREADY BEEN COPIED</b> to the new matrix &quot;$twin_matrix&quot;. This is the method that the operator &quot;=&quot; is overloaded to when you type &quot;$a = $b&quot;, when $a and $b are matrices.</p> <p>Matrix &quot;$some_matrix&quot; is not changed by this in any way.</p> </li> <li>$matrix = Math::MatrixReal-&gt;reshape($rows, $cols, $array_ref); <p>Return a matrix with the specified dimensions ($rows x $cols) whose elements are taken from the array reference $array_ref. The elements of the matrix are accessed in column-major order (like Fortran arrays are stored).</p>  <pre>     $matrix = Math::MatrixReal-&gt;reshape(4, 3, [1..12]);
    </pre> <p>Creates the following matrix:</p>  <pre>    [ 1    5    9 ]
    [ 2    6   10 ]
    [ 3    7   11 ]
    [ 4    8   12 ]
    </pre> </li>
</ul> <h3>Matrix Row, Column and Element operations</h3>
<ul> <li>$value = $matrix-&gt;element($row,$column); <p>Returns the value of a specific element of the matrix &quot;$matrix&quot;, located in row &quot;$row&quot; and column &quot;$column&quot;.</p> <p><b>NOTE:</b> Unlike Perl, matrices are indexed with base-one indexes. Thus, the first element of the matrix is placed in the <b>first</b> line, <b>first</b> column:</p>  <pre>    $elem = $matrix-&gt;element(1, 1); # first element of the matrix.
    </pre> </li> <li>$matrix-&gt;assign($row,$column,$value); <p>Explicitly assigns a value &quot;$value&quot; to a single element of the matrix &quot;$matrix&quot;, located in row &quot;$row&quot; and column &quot;$column&quot;, thereby replacing the value previously stored there.</p> </li> <li>$row_vector = $matrix-&gt;row($row); <p>This is a projection method which returns an object reference to a <b>NEW</b> matrix (which in fact is a (row) vector since it has only one row) to which row number &quot;$row&quot; of matrix &quot;$matrix&quot; has already been copied.</p> <p>Matrix &quot;$matrix&quot; is not changed by this in any way.</p> </li> <li>$column_vector = $matrix-&gt;column($column); <p>This is a projection method which returns an object reference to a <b>NEW</b> matrix (which in fact is a (column) vector since it has only one column) to which column number &quot;$column&quot; of matrix &quot;$matrix&quot; has already been copied.</p> <p>Matrix &quot;$matrix&quot; is not changed by this in any way.</p> </li> <li>@all_elements = $matrix-&gt;as_list; <p>Get the contents of a Math::MatrixReal object as a Perl list.</p> <p>Example:</p>  <pre>   my $matrix = Math::MatrixReal-&gt;new_from_rows([ [1, 2], [3, 4] ]);
   my @list = $matrix-&gt;as_list; # 1, 2, 3, 4
    </pre> <p>This method is suitable for use with OpenGL. For example, there is need to rotate model around X-axis to 90 degrees clock-wise. That could be achieved via:</p>  <pre> use Math::Trig;
 use OpenGL;
 ...;
 my $axis = [1, 0, 0];
 my $angle = 90;
 ...
 my ($x, $y, $z) = @$axis;
 my $f = $angle;
 my $cos_f = cos(deg2rad($f));
 my $sin_f = sin(deg2rad($f));
 my $rotation = Math::MatrixReal-&gt;new_from_rows([
    [$cos_f+(1-$cos_f)*$x**2,    (1-$cos_f)*$x*$y-$sin_f*$z, (1-$cos_f)*$x*$z+$sin_f*$y, 0 ],
    [(1-$cos_f)*$y*$z+$sin_f*$z, $cos_f+(1-$cos_f)*$y**2 ,   (1-$cos_f)*$y*$z-$sin_f*$x, 0 ],
    [(1-$cos_f)*$z*$x-$sin_f*$y, (1-$cos_f)*$z*$y+$sin_f*$x, $cos_f+(1-$cos_f)*$z**2    ,0 ],
    [0,                          0,                          0,                          1 ],
 ]);
 ...;
 my $model_initial = Math::MatrixReal-&gt;new_diag( [1, 1, 1, 1] ); # identity matrix
 my $model = $model_initial * $rotation;
 $model = ~$model; # OpenGL operates on transposed matrices
 my $model_oga = OpenGL::Array-&gt;new_list(GL_FLOAT, $model-&gt;as_list);
 $shader-&gt;SetMatrix(model =&gt; $model_oga); # instance of OpenGL::Shader
    </pre> <p>See OpenGL, OpenGL::Shader, OpenGL::Array, rotation matrix &lt;https://en.wikipedia.org/wiki/Rotation_matrix&gt;.</p> </li> <li>$new_matrix = $matrix-&gt;each( \&amp;function ); <p>Creates a new matrix by evaluating a code reference on each element of the given matrix. The function is passed the element, the row index and the column index, in that order. The value the function returns ( or the value of the last executed statement ) is the value given to the corresponding element in $new_matrix.</p> <p>Example:</p>  <pre>    # add 1 to every element in the matrix
    $matrix = $matrix-&gt;each ( sub { (shift) + 1 } );
    </pre> <p>Example:</p>  <pre>    my $cofactor = $matrix-&gt;each( sub { my(undef,$i,$j) = @_;
        ($i+$j) % 2 == 0 ? $matrix-&gt;minor($i,$j)-&gt;det()
        : -1*$matrix-&gt;minor($i,$j)-&gt;det();
        } );
    </pre> <p>This code needs some explanation. For each element of $matrix, it throws away the actual value and stores the row and column indexes in $i and $j. Then it sets element [$i,$j] in $cofactor to the determinant of &quot;$matrix-&gt;minor($i,$j)&quot; if it is an &quot;even&quot; element, or &quot;-1*$matrix-&gt;minor($i,$j)&quot; if it is an &quot;odd&quot; element.</p> </li> <li>$new_matrix = $matrix-&gt;each_diag( \&amp;function ); <p>Creates a new matrix by evaluating a code reference on each diagonal element of the given matrix. The function is passed the element, the row index and the column index, in that order. The value the function returns ( or the value of the last executed statement ) is the value given to the corresponding element in $new_matrix.</p> </li> <li>$matrix-&gt;swap_col( $col1, $col2 ); <p>This method takes two one-based column numbers and swaps the values of each element in each column. &quot;$matrix-&gt;swap_col(2,3)&quot; would replace column 2 in $matrix with column 3, and replace column 3 with column 2.</p> </li> <li>$matrix-&gt;swap_row( $row1, $row2 ); <p>This method takes two one-based row numbers and swaps the values of each element in each row. &quot;$matrix-&gt;swap_row(2,3)&quot; would replace row 2 in $matrix with row 3, and replace row 3 with row 2.</p> </li> <li>$matrix-&gt;assign_row( $row_number , $new_row_vector ); <p>This method takes a one-based row number and assigns row $row_number of $matrix with $new_row_vector and returns the resulting matrix. &quot;$matrix-&gt;assign_row(5, $x)&quot; would replace row 5 in $matrix with the row vector $x.</p> </li> <li>$matrix-&gt;<b>maximum()</b>; and $matrix-&gt;<b>minimum()</b>; <p>These two methods work similarly, one for computing the maximum element or elements from a matrix, and the minimum element or elements from a matrix. They work in a similar way as Octave/MatLab max/min functions.</p> <p>When computing the maximum or minimum from a vector (vertical or horizontal), only one element is returned. When computing the maximum or minimum from a matrix, the maximum/minimum element for each column is returned in an array reference.</p> <p>When called in list context, the function returns a pair, where the first element is the maximum/minimum element (or elements) and the second is the position of that value in the vector (first occurrence), or the row where it occurs, for matrices.</p> <p>Consider the matrix and vector below for the following examples:</p>  <pre>           [ 1 9 4 ] 
      $A = [ 3 5 2 ]       $B = [ 8 7 9 5 3 ]
           [ 8 7 6 ]
    </pre> <p>When used in scalar context:</p>  <pre>    $max = $A-&gt;maximum();    # $max = [ 8, 9, 6 ]
    $min = $B-&gt;minimum();    # $min = 3
    </pre> <p>When used in list context:</p>  <pre>    ($min, $pos) = $A-&gt;minimum(); # $min = [ 1 5 2 ]
                                  # $pos = [ 1 2 2 ]
    ($max, $pos) = $B-&gt;maximum(); # $max = 9
                                  # $pos = 3
    </pre> </li>
</ul> <h3>Matrix Operations</h3>
<ul> <li>&quot;$det = $matrix-&gt;det();&quot; <p>Returns the determinant of the matrix, without going through the rigamarole of computing a LR decomposition. This method should be much faster than LR decomposition if the matrix is diagonal or triangular. Otherwise, it is just a wrapper for &quot;$matrix-&gt;decompose_LR-&gt;det_LR&quot;. If the determinant is zero, there is no inverse and vice-versa. Only quadratic matrices have determinants.</p> </li> <li>&quot;$inverse = $matrix-&gt;inverse();&quot; <p>Returns the inverse of a matrix, without going through the rigamarole of computing a LR decomposition. If no inverse exists, undef is returned and an error is printed via &quot;carp()&quot;. This is nothing but a wrapper for &quot;$matrix-&gt;decompose_LR-&gt;invert_LR&quot;.</p> </li> <li>&quot;($rows,$columns) = $matrix-&gt;dim();&quot; <p>Returns a list of two items, representing the number of rows and columns the given matrix &quot;$matrix&quot; contains.</p> </li> <li>&quot;$norm_one = $matrix-&gt;norm_one();&quot; <p>Returns the &quot;one&quot;-norm of the given matrix &quot;$matrix&quot;.</p> <p>The &quot;one&quot;-norm is defined as follows:</p> <p>For each column, the sum of the absolute values of the elements in the different rows of that column is calculated. Finally, the maximum of these sums is returned.</p> <p>Note that the &quot;one&quot;-norm and the &quot;maximum&quot;-norm are mathematically equivalent, although for the same matrix they usually yield a different value.</p> <p>Therefore, you should only compare values that have been calculated using the same norm!</p> <p>Throughout this package, the &quot;one&quot;-norm is (arbitrarily) used for all comparisons, for the sake of uniformity and comparability, except for the iterative methods &quot;<b>solve_GSM()</b>&quot;, &quot;<b>solve_SSM()</b>&quot; and &quot;<b>solve_RM()</b>&quot; which use either norm depending on the matrix itself.</p> </li> <li>&quot;$norm_max = $matrix-&gt;norm_max();&quot; <p>Returns the &quot;maximum&quot;-norm of the given matrix $matrix.</p> <p>The &quot;maximum&quot;-norm is defined as follows:</p> <p>For each row, the sum of the absolute values of the elements in the different columns of that row is calculated. Finally, the maximum of these sums is returned.</p> <p>Note that the &quot;maximum&quot;-norm and the &quot;one&quot;-norm are mathematically equivalent, although for the same matrix they usually yield a different value.</p> <p>Therefore, you should only compare values that have been calculated using the same norm!</p> <p>Throughout this package, the &quot;one&quot;-norm is (arbitrarily) used for all comparisons, for the sake of uniformity and comparability, except for the iterative methods &quot;<b>solve_GSM()</b>&quot;, &quot;<b>solve_SSM()</b>&quot; and &quot;<b>solve_RM()</b>&quot; which use either norm depending on the matrix itself.</p> </li> <li>&quot;$norm_sum = $matrix-&gt;norm_sum();&quot; <p>This is a very simple norm which is defined as the sum of the absolute values of every element.</p> </li> <li>$p_norm = $matrix-&gt;norm_p($n);&gt; <p>This function returns the &quot;p-norm&quot; of a vector. The argument $n must be a number greater than or equal to 1 or the string &quot;Inf&quot;. The p-norm is defined as (sum(x_i^p))^(1/p). In words, it raised each element to the p-th power, adds them up, and then takes the p-th root of that number. If the string &quot;Inf&quot; is passed, the &quot;infinity-norm&quot; is computed, which is really the limit of the p-norm as p goes to infinity. It is defined as the maximum element of the vector. Also, note that the familiar Euclidean distance between two vectors is just a special case of a p-norm, when p is equal to 2.</p> <p>Example: <br/> $a = Math::MatrixReal-&gt;new_from_cols([[1,2,3]]); <br/> $p1 = $a-&gt;<b>norm_p</b>(1); <br/> $p2 = $a-&gt;<b>norm_p</b>(2); <br/> $p3 = $a-&gt;<b>norm_p</b>(3); <br/> $pinf = $a-&gt;norm_p(&quot;Inf&quot;);</p>  <pre>    print &quot;(1,2,3,Inf) norm:\n$p1\n$p2\n$p3\n$pinf\n&quot;;
    $i1 = $a-&gt;new_from_rows([[1,0]]);
    $i2 = $a-&gt;new_from_rows([[0,1]]);
    # this should be sqrt(2) since it is the same as the 
    # hypotenuse of a 1 by 1 right triangle
    $dist  = ($i1-$i2)-&gt;norm_p(2);
    print &quot;Distance is $dist, which should be &quot; . sqrt(2) . &quot;\n&quot;;
    </pre> <p>Output:</p>  <pre>    (1,2,3,Inf) norm:
    6
    3.74165738677394139
    3.30192724889462668
    3
    Distance is 1.41421356237309505, which should be 1.41421356237309505
    </pre> </li> <li>$frob_norm = &quot;$matrix-&gt;norm_frobenius();&quot; <p>This norm is similar to that of a p-norm where p is 2, except it acts on a <b>matrix</b>, not a vector. Each element of the matrix is squared, this is added up, and then a square root is taken.</p> </li> <li>&quot;$matrix-&gt;spectral_radius();&quot; <p>Returns the maximum value of the absolute value of all eigenvalues. Currently this computes <b>all</b> eigenvalues, then sifts through them to find the largest in absolute value. Needless to say, this is very inefficient, and in the future an algorithm that computes only the largest eigenvalue may be implemented.</p> </li> <li>&quot;$matrix1-&gt;transpose($matrix2);&quot; <p>Calculates the transposed matrix of matrix $matrix2 and stores the result in matrix &quot;$matrix1&quot; (which must already exist and have the same size as matrix &quot;$matrix2&quot;!).</p> <p>This operation can also be carried out &quot;in-place&quot;, i.e., input and output matrix may be identical.</p> <p>Transposition is a symmetry operation: imagine you rotate the matrix along the axis of its main diagonal (going through elements (1,1), (2,2), (3,3) and so on) by 180 degrees.</p> <p>Another way of looking at it is to say that rows and columns are swapped. In fact the contents of element &quot;(i,j)&quot; are swapped with those of element &quot;(j,i)&quot;.</p> <p>Note that (especially for vectors) it makes a big difference if you have a row vector, like this:</p>  <pre>  [ -1 0 1 ]
    </pre> <p>or a column vector, like this:</p>  <pre>  [ -1 ]
  [  0 ]
  [  1 ]
    </pre> <p>the one vector being the transposed of the other!</p> <p>This is especially true for the matrix product of two vectors:</p>  <pre>               [ -1 ]
  [ -1 0 1 ] * [  0 ]  =  [ 2 ] ,  whereas
               [  1 ]
                             *     [ -1  0  1 ]
  [ -1 ]                                            [  1  0 -1 ]
  [  0 ] * [ -1 0 1 ]  =  [ -1 ]   [  1  0 -1 ]  =  [  0  0  0 ]
  [  1 ]                  [  0 ]   [  0  0  0 ]     [ -1  0  1 ]
                          [  1 ]   [ -1  0  1 ]
    </pre> <p>So be careful about what you really mean!</p> <p>Hint: throughout this module, whenever a vector is explicitly required for input, a <b>COLUMN</b> vector is expected!</p> </li> <li>&quot;$trace = $matrix-&gt;trace();&quot; <p>This returns the trace of the matrix, which is defined as the sum of the diagonal elements. The matrix must be quadratic.</p> </li> <li>&quot;$minor = $matrix-&gt;minor($row,$col);&quot; <p>Returns the minor matrix corresponding to $row and $col. $matrix must be quadratic. If $matrix is n rows by n cols, the minor of $row and $col will be an (n-1) by (n-1) matrix. The minor is defined as crossing out the row and the col specified and returning the remaining rows and columns as a matrix. This method is used by &quot;cofactor()&quot;.</p> </li> <li>&quot;$cofactor = $matrix-&gt;cofactor();&quot; <p>The cofactor matrix is constructed as follows:</p> <p>For each element, cross out the row and column that it sits in. Now, take the determinant of the matrix that is left in the other rows and columns. Multiply the determinant by (-1)^(i+j), where i is the row index, and j is the column index. Replace the given element with this value.</p> <p>The cofactor matrix can be used to find the inverse of the matrix. One formula for the inverse of a matrix is the cofactor matrix transposed divided by the original determinant of the matrix.</p> <p>The following two inverses should be exactly the same:</p>  <pre>    my $inverse1 = $matrix-&gt;inverse;
    my $inverse2 = ~($matrix-&gt;cofactor)-&gt;each( sub { (shift)/$matrix-&gt;det() } );
    </pre> <p>Caveat: Although the cofactor matrix is simple algorithm to compute the inverse of a matrix, and can be used with pencil and paper for small matrices, it is comically slower than the native &quot;inverse()&quot; function. Here is a small benchmark:</p>  <pre>    # $matrix1 is 15x15
    $det = $matrix1-&gt;det;
    timethese( 10,
        {'inverse' =&gt; sub { $matrix1-&gt;inverse(); },
          'cofactor' =&gt; sub { (~$matrix1-&gt;cofactor)-&gt;each ( sub { (shift)/$det; } ) }
        } );
    Benchmark: timing 10 iterations of LR, cofactor, inverse...
        inverse:  1 wallclock secs ( 0.56 usr +  0.00 sys =  0.56 CPU) @ 17.86/s (n=10)
    cofactor: 36 wallclock secs (36.62 usr +  0.01 sys = 36.63 CPU) @  0.27/s (n=10)
    </pre> </li> <li>&quot;$adjoint = $matrix-&gt;adjoint();&quot; <p>The adjoint is just the transpose of the cofactor matrix. This method is just an alias for &quot; ~($matrix-&gt;cofactor)&quot;.</p> </li> <li>&quot;$part_of_matrix = $matrix-&gt;submatrix(x1,y1,x2,Y2);&quot; <p>Submatrix permits one to select only part of existing matrix in order to produce a new one. This method take four arguments to define a selection area:</p> </li>
</ul> <dl> 
<dt>- firstly: Coordinate of top left corner to select (x1,y1)</dt> 
 
<dt>- secondly: Coordinate of bottom right corner to select (x2,y2)</dt> 

</dl> <p>Example:</p>

<pre>    my $matrix = Math::MatrixReal-&gt;new_from_string(&lt;&lt;'MATRIX');
    [  0  0  0  0  0  0  0  ]
    [  0  0  0  0  0  0  0  ]
    [  0  0  0  0  0  0  0  ]
    [  0  0  0  0  0  0  0  ]
    [  0  0  0  0  1  0  1  ]
    [  0  0  0  0  0  1  0  ]
    [  0  0  0  0  1  0  1  ]
    MATRIX
    
    my $submatrix = $matrix-&gt;submatrix(5,5,7,7);
    $submatrix-&gt;display_precision(0);
    print $submatrix;
</pre>
<p>Output:</p>

<pre>    [  1  0  1  ]
    [  0  1  0  ]
    [  1  0  1  ]
</pre> <h3>Arithmetic Operations</h3>
<ul> <li>&quot;$matrix1-&gt;add($matrix2,$matrix3);&quot; <p>Calculates the sum of matrix &quot;$matrix2&quot; and matrix &quot;$matrix3&quot; and stores the result in matrix &quot;$matrix1&quot; (which must already exist and have the same size as matrix &quot;$matrix2&quot; and matrix &quot;$matrix3&quot;!).</p> <p>This operation can also be carried out &quot;in-place&quot;, i.e., the output and one (or both) of the input matrices may be identical.</p> </li> <li>&quot;$matrix1-&gt;subtract($matrix2,$matrix3);&quot; <p>Calculates the difference of matrix &quot;$matrix2&quot; minus matrix &quot;$matrix3&quot; and stores the result in matrix &quot;$matrix1&quot; (which must already exist and have the same size as matrix &quot;$matrix2&quot; and matrix &quot;$matrix3&quot;!).</p> <p>This operation can also be carried out &quot;in-place&quot;, i.e., the output and one (or both) of the input matrices may be identical.</p> <p>Note that this operation is the same as &quot;$matrix1-&gt;add($matrix2,-$matrix3);&quot;, although the latter is a little less efficient.</p> </li> <li>&quot;$matrix1-&gt;multiply_scalar($matrix2,$scalar);&quot; <p>Calculates the product of matrix &quot;$matrix2&quot; and the number &quot;$scalar&quot; (i.e., multiplies each element of matrix &quot;$matrix2&quot; with the factor &quot;$scalar&quot;) and stores the result in matrix &quot;$matrix1&quot; (which must already exist and have the same size as matrix &quot;$matrix2&quot;!).</p> <p>This operation can also be carried out &quot;in-place&quot;, i.e., input and output matrix may be identical.</p> </li> <li>&quot;$product_matrix = $matrix1-&gt;multiply($matrix2);&quot; <p>Calculates the product of matrix &quot;$matrix1&quot; and matrix &quot;$matrix2&quot; and returns an object reference to a new matrix &quot;$product_matrix&quot; in which the result of this operation has been stored.</p> <p>Note that the dimensions of the two matrices &quot;$matrix1&quot; and &quot;$matrix2&quot; (i.e., their numbers of rows and columns) must harmonize in the following way (example):</p>  <pre>                          [ 2 2 ]
                          [ 2 2 ]
                          [ 2 2 ]
              [ 1 1 1 ]   [ * * ]
              [ 1 1 1 ]   [ * * ]
              [ 1 1 1 ]   [ * * ]
              [ 1 1 1 ]   [ * * ]
    </pre> <p>I.e., the number of columns of matrix &quot;$matrix1&quot; has to be the same as the number of rows of matrix &quot;$matrix2&quot;.</p> <p>The number of rows and columns of the resulting matrix &quot;$product_matrix&quot; is determined by the number of rows of matrix &quot;$matrix1&quot; and the number of columns of matrix &quot;$matrix2&quot;, respectively.</p> </li> <li>&quot;$matrix1-&gt;negate($matrix2);&quot; <p>Calculates the negative of matrix &quot;$matrix2&quot; (i.e., multiplies all elements with &quot;-1&quot;) and stores the result in matrix &quot;$matrix1&quot; (which must already exist and have the same size as matrix &quot;$matrix2&quot;!).</p> <p>This operation can also be carried out &quot;in-place&quot;, i.e., input and output matrix may be identical.</p> </li> <li>&quot;$matrix_to_power = $matrix1-&gt;exponent($integer);&quot; <p>Raises the matrix to the $integer power. Obviously, $integer must be an integer. If it is zero, the identity matrix is returned. If a negative integer is given, the inverse will be computed (if it exists) and then raised the the absolute value of $integer. The matrix must be quadratic.</p> </li>
</ul> <h3>Boolean Matrix Operations</h3>
<ul> <li>&quot;$matrix-&gt;is_quadratic();&quot; <p>Returns a boolean value indicating if the given matrix is quadratic (also know as &quot;square&quot; or &quot;n by n&quot;). A matrix is quadratic if it has the same number of rows as it does columns.</p> </li> <li>&quot;$matrix-&gt;is_square();&quot; <p>This is an alias for &quot;is_quadratic()&quot;.</p> </li> <li>&quot;$matrix-&gt;is_symmetric();&quot; <p>Returns a boolean value indicating if the given matrix is symmetric. By definition, a matrix is symmetric if and only if (<b>M</b>[<i>i</i>,<i>j</i>]=<b>M</b>[<i>j</i>,<i>i</i>]). This is equivalent to &quot;($matrix == ~$matrix)&quot; but without memory allocation. Only quadratic matrices can be symmetric.</p> <p>Notes: A symmetric matrix always has real eigenvalues/eigenvectors. A matrix plus its transpose is always symmetric.</p> </li> <li>&quot;$matrix-&gt;is_skew_symmetric();&quot; <p>Returns a boolean value indicating if the given matrix is skew symmetric. By definition, a matrix is symmetric if and only if (<b>M</b>[<i>i</i>,<i>j</i>]=<b>-M</b>[<i>j</i>,<i>i</i>]). This is equivalent to &quot;($matrix == -(~$matrix))&quot; but without memory allocation. Only quadratic matrices can be skew symmetric.</p> </li> <li>&quot;$matrix-&gt;is_diagonal();&quot; <p>Returns a boolean value indicating if the given matrix is diagonal, i.e. all of the nonzero elements are on the main diagonal. Only quadratic matrices can be diagonal.</p> </li> <li>&quot;$matrix-&gt;is_tridiagonal();&quot; <p>Returns a boolean value indicating if the given matrix is tridiagonal, i.e. all of the nonzero elements are on the main diagonal or the diagonals above and below the main diagonal. Only quadratic matrices can be tridiagonal.</p> </li> <li>&quot;$matrix-&gt;is_upper_triangular();&quot; <p>Returns a boolean value indicating if the given matrix is upper triangular, i.e. all of the nonzero elements not on the main diagonal are above it. Only quadratic matrices can be upper triangular. Note: diagonal matrices are both upper and lower triangular.</p> </li> <li>&quot;$matrix-&gt;is_lower_triangular();&quot; <p>Returns a boolean value indicating if the given matrix is lower triangular, i.e. all of the nonzero elements not on the main diagonal are below it. Only quadratic matrices can be lower triangular. Note: diagonal matrices are both upper and lower triangular.</p> </li> <li>&quot;$matrix-&gt;is_orthogonal();&quot; <p>Returns a boolean value indicating if the given matrix is orthogonal. An orthogonal matrix is has the property that the transpose equals the inverse of the matrix. Instead of computing each and comparing them, this method multiplies the matrix by it's transpose, and returns true if this turns out to be the identity matrix, false otherwise. Only quadratic matrices can orthogonal.</p> </li> <li>&quot;$matrix-&gt;is_binary();&quot; <p>Returns a boolean value indicating if the given matrix is binary. A matrix is binary if it contains only zeroes or ones.</p> </li> <li>&quot;$matrix-&gt;is_gramian();&quot; <p>Returns a boolean value indicating if the give matrix is Gramian. A matrix $A is Gramian if and only if there exists a square matrix $B such that &quot;$A = ~$B*$B&quot;. This is equivalent to checking if $A is symmetric and has all nonnegative eigenvalues, which is what Math::MatrixReal uses to check for this property.</p> </li> <li>&quot;$matrix-&gt;is_LR();&quot; <p>Returns a boolean value indicating if the matrix is an LR decomposition matrix.</p> </li> <li>&quot;$matrix-&gt;is_positive();&quot; <p>Returns a boolean value indicating if the matrix contains only positive entries. Note that a zero entry is not positive and will cause &quot;is_positive()&quot; to return false.</p> </li> <li>&quot;$matrix-&gt;is_negative();&quot; <p>Returns a boolean value indicating if the matrix contains only negative entries. Note that a zero entry is not negative and will cause &quot;is_negative()&quot; to return false.</p> </li> <li>&quot;$matrix-&gt;is_periodic($k);&quot; <p>Returns a boolean value indicating if the matrix is periodic with period $k. This is true if &quot;$matrix ** ($k+1) == $matrix&quot;. When &quot;$k == 1&quot;, this reduces down to the &quot;is_idempotent()&quot; function.</p> </li> <li>&quot;$matrix-&gt;is_idempotent();&quot; <p>Returns a boolean value indicating if the matrix is idempotent, which is defined as the square of the matrix being equal to the original matrix, i.e &quot;$matrix ** 2 == $matrix&quot;.</p> </li> <li>&quot;$matrix-&gt;is_row_vector();&quot; <p>Returns a boolean value indicating if the matrix is a row vector. A row vector is a matrix which is 1xn. Note that the 1x1 matrix is both a row and column vector.</p> </li> <li>&quot;$matrix-&gt;is_col_vector();&quot; <p>Returns a boolean value indicating if the matrix is a col vector. A col vector is a matrix which is nx1. Note that the 1x1 matrix is both a row and column vector.</p> </li>
</ul> <h3>Eigensystems</h3>
<ul> <li>&quot;($l, $V) = $matrix-&gt;sym_diagonalize();&quot; <p>This method performs the diagonalization of the quadratic <i>symmetric</i> matrix <b>M</b> stored in $matrix. On output, <b>l</b> is a column vector containing all the eigenvalues of <b>M</b> and <b>V</b> is an orthogonal matrix which columns are the corresponding normalized eigenvectors. The primary property of an eigenvalue <i>l</i> and an eigenvector <b>x</b> is of course that: <b>M</b> * <b>x</b> = <i>l</i> * <b>x</b>.</p> <p>The method uses a Householder reduction to tridiagonal form followed by a QL algorithm with implicit shifts on this tridiagonal. (The tridiagonal matrix is kept internally in a compact form in this routine to save memory.) In fact, this routine wraps the <b>householder()</b> and <b>tri_diagonalize()</b> methods described below when their intermediate results are not desired. The overall algorithmic complexity of this technique is O(N^3). According to several books, the coefficient hidden by the 'O' is one of the best possible for general (symmetric) matrixes.</p> </li> <li>&quot;($T, $Q) = $matrix-&gt;householder();&quot; <p>This method performs the Householder algorithm which reduces the <i>n</i> by <i>n</i> real <i>symmetric</i> matrix <b>M</b> contained in $matrix to tridiagonal form. On output, <b>T</b> is a symmetric tridiagonal matrix (only diagonal and off-diagonal elements are non-zero) and <b>Q</b> is an <i>orthogonal</i> matrix performing the transformation between <b>M</b> and <b>T</b> (&quot;$M == $Q * $T * ~$Q&quot;).</p> </li> <li>&quot;($l, $V) = $T-&gt;tri_diagonalize([$Q]);&quot; <p>This method diagonalizes the symmetric tridiagonal matrix <b>T</b>. On output, $l and $V are similar to the output values described for <b>sym_diagonalize()</b>.</p> <p>The optional argument $Q corresponds to an orthogonal transformation matrix <b>Q</b> that should be used additionally during <b>V</b> (eigenvectors) computation. It should be supplied if the desired eigenvectors correspond to a more general symmetric matrix <b>M</b> previously reduced by the <b>householder()</b> method, not a mere tridiagonal. If <b>T</b> is really a tridiagonal matrix, <b>Q</b> can be omitted (it will be internally created in fact as an identity matrix). The method uses a QL algorithm (with implicit shifts).</p> </li> <li>&quot;$l = $matrix-&gt;sym_eigenvalues();&quot; <p>This method computes the eigenvalues of the quadratic <i>symmetric</i> matrix <b>M</b> stored in $matrix. On output, <b>l</b> is a column vector containing all the eigenvalues of <b>M</b>. Eigenvectors are not computed (on the contrary of &quot;sym_diagonalize()&quot;) and this method is more efficient (even though it uses a similar algorithm with two phases). However, understand that the algorithmic complexity of this technique is still also O(N^3). But the coefficient hidden by the 'O' is better by a factor of..., well, see your benchmark, it's wiser.</p> <p>This routine wraps the <b>householder_tridiagonal()</b> and <b>tri_eigenvalues()</b> methods described below when the intermediate tridiagonal matrix is not needed.</p> </li> <li>&quot;$T = $matrix-&gt;householder_tridiagonal();&quot; <p>This method performs the Householder algorithm which reduces the <i>n</i> by <i>n</i> real <i>symmetric</i> matrix <b>M</b> contained in $matrix to tridiagonal form. On output, <b>T</b> is the obtained symmetric tridiagonal matrix (only diagonal and off-diagonal elements are non-zero). The operation is similar to the <b>householder()</b> method, but potentially a little more efficient as the transformation matrix is not computed.</p> </li> <li>$l = $T-&gt;<b>tri_eigenvalues()</b>; <p>This method computesthe eigenvalues of the symmetric tridiagonal matrix <b>T</b>. On output, $l is a vector containing the eigenvalues (similar to &quot;sym_eigenvalues()&quot;). This method is much more efficient than <b>tri_diagonalize()</b> when eigenvectors are not needed.</p> </li>
</ul> <h3>Miscellaneous</h3>
<ul> <li>$matrix-&gt;<b>zero()</b>; <p>Assigns a zero to every element of the matrix &quot;$matrix&quot;, i.e., erases all values previously stored there, thereby effectively transforming the matrix into a &quot;zero&quot;-matrix or &quot;null&quot;-matrix, the neutral element of the addition operation in a Ring.</p> <p>(For instance the (quadratic) matrices with &quot;n&quot; rows and columns and matrix addition and multiplication form a Ring. Most prominent characteristic of a Ring is that multiplication is not commutative, i.e., in general, &quot;&quot;matrix1 * matrix2&quot;&quot; is not the same as &quot;&quot;matrix2 * matrix1&quot;&quot;!)</p> </li> <li>$matrix-&gt;<b>one()</b>; <p>Assigns one's to the elements on the main diagonal (elements (1,1), (2,2), (3,3) and so on) of matrix &quot;$matrix&quot; and zero's to all others, thereby erasing all values previously stored there and transforming the matrix into a &quot;one&quot;-matrix, the neutral element of the multiplication operation in a Ring.</p> <p>(If the matrix is quadratic (which this method doesn't require, though), then multiplying this matrix with itself yields this same matrix again, and multiplying it with some other matrix leaves that other matrix unchanged!)</p> </li> <li>&quot;$latex_string = $matrix-&gt;as_latex( align=&gt; &quot;c&quot;, format =&gt; &quot;%s&quot;, name =&gt; &quot;&quot; );&quot; <p>This function returns the matrix as a LaTeX string. It takes a hash as an argument which is used to control the style of the output. The hash element &quot;align&quot; may be &quot;c&quot;,&quot;l&quot; or &quot;r&quot;, corresponding to center, left and right, respectively. The &quot;format&quot; element is a format string that is given to &quot;sprintf&quot; to control the style of number format, such a floating point or scientific notation. The &quot;name&quot; element can be used so that a LaTeX string of &quot;$name = &quot; is prepended to the string.</p> <p>Example:</p>  <pre>    my $a = Math::MatrixReal-&gt;new_from_cols([[ 1.234, 5.678, 9.1011],[1,2,3]] );
    print $a-&gt;as_latex( ( format =&gt; &quot;%.2f&quot;, align =&gt; &quot;l&quot;,name =&gt; &quot;A&quot; ) );
    Output:
    $A = $ $
    \left( \begin{array}{ll}
    1.23&amp;1.00 \\
    5.68&amp;2.00 \\
    9.10&amp;3.00
    \end{array} \right)
    $
    </pre> </li> <li>&quot;$yacas_string = $matrix-&gt;as_yacas( format =&gt; &quot;%s&quot;, name =&gt; &quot;&quot;, semi =&gt; 0 );&quot; <p>This function returns the matrix as a string that can be read by Yacas. It takes a hash as an an argument which controls the style of the output. The &quot;format&quot; element is a format string that is given to &quot;sprintf&quot; to control the style of number format, such a floating point or scientific notation. The &quot;name&quot; element can be used so that &quot;$name = &quot; is prepended to the string. The &lt;semi&gt; element can be set to 1 to that a semicolon is appended (so Matlab does not print out the matrix.)</p> <p>Example:</p>  <pre>    $a = Math::MatrixReal-&gt;new_from_cols([[ 1.234, 5.678, 9.1011],[1,2,3]] );
    print $a-&gt;as_yacas( ( format =&gt; &quot;%.2f&quot;, align =&gt; &quot;l&quot;,name =&gt; &quot;A&quot; ) );
    </pre> <p>Output:</p>  <pre>    A := {{1.23,1.00},{5.68,2.00},{9.10,3.00}}
    </pre> </li> <li>&quot;$matlab_string = $matrix-&gt;as_matlab( format =&gt; &quot;%s&quot;, name =&gt; &quot;&quot;, semi =&gt; 0 );&quot; <p>This function returns the matrix as a string that can be read by Matlab. It takes a hash as an an argument which controls the style of the output. The &quot;format&quot; element is a format string that is given to &quot;sprintf&quot; to control the style of number format, such a floating point or scientific notation. The &quot;name&quot; element can be used so that &quot;$name = &quot; is prepended to the string. The &lt;semi&gt; element can be set to 1 to that a semicolon is appended (so Matlab does not print out the matrix.)</p> <p>Example:</p>  <pre>        my $a = Math::MatrixReal-&gt;new_from_rows([[ 1.234, 5.678, 9.1011],[1,2,3]] );
        print $a-&gt;as_matlab( ( format =&gt; &quot;%.3f&quot;, name =&gt; &quot;A&quot;,semi =&gt; 1 ) );
    </pre> <p>Output: <br/> A = [ 1.234 5.678 9.101; <br/> 1.000 2.000 3.000];</p> </li> <li>&quot;$scilab_string = $matrix-&gt;as_scilab( format =&gt; &quot;%s&quot;, name =&gt; &quot;&quot;, semi =&gt; 0 );&quot; <p>This function is just an alias for &quot;as_matlab()&quot;, since both Scilab and Matlab have the same matrix format.</p> </li> <li>&quot;$minimum = Math::MatrixReal::min($number1,$number2);&quot; &quot;$minimum = Math::MatrixReal::min($matrix);&quot; &quot;&lt;$minimum = $matrix-&quot;min;&gt;&gt; <p>Returns the minimum of the two numbers &quot;&quot;number1&quot;&quot; and &quot;&quot;number2&quot;&quot; if called with two arguments, or returns the value of the smallest element of a matrix if called with one argument or as an object method.</p> </li> <li>&quot;$maximum = Math::MatrixReal::max($number1,$number2);&quot; &quot;$maximum = Math::MatrixReal::max($number1,$number2);&quot; &quot;$maximum = Math::MatrixReal::max($matrix);&quot; &quot;&lt;$maximum = $matrix-&quot;max;&gt;&gt; <p>Returns the maximum of the two numbers &quot;&quot;number1&quot;&quot; and &quot;&quot;number2&quot;&quot; if called with two arguments, or returns the value of the largest element of a matrix if called with one arguemnt or as on object method.</p> </li> <li>&quot;$minimal_cost_matrix = $cost_matrix-&gt;kleene();&quot; <p>Copies the matrix &quot;$cost_matrix&quot; (which has to be quadratic!) to a new matrix of the same size (i.e., &quot;clones&quot; the input matrix) and applies Kleene's algorithm to it.</p> <p>See <b>Math::Kleene</b>(3) for more details about this algorithm!</p> <p>The method returns an object reference to the new matrix.</p> <p>Matrix &quot;$cost_matrix&quot; is not changed by this method in any way.</p> </li> <li>&quot;($norm_matrix,$norm_vector) = $matrix-&gt;normalize($vector);&quot; <p>This method is used to improve the numerical stability when solving linear equation systems.</p> <p>Suppose you have a matrix &quot;A&quot; and a vector &quot;b&quot; and you want to find out a vector &quot;x&quot; so that &quot;A * x = b&quot;, i.e., the vector &quot;x&quot; which solves the equation system represented by the matrix &quot;A&quot; and the vector &quot;b&quot;.</p> <p>Applying this method to the pair (A,b) yields a pair (A',b') where each row has been divided by (the absolute value of) the greatest coefficient appearing in that row. So this coefficient becomes equal to &quot;1&quot; (or &quot;-1&quot;) in the new pair (A',b') (all others become smaller than one and greater than minus one).</p> <p>Note that this operation does not change the equation system itself because the same division is carried out on either side of the equation sign!</p> <p>The method requires a quadratic (!) matrix &quot;$matrix&quot; and a vector &quot;$vector&quot; for input (the vector must be a column vector with the same number of rows as the input matrix) and returns a list of two items which are object references to a new matrix and a new vector, in this order.</p> <p>The output matrix and vector are clones of the input matrix and vector to which the operation explained above has been applied.</p> <p>The input matrix and vector are not changed by this in any way.</p> <p>Example of how this method can affect the result of the methods to solve equation systems (explained immediately below following this method):</p> <p>Consider the following little program:</p>  <pre>  #!perl -w
  use Math::MatrixReal qw(new_from_string);
  $A = Math::MatrixReal-&gt;new_from_string(&lt;&lt;&quot;MATRIX&quot;);
  [  1   2   3  ]
  [  5   7  11  ]
  [ 23  19  13  ]
  MATRIX
  $b = Math::MatrixReal-&gt;new_from_string(&lt;&lt;&quot;MATRIX&quot;);
  [   0   ]
  [   1   ]
  [  29   ]
  MATRIX
  $LR = $A-&gt;decompose_LR();
  if (($dim,$x,$B) = $LR-&gt;solve_LR($b))
  {
      $test = $A * $x;
      print &quot;x = \n$x&quot;;
      print &quot;A * x = \n$test&quot;;
  }
  ($A_,$b_) = $A-&gt;normalize($b);
  $LR = $A_-&gt;decompose_LR();
  if (($dim,$x,$B) = $LR-&gt;solve_LR($b_))
  {
      $test = $A * $x;
      print &quot;x = \n$x&quot;;
      print &quot;A * x = \n$test&quot;;
  }
    </pre> <p>This will print:</p>  <pre>  x =
  [  1.000000000000E+00 ]
  [  1.000000000000E+00 ]
  [ -1.000000000000E+00 ]
  A * x =
  [  4.440892098501E-16 ]
  [  1.000000000000E+00 ]
  [  2.900000000000E+01 ]
  x =
  [  1.000000000000E+00 ]
  [  1.000000000000E+00 ]
  [ -1.000000000000E+00 ]
  A * x =
  [  0.000000000000E+00 ]
  [  1.000000000000E+00 ]
  [  2.900000000000E+01 ]
    </pre> <p>You can see that in the second example (where &quot;<b>normalize()</b>&quot; has been used), the result is &quot;better&quot;, i.e., more accurate!</p> </li> <li>&quot;$LR_matrix = $matrix-&gt;decompose_LR();&quot; <p>This method is needed to solve linear equation systems.</p> <p>Suppose you have a matrix &quot;A&quot; and a vector &quot;b&quot; and you want to find out a vector &quot;x&quot; so that &quot;A * x = b&quot;, i.e., the vector &quot;x&quot; which solves the equation system represented by the matrix &quot;A&quot; and the vector &quot;b&quot;.</p> <p>You might also have a matrix &quot;A&quot; and a whole bunch of different vectors &quot;b1&quot;..&quot;bk&quot; for which you need to find vectors &quot;x1&quot;..&quot;xk&quot; so that &quot;A * xi = bi&quot;, for &quot;i=1..k&quot;.</p> <p>Using Gaussian transformations (multiplying a row or column with a factor, swapping two rows or two columns and adding a multiple of one row or column to another), it is possible to decompose any matrix &quot;A&quot; into two triangular matrices, called &quot;L&quot; and &quot;R&quot; (for &quot;Left&quot; and &quot;Right&quot;).</p> <p>&quot;L&quot; has one's on the main diagonal (the elements (1,1), (2,2), (3,3) and so so), non-zero values to the left and below of the main diagonal and all zero's in the upper right half of the matrix.</p> <p>&quot;R&quot; has non-zero values on the main diagonal as well as to the right and above of the main diagonal and all zero's in the lower left half of the matrix, as follows:</p>  <pre>          [ 1 0 0 0 0 ]      [ x x x x x ]
          [ x 1 0 0 0 ]      [ 0 x x x x ]
      L = [ x x 1 0 0 ]  R = [ 0 0 x x x ]
          [ x x x 1 0 ]      [ 0 0 0 x x ]
          [ x x x x 1 ]      [ 0 0 0 0 x ]
    </pre> <p>Note that &quot;&quot;L * R&quot;&quot; is equivalent to matrix &quot;A&quot; in the sense that &quot;L * R * x = b &lt;==&gt; A * x = b&quot; for all vectors &quot;x&quot;, leaving out of account permutations of the rows and columns (these are taken care of &quot;magically&quot; by this module!) and numerical errors.</p> <p>Trick:</p> <p>Because we know that &quot;L&quot; has one's on its main diagonal, we can store both matrices together in the same array without information loss! I.e.,</p>  <pre>                 [ R R R R R ]
                 [ L R R R R ]
            LR = [ L L R R R ]
                 [ L L L R R ]
                 [ L L L L R ]
    </pre> <p>Beware, though, that &quot;LR&quot; and &quot;&quot;L * R&quot;&quot; are not the same!!!</p> <p>Note also that for the same reason, you cannot apply the method &quot;<b>normalize()</b>&quot; to an &quot;LR&quot; decomposition matrix. Trying to do so will yield meaningless rubbish!</p> <p>(You need to apply &quot;<b>normalize()</b>&quot; to each pair (Ai,bi) <b>BEFORE</b> decomposing the matrix &quot;Ai'&quot;!)</p> <p>Now what does all this help us in solving linear equation systems?</p> <p>It helps us because a triangular matrix is the next best thing that can happen to us besides a diagonal matrix (a matrix that has non-zero values only on its main diagonal - in which case the solution is trivial, simply divide &quot;&quot;b[i]&quot;&quot; by &quot;&quot;A[i,i]&quot;&quot; to get &quot;&quot;x[i]&quot;&quot;!).</p> <p>To find the solution to our problem &quot;&quot;A * x = b&quot;&quot;, we divide this problem in parts: instead of solving &quot;A * x = b&quot; directly, we first decompose &quot;A&quot; into &quot;L&quot; and &quot;R&quot; and then solve &quot;&quot;L * y = b&quot;&quot; and finally &quot;&quot;R * x = y&quot;&quot; (motto: divide and rule!).</p> <p>From the illustration above it is clear that solving &quot;&quot;L * y = b&quot;&quot; and &quot;&quot;R * x = y&quot;&quot; is straightforward: we immediately know that &quot;y[1] = b[1]&quot;. We then deduce swiftly that</p>  <pre>  y[2] = b[2] - L[2,1] * y[1]
    </pre> <p>(and we know &quot;&quot;y[1]&quot;&quot; by now!), that</p>  <pre>  y[3] = b[3] - L[3,1] * y[1] - L[3,2] * y[2]
    </pre> <p>and so on.</p> <p>Having effortlessly calculated the vector &quot;y&quot;, we now proceed to calculate the vector &quot;x&quot; in a similar fashion: we see immediately that &quot;x[n] = y[n] / R[n,n]&quot;. It follows that</p>  <pre>  x[n-1] = ( y[n-1] - R[n-1,n] * x[n] ) / R[n-1,n-1]
    </pre> <p>and</p>  <pre>  x[n-2] = ( y[n-2] - R[n-2,n-1] * x[n-1] - R[n-2,n] * x[n] )
           / R[n-2,n-2]
    </pre> <p>and so on.</p> <p>You can see that - especially when you have many vectors &quot;b1&quot;..&quot;bk&quot; for which you are searching solutions to &quot;A * xi = bi&quot; - this scheme is much more efficient than a straightforward, &quot;brute force&quot; approach.</p> <p>This method requires a quadratic matrix as its input matrix.</p> <p>If you don't have that many equations, fill up with zero's (i.e., do nothing to fill the superfluous rows if it's a &quot;fresh&quot; matrix, i.e., a matrix that has been created with &quot;<b>new()</b>&quot; or &quot;<b>shadow()</b>&quot;).</p> <p>The method returns an object reference to a new matrix containing the matrices &quot;L&quot; and &quot;R&quot;.</p> <p>The input matrix is not changed by this method in any way.</p> <p>Note that you can &quot;<b>copy()</b>&quot; or &quot;<b>clone()</b>&quot; the result of this method without losing its &quot;magical&quot; properties (for instance concerning the hidden permutations of its rows and columns).</p> <p>However, as soon as you are applying any method that alters the contents of the matrix, its &quot;magical&quot; properties are stripped off, and the matrix immediately reverts to an &quot;ordinary&quot; matrix (with the values it just happens to contain at that moment, be they meaningful as an ordinary matrix or not!).</p> </li> <li>&quot;($dimension,$x_vector,$base_matrix) = $LR_matrix&quot;&quot;-&gt;&quot;&quot;solve_LR($b_vector);&quot; <p>Use this method to actually solve an equation system.</p> <p>Matrix &quot;$LR_matrix&quot; must be a (quadratic) matrix returned by the method &quot;<b>decompose_LR()</b>&quot;, the LR decomposition matrix of the matrix &quot;A&quot; of your equation system &quot;A * x = b&quot;.</p> <p>The input vector &quot;$b_vector&quot; is the vector &quot;b&quot; in your equation system &quot;A * x = b&quot;, which must be a column vector and have the same number of rows as the input matrix &quot;$LR_matrix&quot;.</p> <p>The method returns a list of three items if a solution exists or an empty list otherwise (!).</p> <p>Therefore, you should always use this method like this:</p>  <pre>  if ( ($dim,$x_vec,$base) = $LR-&gt;solve_LR($b_vec) )
  {
      # do something with the solution...
  }
  else
  {
      # do something with the fact that there is no solution...
  }
    </pre> <p>The three items returned are: the dimension &quot;$dimension&quot; of the solution space (which is zero if only one solution exists, one if the solution is a straight line, two if the solution is a plane, and so on), the solution vector &quot;$x_vector&quot; (which is the vector &quot;x&quot; of your equation system &quot;A * x = b&quot;) and a matrix &quot;$base_matrix&quot; representing a base of the solution space (a set of vectors which put up the solution space like the spokes of an umbrella).</p> <p>Only the first &quot;$dimension&quot; columns of this base matrix actually contain entries, the remaining columns are all zero.</p> <p>Now what is all this stuff with that &quot;base&quot; good for?</p> <p>The output vector &quot;x&quot; is <b>ALWAYS</b> a solution of your equation system &quot;A * x = b&quot;.</p> <p>But also any vector &quot;$vector&quot;</p>  <pre>  $vector = $x_vector-&gt;clone();
  $machine_infinity = 1E+99; # or something like that
  for ( $i = 1; $i &lt;= $dimension; $i++ )
  {
      $vector += rand($machine_infinity) * $base_matrix-&gt;column($i);
  }
    </pre> <p>is a solution to your problem &quot;A * x = b&quot;, i.e., if &quot;$A_matrix&quot; contains your matrix &quot;A&quot;, then</p>  <pre>  print abs( $A_matrix * $vector - $b_vector ), &quot;\n&quot;;
    </pre> <p>should print a number around 1E-16 or so!</p> <p>By the way, note that you can actually calculate those vectors &quot;$vector&quot; a little more efficient as follows:</p>  <pre>  $rand_vector = $x_vector-&gt;shadow();
  $machine_infinity = 1E+99; # or something like that
  for ( $i = 1; $i &lt;= $dimension; $i++ )
  {
      $rand_vector-&gt;assign($i,1, rand($machine_infinity) );
  }
  $vector = $x_vector + ( $base_matrix * $rand_vector );
    </pre> <p>Note that the input matrix and vector are not changed by this method in any way.</p> </li> <li>&quot;$inverse_matrix = $LR_matrix-&gt;invert_LR();&quot; <p>Use this method to calculate the inverse of a given matrix &quot;$LR_matrix&quot;, which must be a (quadratic) matrix returned by the method &quot;<b>decompose_LR()</b>&quot;.</p> <p>The method returns an object reference to a new matrix of the same size as the input matrix containing the inverse of the matrix that you initially fed into &quot;<b>decompose_LR()</b>&quot; <b>IF THE INVERSE EXISTS</b>, or an empty list otherwise.</p> <p>Therefore, you should always use this method in the following way:</p>  <pre>  if ( $inverse_matrix = $LR-&gt;invert_LR() )
  {
      # do something with the inverse matrix...
  }
  else
  {
      # do something with the fact that there is no inverse matrix...
  }
    </pre> <p>Note that by definition (disregarding numerical errors), the product of the initial matrix and its inverse (or vice-versa) is always a matrix containing one's on the main diagonal (elements (1,1), (2,2), (3,3) and so on) and zero's elsewhere.</p> <p>The input matrix is not changed by this method in any way.</p> </li> <li>&quot;$condition = $matrix-&gt;condition($inverse_matrix);&quot; <p>In fact this method is just a shortcut for</p>  <pre>  abs($matrix) * abs($inverse_matrix)
    </pre> <p>Both input matrices must be quadratic and have the same size, and the result is meaningful only if one of them is the inverse of the other (for instance, as returned by the method &quot;<b>invert_LR()</b>&quot;).</p> <p>The number returned is a measure of the &quot;condition&quot; of the given matrix &quot;$matrix&quot;, i.e., a measure of the numerical stability of the matrix.</p> <p>This number is always positive, and the smaller its value, the better the condition of the matrix (the better the stability of all subsequent computations carried out using this matrix).</p> <p>Numerical stability means for example that if</p>  <pre>  abs( $vec_correct - $vec_with_error ) &lt; $epsilon
    </pre> <p>holds, there must be a &quot;$delta&quot; which doesn't depend on the vector &quot;$vec_correct&quot; (nor &quot;$vec_with_error&quot;, by the way) so that</p>  <pre>  abs( $matrix * $vec_correct - $matrix * $vec_with_error ) &lt; $delta
    </pre> <p>also holds.</p> </li> <li>&quot;$determinant = $LR_matrix-&gt;det_LR();&quot; <p>Calculates the determinant of a matrix, whose LR decomposition matrix &quot;$LR_matrix&quot; must be given (which must be a (quadratic) matrix returned by the method &quot;<b>decompose_LR()</b>&quot;).</p> <p>In fact the determinant is a by-product of the LR decomposition: It is (in principle, that is, except for the sign) simply the product of the elements on the main diagonal (elements (1,1), (2,2), (3,3) and so on) of the LR decomposition matrix.</p> <p>(The sign is taken care of &quot;magically&quot; by this module)</p> </li> <li>&quot;$order = $LR_matrix-&gt;order_LR();&quot; <p>Calculates the order (called &quot;Rang&quot; in German) of a matrix, whose LR decomposition matrix &quot;$LR_matrix&quot; must be given (which must be a (quadratic) matrix returned by the method &quot;<b>decompose_LR()</b>&quot;).</p> <p>This number is a measure of the number of linear independent row and column vectors (= number of linear independent equations in the case of a matrix representing an equation system) of the matrix that was initially fed into &quot;<b>decompose_LR()</b>&quot;.</p> <p>If &quot;n&quot; is the number of rows and columns of the (quadratic!) matrix, then &quot;n - order&quot; is the dimension of the solution space of the associated equation system.</p> </li> <li>&quot;$rank = $LR_matrix-&gt;rank_LR();&quot; <p>This is an alias for the &quot;order_LR()&quot; function. The &quot;order&quot; is usually called the &quot;rank&quot; in the United States.</p> </li> <li>&quot;$scalar_product = $vector1-&gt;scalar_product($vector2);&quot; <p>Returns the scalar product of vector &quot;$vector1&quot; and vector &quot;$vector2&quot;.</p> <p>Both vectors must be column vectors (i.e., a matrix having several rows but only one column).</p> <p>This is a (more efficient!) shortcut for</p>  <pre>  $temp           = ~$vector1 * $vector2;
  $scalar_product =  $temp-&gt;element(1,1);
    </pre> <p>or the sum &quot;i=1..n&quot; of the products &quot;vector1[i] * vector2[i]&quot;.</p> <p>Provided none of the two input vectors is the null vector, then the two vectors are orthogonal, i.e., have an angle of 90 degrees between them, exactly when their scalar product is zero, and vice-versa.</p> </li> <li>&quot;$vector_product = $vector1-&gt;vector_product($vector2);&quot; <p>Returns the vector product of vector &quot;$vector1&quot; and vector &quot;$vector2&quot;.</p> <p>Both vectors must be column vectors (i.e., a matrix having several rows but only one column).</p> <p>Currently, the vector product is only defined for 3 dimensions (i.e., vectors with 3 rows); all other vectors trigger an error message.</p> <p>In 3 dimensions, the vector product of two vectors &quot;x&quot; and &quot;y&quot; is defined as</p>  <pre>              |  x[1]  y[1]  e[1]  |
  determinant |  x[2]  y[2]  e[2]  |
              |  x[3]  y[3]  e[3]  |
    </pre> <p>where the &quot;&quot;x[i]&quot;&quot; and &quot;&quot;y[i]&quot;&quot; are the components of the two vectors &quot;x&quot; and &quot;y&quot;, respectively, and the &quot;&quot;e[i]&quot;&quot; are unity vectors (i.e., vectors with a length equal to one) with a one in row &quot;i&quot; and zero's elsewhere (this means that you have numbers and vectors as elements in this matrix!).</p> <p>This determinant evaluates to the rather simple formula</p>  <pre>  z[1] = x[2] * y[3] - x[3] * y[2]
  z[2] = x[3] * y[1] - x[1] * y[3]
  z[3] = x[1] * y[2] - x[2] * y[1]
    </pre> <p>A characteristic property of the vector product is that the resulting vector is orthogonal to both of the input vectors (if neither of both is the null vector, otherwise this is trivial), i.e., the scalar product of each of the input vectors with the resulting vector is always zero.</p> </li> <li>&quot;$length = $vector-&gt;length();&quot; <p>This is actually a shortcut for</p>  <pre>  $length = sqrt( $vector-&gt;scalar_product($vector) );
    </pre> <p>and returns the length of a given column or row vector &quot;$vector&quot;.</p> <p>Note that the &quot;length&quot; calculated by this method is in fact the &quot;two&quot;-norm (also know as the Euclidean norm) of a vector &quot;$vector&quot;!</p> <p>The general definition for norms of vectors is the following:</p>  <pre>  sub vector_norm
  {
      croak &quot;Usage: \$norm = \$vector-&gt;vector_norm(\$n);&quot;
        if (@_ != 2);
      my($vector,$n) = @_;
      my($rows,$cols) = ($vector-&gt;[1],$vector-&gt;[2]);
      my($k,$comp,$sum);
      croak &quot;Math::MatrixReal::vector_norm(): vector is not a column vector&quot;
        unless ($cols == 1);
      croak &quot;Math::MatrixReal::vector_norm(): norm index must be &gt; 0&quot;
        unless ($n &gt; 0);
      croak &quot;Math::MatrixReal::vector_norm(): norm index must be integer&quot;
        unless ($n == int($n));
      $sum = 0;
      for ( $k = 0; $k &lt; $rows; $k++ )
      {
          $comp = abs( $vector-&gt;[0][$k][0] );
          $sum += $comp ** $n;
      }
      return( $sum ** (1 / $n) );
  }
    </pre> <p>Note that the case &quot;n = 1&quot; is the &quot;one&quot;-norm for matrices applied to a vector, the case &quot;n = 2&quot; is the euclidian norm or length of a vector, and if &quot;n&quot; goes to infinity, you have the &quot;infinity&quot;- or &quot;maximum&quot;-norm for matrices applied to a vector!</p> </li> <li>&quot;$xn_vector = $matrix-&gt;&quot;&quot;solve_GSM($x0_vector,$b_vector,$epsilon);&quot;</li> <li>&quot;$xn_vector = $matrix-&gt;&quot;&quot;solve_SSM($x0_vector,$b_vector,$epsilon);&quot;</li> <li>&quot;$xn_vector = $matrix-&gt;&quot;&quot;solve_RM($x0_vector,$b_vector,$weight,$epsilon);&quot; <p>In some cases it might not be practical or desirable to solve an equation system &quot;&quot;A * x = b&quot;&quot; using an analytical algorithm like the &quot;<b>decompose_LR()</b>&quot; and &quot;<b>solve_LR()</b>&quot; method pair.</p> <p>In fact in some cases, due to the numerical properties (the &quot;condition&quot;) of the matrix &quot;A&quot;, the numerical error of the obtained result can be greater than by using an approximative (iterative) algorithm like one of the three implemented here.</p> <p>All three methods, GSM (&quot;Global Step Method&quot; or &quot;Gesamtschrittverfahren&quot;), SSM (&quot;Single Step Method&quot; or &quot;Einzelschrittverfahren&quot;) and RM (&quot;Relaxation Method&quot; or &quot;Relaxationsverfahren&quot;), are fix-point iterations, that is, can be described by an iteration function &quot;&quot;x(t+1) = Phi( x(t) )&quot;&quot; which has the property:</p>  <pre>  Phi(x)  =  x    &lt;==&gt;    A * x  =  b
    </pre> <p>We can define &quot;Phi(x)&quot; as follows:</p>  <pre>  Phi(x)  :=  ( En - A ) * x  +  b
    </pre> <p>where &quot;En&quot; is a matrix of the same size as &quot;A&quot; (&quot;n&quot; rows and columns) with one's on its main diagonal and zero's elsewhere.</p> <p>This function has the required property.</p> <p>Proof:</p>  <pre>           A * x        =   b
  &lt;==&gt;  -( A * x )      =  -b
  &lt;==&gt;  -( A * x ) + x  =  -b + x
  &lt;==&gt;  -( A * x ) + x + b  =  x
  &lt;==&gt;  x - ( A * x ) + b  =  x
  &lt;==&gt;  ( En - A ) * x + b  =  x
    </pre> <p>This last step is true because</p>  <pre>  x[i] - ( a[i,1] x[1] + ... + a[i,i] x[i] + ... + a[i,n] x[n] ) + b[i]
    </pre> <p>is the same as</p>  <pre>  ( -a[i,1] x[1] + ... + (1 - a[i,i]) x[i] + ... + -a[i,n] x[n] ) + b[i]
    </pre> <p>qed</p> <p>Note that actually solving the equation system &quot;&quot;A * x = b&quot;&quot; means to calculate</p>  <pre>        a[i,1] x[1] + ... + a[i,i] x[i] + ... + a[i,n] x[n]  =  b[i]
  &lt;==&gt;  a[i,i] x[i]  =
        b[i]
        - ( a[i,1] x[1] + ... + a[i,i] x[i] + ... + a[i,n] x[n] )
        + a[i,i] x[i]
  &lt;==&gt;  x[i]  =
        ( b[i]
            - ( a[i,1] x[1] + ... + a[i,i] x[i] + ... + a[i,n] x[n] )
            + a[i,i] x[i]
        ) / a[i,i]
  &lt;==&gt;  x[i]  =
        ( b[i] -
            ( a[i,1] x[1] + ... + a[i,i-1] x[i-1] +
              a[i,i+1] x[i+1] + ... + a[i,n] x[n] )
        ) / a[i,i]
    </pre> <p>There is one major restriction, though: a fix-point iteration is guaranteed to converge only if the first derivative of the iteration function has an absolute value less than one in an area around the point &quot;x(*)&quot; for which &quot;&quot;Phi( x(*) ) = x(*)&quot;&quot; is to be true, and if the start vector &quot;x(0)&quot; lies within that area!</p> <p>This is best verified graphically, which unfortunately is impossible to do in this textual documentation!</p> <p>See literature on Numerical Analysis for details!</p> <p>In our case, this restriction translates to the following three conditions:</p> <p>There must exist a norm so that the norm of the matrix of the iteration function, &quot;( En - A )&quot;, has a value less than one, the matrix &quot;A&quot; may not have any zero value on its main diagonal and the initial vector &quot;x(0)&quot; must be &quot;good enough&quot;, i.e., &quot;close enough&quot; to the solution &quot;x(*)&quot;.</p> <p>(Remember school math: the first derivative of a straight line given by &quot;&quot;y = a * x + b&quot;&quot; is &quot;a&quot;!)</p> <p>The three methods expect a (quadratic!) matrix &quot;$matrix&quot; as their first argument, a start vector &quot;$x0_vector&quot;, a vector &quot;$b_vector&quot; (which is the vector &quot;b&quot; in your equation system &quot;&quot;A * x = b&quot;&quot;), in the case of the &quot;Relaxation Method&quot; (&quot;RM&quot;), a real number &quot;$weight&quot; best between zero and two, and finally an error limit (real number) &quot;$epsilon&quot;.</p> <p>(Note that the weight &quot;$weight&quot; used by the &quot;Relaxation Method&quot; (&quot;RM&quot;) is <b>NOT</b> checked to lie within any reasonable range!)</p> <p>The three methods first test the first two conditions of the three conditions listed above and return an empty list if these conditions are not fulfilled.</p> <p>Therefore, you should always test their return value using some code like:</p>  <pre>  if ( $xn_vector = $A_matrix-&gt;solve_GSM($x0_vector,$b_vector,1E-12) )
  {
      # do something with the solution...
  }
  else
  {
      # do something with the fact that there is no solution...
  }
    </pre> <p>Otherwise, they iterate until &quot;abs( Phi(x) - x ) &lt; epsilon&quot;.</p> <p>(Beware that theoretically, infinite loops might result if the starting vector is too far &quot;off&quot; the solution! In practice, this shouldn't be a problem. Anyway, you can always press &lt;ctrl-C&gt; if you think that the iteration takes too long!)</p> <p>The difference between the three methods is the following:</p> <p>In the &quot;Global Step Method&quot; (&quot;GSM&quot;), the new vector &quot;&quot;x(t+1)&quot;&quot; (called &quot;y&quot; here) is calculated from the vector &quot;x(t)&quot; (called &quot;x&quot; here) according to the formula:</p>  <pre>  y[i] =
  ( b[i]
      - ( a[i,1] x[1] + ... + a[i,i-1] x[i-1] +
          a[i,i+1] x[i+1] + ... + a[i,n] x[n] )
  ) / a[i,i]
    </pre> <p>In the &quot;Single Step Method&quot; (&quot;SSM&quot;), the components of the vector &quot;&quot;x(t+1)&quot;&quot; which have already been calculated are used to calculate the remaining components, i.e.</p>  <pre>  y[i] =
  ( b[i]
      - ( a[i,1] y[1] + ... + a[i,i-1] y[i-1] +  # note the &quot;y[]&quot;!
          a[i,i+1] x[i+1] + ... + a[i,n] x[n] )  # note the &quot;x[]&quot;!
  ) / a[i,i]
    </pre> <p>In the &quot;Relaxation method&quot; (&quot;RM&quot;), the components of the vector &quot;&quot;x(t+1)&quot;&quot; are calculated by &quot;mixing&quot; old and new value (like cold and hot water), and the weight &quot;$weight&quot; determines the &quot;aperture&quot; of both the &quot;hot water tap&quot; as well as of the &quot;cold water tap&quot;, according to the formula:</p>  <pre>  y[i] =
  ( b[i]
      - ( a[i,1] y[1] + ... + a[i,i-1] y[i-1] +  # note the &quot;y[]&quot;!
          a[i,i+1] x[i+1] + ... + a[i,n] x[n] )  # note the &quot;x[]&quot;!
  ) / a[i,i]
  y[i] = weight * y[i] + (1 - weight) * x[i]
    </pre> <p>Note that the weight &quot;$weight&quot; should be greater than zero and less than two (!).</p> <p>The three methods are supposed to be of different efficiency. Experiment!</p> <p>Remember that in most cases, it is probably advantageous to first &quot;<b>normalize()</b>&quot; your equation system prior to solving it!</p> </li>
</ul> <h2>OVERLOADED OPERATORS</h2> <h3>SYNOPSIS</h3>
<ul> <li>Unary operators: <p>&quot;&quot;-&quot;&quot;, &quot;&quot;~&quot;&quot;, &quot;&quot;abs&quot;&quot;, &quot;test&quot;, &quot;&quot;!&quot;&quot;, '&quot;&quot;'</p> </li> <li>Binary operators: <p>&quot;&quot;.&quot;&quot;</p> <p>Binary (arithmetic) operators:</p> <p>&quot;&quot;+&quot;&quot;, &quot;&quot;-&quot;&quot;, &quot;&quot;*&quot;&quot;, &quot;&quot;**&quot;&quot;, &quot;&quot;+=&quot;&quot;, &quot;&quot;-=&quot;&quot;, &quot;&quot;*=&quot;&quot;, &quot;&quot;/=&quot;&quot;,&quot;&quot;**=&quot;&quot;</p> </li> <li>Binary (relational) operators: <p>&quot;&quot;==&quot;&quot;, &quot;&quot;!=&quot;&quot;, &quot;&quot;&lt;&quot;&quot;, &quot;&quot;&lt;=&quot;&quot;, &quot;&quot;&gt;&quot;&quot;, &quot;&quot;&gt;=&quot;&quot;</p> <p>&quot;&quot;eq&quot;&quot;, &quot;&quot;ne&quot;&quot;, &quot;&quot;lt&quot;&quot;, &quot;&quot;le&quot;&quot;, &quot;&quot;gt&quot;&quot;, &quot;&quot;ge&quot;&quot;</p> <p>Note that the latter (&quot;&quot;eq&quot;&quot;, &quot;&quot;ne&quot;&quot;, ... ) are just synonyms of the former (&quot;&quot;==&quot;&quot;, &quot;&quot;!=&quot;&quot;, ... ), defined for convenience only.</p> </li>
</ul> <h3>DESCRIPTION</h3>
<dl> 
<dt>'.'</dt> 
<dd>Concatenation <p>Returns the two matrices concatenated side by side.</p> <p>Example: 	$c = $a . $b;</p> <p>For example, if</p>  <pre>        $a=[ 1 2 ]   $b=[ 5 6 ]         
           [ 3 4 ]      [ 7 8 ]         
then
        $c=[ 1 2 5 6 ]
           [ 3 4 7 8 ]
    </pre> <p>Note that only matrices with the same number of rows may be concatenated.</p> </dd> 
<dt>'-'</dt> 
<dd>Unary minus <p>Returns the negative of the given matrix, i.e., the matrix with all elements multiplied with the factor &quot;-1&quot;.</p> <p>Example:</p>  <pre>    $matrix = -$matrix;
    </pre> </dd> 
<dt>'~'</dt> 
<dd>Transposition <p>Returns the transposed of the given matrix.</p> <p>Examples:</p>  <pre>    $temp = ~$vector * $vector;
    $length = sqrt( $temp-&gt;element(1,1) );
    if (~$matrix == $matrix) { # matrix is symmetric ... }
    </pre> </dd> 
<dt>abs</dt> 
<dd>Norm <p>Returns the &quot;one&quot;-Norm of the given matrix.</p> <p>Example:</p>  <pre>    $error = abs( $A * $x - $b );
    </pre> </dd> 
<dt>test</dt> 
<dd>Boolean test <p>Tests whether there is at least one non-zero element in the matrix.</p> <p>Example:</p>  <pre>    if ($xn_vector) { # result of iteration is not zero ... }
    </pre> </dd> 
<dt>'!'</dt> 
<dd>Negated boolean test <p>Tests whether the matrix contains only zero's.</p> <p>Examples:</p>  <pre>    if (! $b_vector) { # heterogenous equation system ... }
    else             { # homogenous equation system ... }
    unless ($x_vector) { # not the null-vector! }
    </pre> </dd> 
<dt>'&quot;&quot;&quot;&quot;'</dt> 
<dd>&quot;Stringify&quot; operator <p>Converts the given matrix into a string.</p> <p>Uses scientific representation to keep precision loss to a minimum in case you want to read this string back in again later with &quot;<b>new_from_string()</b>&quot;.</p> <p>By default a 13-digit mantissa and a 20-character field for each element is used so that lines will wrap nicely on an 80-column screen.</p> <p>Examples:</p>  <pre>    $matrix = Math::MatrixReal-&gt;new_from_string(&lt;&lt;&quot;MATRIX&quot;);
    [ 1  0 ]
    [ 0 -1 ]
    MATRIX
    print &quot;$matrix&quot;;
    [  1.000000000000E+00  0.000000000000E+00 ]
    [  0.000000000000E+00 -1.000000000000E+00 ]
    $string = &quot;$matrix&quot;;
    $test = Math::MatrixReal-&gt;new_from_string($string);
    if ($test == $matrix) { print &quot;:-)\n&quot;; } else { print &quot;:-(\n&quot;; }
    </pre> </dd> 
<dt>'+'</dt> 
<dd>Addition <p>Returns the sum of the two given matrices.</p> <p>Examples:</p>  <pre>    $matrix_S = $matrix_A + $matrix_B;
    $matrix_A += $matrix_B;
    </pre> </dd> 
<dt>'-'</dt> 
<dd>Subtraction <p>Returns the difference of the two given matrices.</p> <p>Examples:</p>  <pre>    $matrix_D = $matrix_A - $matrix_B;
    $matrix_A -= $matrix_B;
    </pre> <p>Note that this is the same as:</p>  <pre>    $matrix_S = $matrix_A + -$matrix_B;
    $matrix_A += -$matrix_B;
    </pre> <p>(The latter are less efficient, though)</p> </dd> 
<dt>'*'</dt> 
<dd>Multiplication <p>Returns the matrix product of the two given matrices or the product of the given matrix and scalar factor.</p> <p>Examples:</p>  <pre>    $matrix_P = $matrix_A * $matrix_B;
    $matrix_A *= $matrix_B;
    $vector_b = $matrix_A * $vector_x;
    $matrix_B = -1 * $matrix_A;
    $matrix_B = $matrix_A * -1;
    $matrix_A *= -1;
    </pre> </dd> 
<dt>'/'</dt> 
<dd>Division <p>Currently a shortcut for doing $a * $b ** -1 is $a / $b, which works for square matrices. One can also use 1/$a .</p> </dd> 
<dt>'**'</dt> 
<dd>Exponentiation <p>Returns the matrix raised to an integer power. If 0 is passed, the identity matrix is returned. If a negative integer is passed, it computes the inverse (if it exists) and then raised the inverse to the absolute value of the integer. The matrix must be quadratic.</p> <p>Examples:</p>  <pre>    $matrix2 = $matrix ** 2;
    $matrix **= 2;
    $inv2 = $matrix ** -2;
    $ident = $matrix ** 0;
    </pre> </dd> 
<dt>'=='</dt> 
<dd>Equality <p>Tests two matrices for equality.</p> <p>Example:</p>  <pre>    if ( $A * $x == $b ) { print &quot;EUREKA!\n&quot;; }
    </pre> <p>Note that in most cases, due to numerical errors (due to the finite precision of computer arithmetics), it is a bad idea to compare two matrices or vectors this way.</p> <p>Better use the norm of the difference of the two matrices you want to compare and compare that norm with a small number, like this:</p>  <pre>    if ( abs( $A * $x - $b ) &lt; 1E-12 ) { print &quot;BINGO!\n&quot;; }
    </pre> </dd> 
<dt>'!='</dt> 
<dd>Inequality <p>Tests two matrices for inequality.</p> <p>Example:</p>  <pre>    while ($x0_vector != $xn_vector) { # proceed with iteration ... }
    </pre> <p>(Stops when the iteration becomes stationary)</p> <p>Note that (just like with the '==' operator), it is usually a bad idea to compare matrices or vectors this way. Compare the norm of the difference of the two matrices with a small number instead.</p> </dd> 
<dt>'&lt;'</dt> 
<dd>Less than <p>Examples:</p>  <pre>    if ( $matrix1 &lt; $matrix2 ) { # ... }
    if ( $vector &lt; $epsilon ) { # ... }
    if ( 1E-12 &lt; $vector ) { # ... }
    if ( $A * $x - $b &lt; 1E-12 ) { # ... }
    </pre> <p>These are just shortcuts for saying:</p>  <pre>    if ( abs($matrix1) &lt; abs($matrix2) ) { # ... }
    if ( abs($vector) &lt; abs($epsilon) ) { # ... }
    if ( abs(1E-12) &lt; abs($vector) ) { # ... }
    if ( abs( $A * $x - $b ) &lt; abs(1E-12) ) { # ... }
    </pre> <p>Uses the &quot;one&quot;-norm for matrices and Perl's built-in &quot;<b>abs()</b>&quot; for scalars.</p> </dd> 
<dt>'&lt;='</dt> 
<dd>Less than or equal <p>As with the '&lt;' operator, this is just a shortcut for the same expression with &quot;<b>abs()</b>&quot; around all arguments.</p> <p>Example:</p>  <pre>    if ( $A * $x - $b &lt;= 1E-12 ) { # ... }
    </pre> <p>which in fact is the same as:</p>  <pre>    if ( abs( $A * $x - $b ) &lt;= abs(1E-12) ) { # ... }
    </pre> <p>Uses the &quot;one&quot;-norm for matrices and Perl's built-in &quot;<b>abs()</b>&quot; for scalars.</p> </dd> 
<dt>'&gt;'</dt> 
<dd>Greater than <p>As with the '&lt;' and '&lt;=' operator, this</p>  <pre>    if ( $xn - $x0 &gt; 1E-12 ) { # ... }
    </pre> <p>is just a shortcut for:</p>  <pre>    if ( abs( $xn - $x0 ) &gt; abs(1E-12) ) { # ... }
    </pre> <p>Uses the &quot;one&quot;-norm for matrices and Perl's built-in &quot;<b>abs()</b>&quot; for scalars.</p> </dd> 
<dt>'&gt;='</dt> 
<dd>Greater than or equal <p>As with the '&lt;', '&lt;=' and '&gt;' operator, the following</p>  <pre>    if ( $LR &gt;= $A ) { # ... }
    </pre> <p>is simply a shortcut for:</p>  <pre>    if ( abs($LR) &gt;= abs($A) ) { # ... }
    </pre> <p>Uses the &quot;one&quot;-norm for matrices and Perl's built-in &quot;<b>abs()</b>&quot; for scalars.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::VectorReal, Math::PARI, Math::MatrixBool, Math::Vec, DFA::Kleene, Math::Kleene, Set::IntegerRange, Set::IntegerFast .</p> <h2>VERSION</h2>
<p>This man page documents Math::MatrixReal version 2.13</p>
<p>The latest code can be found at https://github.com/leto/math--matrixreal .</p> <h2>AUTHORS</h2>
<p>Steffen Beyer &lt;sb@engelschall.com&gt;, Rodolphe Ortalo &lt;ortalo@laas.fr&gt;, Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt;.</p>
<p>Currently maintained by Jonathan &quot;Duke&quot; Leto, send all bugs/patches to Github Issues: https://github.com/leto/math--matrixreal/issues</p> <h2>CREDITS</h2>
<p>Many thanks to Prof. Pahlings for stoking the fire of my enthusiasm for Algebra and Linear Algebra at the university (RWTH Aachen, Germany), and to Prof. Esser and his assistant, Mr. Jarausch, for their fascinating lectures in Numerical Analysis!</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-2016 by various authors including the original developer Steffen Beyer, Rodolphe Ortalo, the current maintainer Jonathan &quot;Duke&quot; Leto and all the wonderful people in the AUTHORS file. All rights reserved.</p> <h2>LICENSE AGREEMENT</h2>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself. Fuck yeah.</p>
