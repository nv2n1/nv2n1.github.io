---
title: "Math::GSL::Matrix(3)"
name: "math-gsl-matrix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-matrix/"
description: "Math::GSL::Matrix – Mathematical functions concerning Matrices"
---

<p>Math::GSL::Matrix – Mathematical functions concerning Matrices</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Matrix qw/:all/;
    my $matrix1 = Math::GSL::Matrix-&gt;new(5,5);  # OO interface
    my $matrix2 = $matrix1 + 4;                 # You can add or subtract values or matrices to OO matrices
    my $matrix3 = $matrix1 - 4;
    my $matrix4 = $matrix2 + $matrix1;
    my $matrix5 = $matrix2 . $matrix1;          # This is a scalar product, it simply multiply each element
                                                # with the element of $matrix1 that have the same position
                                                # See Math::GSL::BLAS if you want scalar product
    my $matrix6 = $matrix2 . 8;                 # Multiply every elements of $matrix2 by 8
    my $matrix7 = $matrix2 * $matrix1;          # scalar product of two matrices
    if($matrix1 == $matrix4) ...
    if($matrix1 != $matrix3) ...
    my $matrix8 = gsl_matrix_alloc(5,5);        # standard interface</code></pre><h2>DESCRIPTION</h2>
<p>This module is part of the Math::GSL distribution. It defines a Perl insterface to GNU Scientific Library matrices.</p>
<p>There are two different (but not exclusive) ways to use this module: using the OO API, built manually over the GSL functions, or using directly the functions defined by GSL library.</p> <h2>OBJECT ORIENTED API</h2> <h3>Constructor</h3>
<p><i>Math::GSL::Matrix-&gt;</i><b><i>new()</i></b></p>
<p>Creates a new Matrix of the given size.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(10,10);
</pre>
<p>If by any chance you already have a gsl_matrix and want to &quot;objectify&quot; it, you can use the following constructor:</p>

<pre>    my $m = gsl_matrix_alloc(10, 20);
    # ... something
    my $matrix = Math::GSL::Matrix-&gt;new($m);
</pre>
<p>Note that $m is <b>NOT</b> copied. The new object will just refer to the old gsl_matrix.</p> <h3>Getters</h3>
<p><b><i>raw()</i></b><i></i></p>
<p>Get the underlying GSL matrix object created by SWIG, useful for using gsl_matrix_* functions which do not have an OO counterpart.</p>

<pre>    my $matrix     = Math::GSL::Matrix-&gt;new(3,3);
    my $gsl_matrix = $matrix-&gt;raw;
    my $stuff      = gsl_matrix_get($gsl_matrix, 1, 2);
</pre>
<p><b><i>dim()</i></b><i></i></p>
<p>Returns the number of rows and columns in a matrix as an array.</p>

<pre>   my ($rows, $cols) = $matrix-&gt;dim;
</pre>
<p>Basically a shortcut to &quot;rows&quot; and &quot;cols&quot; methods.</p>
<p><b><i>rows()</i></b><i></i></p>
<p>Returns the number of rows in the matrix.</p>

<pre>    my $rows = $matrix-&gt;rows;
</pre>
<p><b><i>cols()</i></b><i></i></p>
<p>Returns the number of columns in the matrix.</p>

<pre>    my $cols = $matrix-&gt;cols;
</pre>
<p><b><i>as_list()</i></b><i></i></p>
<p>Get the contents of a Math::GSL::Matrix object as a Perl list.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    ...
    my @matrix = $matrix-&gt;as_list;
</pre>
<p><b><i>as_vector()</i></b><i></i></p>
<p>Returns a 1xN or Nx1 matrix as a Math::GSL::Vector object. Dies if called on a matrix that is not a single row or column. Useful for turning the output of col() or row() into a vector, like so:</p>

<pre>    my $vector1 = $matrix-&gt;col(0)-&gt;as_vector;
    my $vector2 = $matrix-&gt;row(1)-&gt;as_vector;
</pre>
<p><b><i>get_elem()</i></b><i></i></p>
<p>Returns an element of a matrix.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    ...
    my $middle = $matrix-&gt;get_elem(1,1);
</pre>
<p><b>NOTE:</b> just like any other method on this module, rows and arrays start with indice 0.</p>
<p><b><i>row()</i></b><i></i></p>
<p>Returns a row matrix of the row you enter.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    ...
    my $matrix_row = $matrix-&gt;row(0);
</pre>
<p><b><i>col()</i></b><i></i></p>
<p>Returns a col matrix of the column you enter.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    ...
    my $matrix_col = $matrix-&gt;col(0);
</pre>
<p><b><i>max()</i></b><i></i></p>
<p>Computes the maximum value of a matrix. In array context returns the maximum value and the position of that element in the matrix. If the matrix is a vector (being it vertical or horizontal) only one coordinate is returned: the position of the element in the vector.</p>

<pre>    $max = $matrix-&gt;max();
    ($max, $i, $j) = $matrix-&gt;max();
</pre>
<p><b><i>min()</i></b><i></i></p>
<p>Computes the minimum value of a matrix. In array context returns the minimum value and the position of that element in the matrix. If the matrix is a vector (being it vertical or horizontal) only one coordinate is returned: the position of the element in the vector.</p>

<pre>    $min = $matrix-&gt;min();
    ($min, $i, $j) = $matrix-&gt;min();
</pre> <h3>Setters</h3>
<p><b><i>identity()</i></b><i></i></p>
<p>Set a matrix to the identity matrix, i.e. one on the diagonal and zero elsewhere.</p>

<pre>    my $I = $matrix-&gt;identity;
</pre>
<p><b><i>zero()</i></b><i></i></p>
<p>Set a matrix to the zero matrix.</p>

<pre>    $matrix-&gt;zero;
</pre>
<p><b><i>set_elem()</i></b><i></i></p>
<p>Sets a specific value in the matrix.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(2,2);
    $matrix-&gt;set_elem(0, 0, $value);
</pre>
<p>You can set multiple elements at once with chained calls:</p>

<pre>    $matrix-&gt;set_elem(0,0,1)-&gt;set_elem(1,1,1);
</pre>
<p><b>NOTE:</b> just like any other method on this module, rows and arrays start with indice 0.</p>
<p><b><i>set_row()</i></b><i></i></p>
<p>Sets a the values of a row with the elements of an array.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    $matrix-&gt;set_row(0, [8, 6, 2]);
</pre>
<p>You can also set multiple rows at once with chained calls:</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    $matrix-&gt;set_row(0, [8, 6, 2])
           -&gt;set_row(1, [2, 4, 1]);
    ...
</pre>
<p><b><i>set_col()</i></b><i></i></p>
<p>Sets a the values of a column with the elements of an array.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(3,3);
    $matrix-&gt;set_col(0, [8, 6, 2]);
</pre>
<p>You can also set multiple columns at once with chained calls: <br/> my $matrix = Math::GSL::Matrix-&gt;new(3,3); <br/> $matrix-&gt;set_col(0, [8, 6, 2]) <br/> -&gt;set_col(1, [2, 4, 1]); <br/> ...</p> <h3>Utility Functions</h3>
<p><b><i>copy()</i></b><i></i></p>
<p>Returns a copy of the matrix, which has the same size and values but resides at a different location in memory.</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;new(5,5);
    my $copy   = $matrix-&gt;copy;
</pre>
<p><b><i>is_square()</i></b><i></i></p>
<p>Returns true if a matrix is square, i.e. it has the same number of rows as columns, false otherwise.</p>
<p><b><i>det()</i></b><i></i></p>
<p>Returns the determinant of a matrix (computed by LU decomposition) or dies if called on a non-square matrix.</p>

<pre>    my $det = $matrix-&gt;det();
</pre>
<p><i>write</i></p>
<p>Saves <b>ONE</b> matrix into a file using the GSL binary format.</p>

<pre>     $matrix-&gt;save(&quot;matrix.dat&quot;);
</pre>
<p>Note that this method always overwrite the file if it exists. In case more than one GSL object will be written to the file, please use the &quot;gsl_fopen&quot;, &quot;gsl_matrix_fwrite&quot; and &quot;gsl_fclose&quot; manually. Future versions might include helper for this task.</p>
<p><b>NOTE</b>: in order to allow the read of one of these files without needing to know in advance the size of the matrix, an horizontal matrix with two elements is saved in the beginning of the file with the number of rows and columns of the saved matrix.</p>
<p><i>read</i></p>
<p>Loads a matrix from a GSL binary file (saved using the &quot;save&quot; method, as it stores some extra information on the file).</p>

<pre>    my $matrix = Math::GSL::Matrix-&gt;read(&quot;matrix.dat&quot;);
</pre>
<p><b><i>lndet()</i></b><i></i></p>
<p>Returns the natural log of the absolute value of the determinant of a matrix (computed by LU decomposition) or dies if called on a non-square matrix.</p>

<pre>    my $lndet = $matrix-&gt;lndet();
</pre>
<p><b><i>inverse()</i></b><i></i></p>
<p>Returns the inverse of a matrix or dies when called on a non-square matrix.</p>

<pre>    my $inverse = $matrix-&gt;inverse;
</pre>
<p><b><i>transpose()</i></b><i></i></p>
<p>Returns the transpose of a matrix or dies when called on a non-square matrix.</p>

<pre>    my $transposed = $matrix-&gt;transpose;
</pre>
<p><b><i>eigenvalues()</i></b><i></i></p>
<p>Computes the a matrix eigen values.</p>
<p><b><i>eigenpair()</i></b><i></i></p>
<p><b><i>ieach()</i></b><i></i></p>
<p>Applied a function to each element of a matrix.</p>

<pre>    # compute exp to each element of matrix
    $matrix-&gt;ieach( sub { exp(shift) });
</pre>
<p>This method <b>changes</b> the original matrix. See &quot;each&quot; for a non destructive method.</p>
<p><b><i>each()</i></b><i></i></p>
<p>Applied a function to each element of a matrix.</p>

<pre>    # compute exp to each element of matrix
    $matrix-&gt;each( sub { exp(shift) });
</pre>
<p>This method returns a <b>new</b> matrix.</p>
<p><i>vconcat ()</i></p>
<p>Concatenates vertically a new matrix with the object matrix, where the object matrix is above in the final matrix. Note that both matrices need to have the same number of columns. The method returns a <b>new</b> matrix.</p>

<pre>    my $final = $m1-&gt;vconcat($m2);
    # $final is $m1 on top of $m2
</pre>
<p><i>hconcat ()</i></p>
<p>Concatenates horizontally a new matrix with the object matrix, where the object matrix is at the left in the final matrix. Note that both matrices need to have the same number of rows. The method returns a <b>new</b> matrix.</p>

<pre>    my $final = $m1-&gt;hconcat($m2);
    # $final is $m1 at the left of $m2
</pre>
<p><i>random ()</i></p>
<p>Fills a matrix with random values between 0 and 1</p> <h2>GSL FUNCTION INTERFACE</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>&quot;gsl_matrix_alloc($i, $j)&quot; - Return a gsl_matrix of $i rows and $j columns</dt> 
 
<dt>&quot;gsl_matrix_calloc($i, $j)&quot; - Return a gsl_matrix of $i rows and $j columns and initialize all of the elements of the matrix to zero</dt> 
 
<dt>&quot;gsl_matrix_alloc_from_block&quot; -</dt> 
 
<dt>&quot;gsl_matrix_free&quot; -</dt> 
 
<dt>&quot;gsl_matrix_alloc_from_matrix &quot; -</dt> 
 
<dt>&quot;gsl_vector_alloc_row_from_matrix&quot; -</dt> 
 
<dt>&quot;gsl_vector_alloc_col_from_matrix &quot; -</dt> 
 
<dt>&quot;gsl_matrix_submatrix($m, $k1, $k2, $n1, $n2)&quot; - Return a matrix view of the matrix $m. The upper-left element of the submatrix is the element ($k1,$k2) of the original matrix. The submatrix has $n1 rows and $n2 columns.</dt> 
 
<dt>&quot;gsl_matrix_row($m , $i)&quot; - Return a vector view of the $i-th row of the matrix $m</dt> 
 
<dt>&quot;gsl_matrix_column($m, $j)&quot; - Return a vector view of the $j-th column of the matrix $m</dt> 
 
<dt>gsl_matrix_diagonal($m) - Return a vector view of the diagonal of the vector. The matrix doesn't have to be square.</dt> 
 
<dt>&quot;gsl_matrix_subdiagonal($m, $k)&quot; - Return a vector view of the $k-th subdiagonal of the matrix $m. The diagonal of the matrix corresponds to k=0.</dt> 
 
<dt>&quot;gsl_matrix_superdiagonal($m, $k)&quot; - Return a vector view of the $k-th superdiagonal of the matrix $m. The matrix doesn't have to be square.</dt> 
 
<dt>&quot;gsl_matrix_subrow($m, $i, $offset, $n)&quot; - Return a vector view of the $i-th row of the matrix $m beginning at offset elements and containing n elements.</dt> 
 
<dt>&quot;gsl_matrix_subcolumn($m, $j, $offset, $n)&quot; - Return a vector view of the $j-th column of the matrix $m beginning at offset elements and containing n elements.</dt> 
 
<dt>&quot;gsl_matrix_view_array($base, $n1, $n2)&quot; - This function returns a matrix view of the array reference $base. The matrix has $n1 rows and $n2 columns. The physical number of columns in memory is also given by $n2. Mathematically, the (i,j)-th element of the new matrix is given by, m'(i,j) = $base-&gt;[i*$n2 + j] where the index i runs from 0 to $n1-1 and the index j runs from 0 to $n2-1. The new matrix is only a view of the array reference $base. When the view goes out of scope the original array reference $base will continue to exist. The original memory can only be deallocated by freeing the original array. Of course, the original array should not be deallocated while the view is still in use.</dt> 
 
<dt>&quot;gsl_matrix_view_array_with_tda($base, $n1, $n2, $tda)&quot; - This function returns a matrix view of the array reference $base with a physical number of columns $tda which may differ from the corresponding dimension of the matrix. The matrix has $n1 rows and $n2 columns, and the physical number of columns in memory is given by $tda. Mathematically, the (i,j)-th element of the new matrix is given by, m'(i,j) = $base-&gt;[i*$tda + j] where the index i runs from 0 to $n1-1 and the index j runs from 0 to $n2-1. The new matrix is only a view of the array reference $base. When the view goes out of scope the original array reference $base will continue to exist. The original memory can only be deallocated by freeing the original array. Of course, the original array should not be deallocated while the view is still in use.</dt> 
 
<dt>&quot;gsl_matrix_view_vector&quot; -</dt> 
 
<dt>&quot;gsl_matrix_view_vector_with_tda&quot; -</dt> 
 
<dt>&quot;gsl_matrix_const_submatrix&quot; -</dt> 
 
<dt>&quot;gsl_matrix_get($m, $i, $j)&quot; - Return the (i,j)-th element of the matrix $m</dt> 
 
<dt>&quot;gsl_matrix_set($m, $i, $j, $x)&quot; - Set the value of the (i,j)-th element of the matrix $m to $x</dt> 
 
<dt>&quot;gsl_matrix_ptr&quot; -</dt> 
 
<dt>&quot;gsl_matrix_const_ptr&quot; -</dt> 
 
<dt>gsl_matrix_set_zero($m) - Set all the elements of the matrix $m to zero</dt> 
 
<dt>gsl_matrix_set_identity($m) - Set the elements of the matrix $m to the corresponding elements of the identity matrix</dt> 
 
<dt>&quot;gsl_matrix_set_all($m, $x)&quot; - Set all the elements of the matrix $m to the value $x</dt> 
 
<dt>&quot;gsl_matrix_fread($fh, $m)&quot; - Read a file which has been written with gsl_matrix_fwrite from the stream $fh opened with the gsl_fopen function from the Math::GSL module and stores the data inside the matrix $m</dt> 
 
<dt>&quot;gsl_matrix_fwrite($fh, $m)&quot; - Write the elements of the matrix $m in binary format to a stream $fh opened with the gsl_fopen function from the Math::GSL module</dt> 
 
<dt>&quot;gsl_matrix_fscanf($fh, $m)&quot; - Read a file which has been written with gsl_matrix_fprintf from the stream $fh opened with the gsl_fopenfunction from the Math::GSL module and stores the data inside the matrix $m</dt> 
 
<dt>&quot;gsl_matrix_fprintf($fh, $m, $format)&quot; - Write the elements of the matrix $m in the format $format (for example &quot;%f&quot; is the format for double) to a stream $fh opened with the gsl_fopen function from the Math::GSL module</dt> 
 
<dt>&quot;gsl_matrix_memcpy($dest, $src)&quot; - Copy the elements of the matrix $src to the matrix $dest. The two matrices must have the same size.</dt> 
 
<dt>&quot;gsl_matrix_swap($m1, $m2)&quot; - Exchange the elements of the matrices $m1 and $m2 by copying. The two matrices must have the same size.</dt> 
 
<dt>&quot;gsl_matrix_swap_rows($m, $i, $j)&quot; - Exchange the $i-th and $j-th row of the matrix $m. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_matrix_swap_columns($m, $i, $j)&quot; - Exchange the $i-th and $j-th column of the matrix $m. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_matrix_swap_rowcol($m, $i, $j)&quot; - Exchange the $i-th row and the $j-th column of the matrix $m. The matrix must be square. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>gsl_matrix_transpose($m) - This function replaces the matrix m by its transpose by copying the elements of the matrix in-place. The matrix must be square for this operation to be possible.</dt> 
 
<dt>&quot;gsl_matrix_transpose_memcpy($dest, $src)&quot; - Make the matrix $dest the transpose of the matrix $src. This function works for all matrices provided that the dimensions of the matrix dest match the transposed dimensions of the matrix src.</dt> 
 
<dt>gsl_matrix_max($m) - Return the maximum value in the matrix $m</dt> 
 
<dt>gsl_matrix_min($m) - Return the minimum value in the matrix $m</dt> 
 
<dt>gsl_matrix_minmax($m) - Return two values, the first is the minimum value of the Matrix $m and the second is the maximum of the same the same matrix.</dt> 
 
<dt>gsl_matrix_max_index($m) - Return two values, the first is the the i indice of the maximum value of the matrix $m and the second is the j indice of the same value.</dt> 
 
<dt>gsl_matrix_min_index($m) - Return two values, the first is the the i indice of the minimum value of the matrix $m and the second is the j indice of the same value.</dt> 
 
<dt>gsl_matrix_minmax_index($m) - Return four values, the first is the i indice of the minimum of the matrix $m, the second is the j indice of the same value, the third is the i indice of the maximum of the matrix $m and the fourth is the j indice of the same value</dt> 
 
<dt>gsl_matrix_isnull($m) - Return 1 if all the elements of the matrix $m are zero, 0 otherwise</dt> 
 
<dt>gsl_matrix_ispos($m) - Return 1 if all the elements of the matrix $m are strictly positive, 0 otherwise</dt> 
 
<dt>gsl_matrix_isneg($m) - Return 1 if all the elements of the matrix $m are strictly negative, 0 otherwise</dt> 
 
<dt>gsl_matrix_isnonneg($m) - Return 1 if all the elements of the matrix $m are non-negatuive, 0 otherwise</dt> 
 
<dt>&quot;gsl_matrix_add($a, $b)&quot; - Add the elements of matrix $b to the elements of matrix $a</dt> 
 
<dt>&quot;gsl_matrix_sub($a, $b)&quot; - Subtract the elements of matrix $b from the elements of matrix $a</dt> 
 
<dt>&quot;gsl_matrix_mul_elements($a, $b)&quot; - Multiplie the elements of matrix $a by the elements of matrix $b</dt> 
 
<dt>&quot;gsl_matrix_div_elements($a, $b)&quot; - Divide the elements of matrix $a by the elements of matrix $b</dt> 
 
<dt>&quot;gsl_matrix_scale($a, $x)&quot; - Multiplie the elements of matrix $a by the constant factor $x</dt> 
 
<dt>&quot;gsl_matrix_add_constant($a, $x)&quot; - Add the constant value $x to the elements of the matrix $a</dt> 
 
<dt>&quot;gsl_matrix_add_diagonal($a, $x)&quot; - Add the constant value $x to the elements of the diagonal of the matrix $a</dt> 
 
<dt>&quot;gsl_matrix_get_row($v, $m, $i)&quot; - Copy the elements of the $i-th row of the matrix $m into the vector $v. The length of the vector must be of the same as the length of the row. The function returns 0 if it succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_matrix_get_col($v, $m, $i)&quot; - Copy the elements of the $j-th column of the matrix $m into the vector $v. The length of the vector must be of the same as the length of the column. The function returns 0 if it succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_matrix_set_row($m, $i, $v)&quot; - Copy the elements of vector $v into the $i-th row of the matrix $m The length of the vector must be of the same as the length of the row. The function returns 0 if it succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_matrix_set_col($m, $j, $v)&quot; - Copy the elements of vector $v into the $j-th row of the matrix $m The length of the vector must be of the same as the length of the column. The function returns 0 if it succeeded, 1 otherwise.</dt> 

</dl>
<p>These are related to constant views of a matrix.</p>
<dl> 
<dt>&quot;gsl_matrix_const_row&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_column&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_diagonal&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_subdiagonal&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_superdiagonal&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_subrow&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_subcolumn&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_view_array&quot;</dt> 
 
<dt>&quot;gsl_matrix_const_view_array_with_tda&quot;</dt> 

</dl>
<p>The following functions are similar to those above but work with &quot;char&quot;'s and &quot;int&quot;'s. We are not quite sure if anyone wants these. Please speak up if you do and/or submit some patches to this documentation, please!</p>
<dl> 
<dt>gsl_matrix_const_view_vector</dt> 
 
<dt>gsl_matrix_const_view_vector_with_tda</dt> 
 
<dt>gsl_matrix_char_alloc</dt> 
 
<dt>gsl_matrix_char_calloc</dt> 
 
<dt>gsl_matrix_char_alloc_from_block</dt> 
 
<dt>gsl_matrix_char_alloc_from_matrix</dt> 
 
<dt>gsl_vector_char_alloc_row_from_matrix</dt> 
 
<dt>gsl_vector_char_alloc_col_from_matrix</dt> 
 
<dt>gsl_matrix_char_free</dt> 
 
<dt>gsl_matrix_char_submatrix</dt> 
 
<dt>gsl_matrix_char_row</dt> 
 
<dt>gsl_matrix_char_column</dt> 
 
<dt>gsl_matrix_char_diagonal</dt> 
 
<dt>gsl_matrix_char_subdiagonal</dt> 
 
<dt>gsl_matrix_char_superdiagonal</dt> 
 
<dt>gsl_matrix_char_subrow</dt> 
 
<dt>gsl_matrix_char_subcolumn</dt> 
 
<dt>gsl_matrix_char_view_array</dt> 
 
<dt>gsl_matrix_char_view_array_with_tda</dt> 
 
<dt>gsl_matrix_char_view_vector</dt> 
 
<dt>gsl_matrix_char_view_vector_with_tda</dt> 
 
<dt>gsl_matrix_char_const_submatrix</dt> 
 
<dt>gsl_matrix_char_const_row</dt> 
 
<dt>gsl_matrix_char_const_column</dt> 
 
<dt>gsl_matrix_char_const_diagonal</dt> 
 
<dt>gsl_matrix_char_const_subdiagonal</dt> 
 
<dt>gsl_matrix_char_const_superdiagonal</dt> 
 
<dt>gsl_matrix_char_const_subrow</dt> 
 
<dt>gsl_matrix_char_const_subcolumn</dt> 
 
<dt>gsl_matrix_char_const_view_array</dt> 
 
<dt>gsl_matrix_char_const_view_array_with_tda</dt> 
 
<dt>gsl_matrix_char_const_view_vector</dt> 
 
<dt>gsl_matrix_char_const_view_vector_with_tda</dt> 
 
<dt>gsl_matrix_char_get</dt> 
 
<dt>gsl_matrix_char_set</dt> 
 
<dt>gsl_matrix_char_ptr</dt> 
 
<dt>gsl_matrix_char_const_ptr</dt> 
 
<dt>gsl_matrix_char_set_zero</dt> 
 
<dt>gsl_matrix_char_set_identity</dt> 
 
<dt>gsl_matrix_char_set_all</dt> 
 
<dt>gsl_matrix_char_fread</dt> 
 
<dt>gsl_matrix_char_fwrite</dt> 
 
<dt>gsl_matrix_char_fscanf</dt> 
 
<dt>gsl_matrix_char_fprintf</dt> 
 
<dt>gsl_matrix_char_memcpy</dt> 
 
<dt>gsl_matrix_char_swap</dt> 
 
<dt>gsl_matrix_char_swap_rows</dt> 
 
<dt>gsl_matrix_char_swap_columns</dt> 
 
<dt>gsl_matrix_char_swap_rowcol</dt> 
 
<dt>gsl_matrix_char_transpose</dt> 
 
<dt>gsl_matrix_char_transpose_memcpy</dt> 
 
<dt>gsl_matrix_char_max</dt> 
 
<dt>gsl_matrix_char_min</dt> 
 
<dt>gsl_matrix_char_minmax</dt> 
 
<dt>gsl_matrix_char_max_index</dt> 
 
<dt>gsl_matrix_char_min_index</dt> 
 
<dt>gsl_matrix_char_minmax_index</dt> 
 
<dt>gsl_matrix_char_isnull</dt> 
 
<dt>gsl_matrix_char_ispos</dt> 
 
<dt>gsl_matrix_char_isneg</dt> 
 
<dt>gsl_matrix_char_isnonneg</dt> 
 
<dt>gsl_matrix_char_add</dt> 
 
<dt>gsl_matrix_char_sub</dt> 
 
<dt>gsl_matrix_char_mul_elements</dt> 
 
<dt>gsl_matrix_char_div_elements</dt> 
 
<dt>gsl_matrix_char_scale</dt> 
 
<dt>gsl_matrix_char_add_constant</dt> 
 
<dt>gsl_matrix_char_add_diagonal</dt> 
 
<dt>gsl_matrix_int_alloc</dt> 
 
<dt>gsl_matrix_int_calloc</dt> 
 
<dt>gsl_matrix_int_alloc_from_block</dt> 
 
<dt>gsl_matrix_int_alloc_from_matrix</dt> 
 
<dt>gsl_vector_int_alloc_row_from_matrix</dt> 
 
<dt>gsl_vector_int_alloc_col_from_matrix</dt> 
 
<dt>gsl_matrix_int_free</dt> 
 
<dt>gsl_matrix_int_submatrix</dt> 
 
<dt>gsl_matrix_int_row</dt> 
 
<dt>gsl_matrix_int_column</dt> 
 
<dt>gsl_matrix_int_diagonal</dt> 
 
<dt>gsl_matrix_int_subdiagonal</dt> 
 
<dt>gsl_matrix_int_superdiagonal</dt> 
 
<dt>gsl_matrix_int_subrow</dt> 
 
<dt>gsl_matrix_int_subcolumn</dt> 
 
<dt>gsl_matrix_int_view_array</dt> 
 
<dt>gsl_matrix_int_view_array_with_tda</dt> 
 
<dt>gsl_matrix_int_view_vector</dt> 
 
<dt>gsl_matrix_int_view_vector_with_tda</dt> 
 
<dt>gsl_matrix_int_const_submatrix</dt> 
 
<dt>gsl_matrix_int_const_row</dt> 
 
<dt>gsl_matrix_int_const_column</dt> 
 
<dt>gsl_matrix_int_ptr</dt> 
 
<dt>gsl_matrix_int_const_ptr</dt> 
 
<dt>gsl_matrix_int_set_zero</dt> 
 
<dt>gsl_matrix_int_set_identity</dt> 
 
<dt>gsl_matrix_int_set_all</dt> 
 
<dt>gsl_matrix_int_fread</dt> 
 
<dt>gsl_matrix_int_fwrite</dt> 
 
<dt>gsl_matrix_int_fscanf</dt> 
 
<dt>gsl_matrix_int_fprintf</dt> 
 
<dt>gsl_matrix_int_memcpy</dt> 
 
<dt>gsl_matrix_int_swap</dt> 
 
<dt>gsl_matrix_int_swap_rows</dt> 
 
<dt>gsl_matrix_int_swap_columns</dt> 
 
<dt>gsl_matrix_int_swap_rowcol</dt> 
 
<dt>gsl_matrix_int_transpose</dt> 
 
<dt>gsl_matrix_int_transpose_memcpy</dt> 
 
<dt>gsl_matrix_int_max</dt> 
 
<dt>gsl_matrix_int_min</dt> 
 
<dt>gsl_matrix_int_minmax</dt> 
 
<dt>gsl_matrix_int_max_index</dt> 
 
<dt>gsl_matrix_int_min_index</dt> 
 
<dt>gsl_matrix_int_minmax_index</dt> 
 
<dt>gsl_matrix_int_isnull</dt> 
 
<dt>gsl_matrix_int_ispos</dt> 
 
<dt>gsl_matrix_int_isneg</dt> 
 
<dt>gsl_matrix_int_isnonneg</dt> 
 
<dt>gsl_matrix_int_add</dt> 
 
<dt>gsl_matrix_int_sub</dt> 
 
<dt>gsl_matrix_int_mul_elements</dt> 
 
<dt>gsl_matrix_int_div_elements</dt> 
 
<dt>gsl_matrix_int_scale</dt> 
 
<dt>gsl_matrix_int_add_constant</dt> 
 
<dt>gsl_matrix_int_add_diagonal</dt> 

</dl>
<p>You have to add the functions you want to use inside the qw /put_function_here /. You can also write use Math::GSL::Matrix qw/:all/ to use all available functions of the module. Other tags are also available, here is a complete list of all tags for this module :</p>
<dl> 
<dt>&quot;all&quot;</dt> 
 
<dt>&quot;int&quot;</dt> 
 
<dt>&quot;double&quot;</dt> 
 
<dt>&quot;char&quot;</dt> 
 
<dt>&quot;complex&quot;</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>EXAMPLES</h2>
<pre> Most of the examples from this section are perl versions of the examples at L&lt;http://www.gnu.org/software/gsl/manual/html_node/Example-programs-for-matrices.html&gt;
 The program below shows how to allocate, initialize and read from a matrix using the functions gsl_matrix_alloc, gsl_matrix_set and gsl_matrix_get.
 use Math::GSL::Matrix qw/:all/;
 my $m = gsl_matrix_alloc (10,3);
 for my $i (0..9){
    for my $j (0..2){
        gsl_matrix_set($m, $i, $j, 0.23 + 100*$i + $j);
    }
 }
 for my $i (0..99){ # OUT OF RANGE ERROR
     for my $j (0..2){
        print &quot;m($i, $j) = &quot; . gsl_matrix_get ($m, $i, $j) . &quot;\n&quot;;
    }
 }
 gsl_matrix_free ($m);
 use Math::GSL::Matrix qw/:all/;
 my $m = gsl_matrix_alloc (100, 100);
 my $a = gsl_matrix_alloc (100, 100);
 for my $i (0..99){
     for my $j (0..99){
         gsl_matrix_set ($m, $i, $j, 0.23 + $i + $j);
     }
 }
 The next program shows how to write a matrix to a file.
 my $out = gsl_fopen(&quot;test.dat&quot;, &quot;wb&quot;);
 gsl_matrix_fwrite ($out, $m);
 gsl_fclose ($out);
 my $in = gsl_fopen(&quot;test.dat&quot;, &quot;rb&quot;);
 gsl_matrix_fread ($in, $a);
 gsl_fclose($in);
 my $k=0;
 for my $i (0..99){
     for my $j (0..99){
         $mij = gsl_matrix_get ($m, $i, $j);
         $aij = gsl_matrix_get ($a, $i, $j);
         $k++ if ($mij != $aij);
     }
 }
 gsl_matrix_free($m);
 gsl_matrix_free($a);
 print &quot;differences = $k (should be zero)\n&quot;;
</pre> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
