---
title: "Math::GSL::MatrixComplex(3)"
name: "math-gsl-matrixcomplex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-matrixcomplex/"
description: "Math::GSL::MatrixComplex – Complex Matrices"
---

<p>Math::GSL::MatrixComplex – Complex Matrices</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::MatrixComplex qw/:all/;
    my $matrix1 = Math::GSL::MatrixComplex-&gt;new(5,5);  # OO interface
    my $matrix3 = $matrix1 + $matrix1;
    my $matrix4 = $matrix1 - $matrix1;
    if($matrix1 == $matrix4) ...
    if($matrix1 != $matrix3) ...
    my $matrix2 = gsl_matrix_complex_alloc(5,5);        # standard interface</code></pre><h2>Objected Oriented Interface to GSL Math::GSL::MatrixComplex</h2> <h3><b>new()</b></h3>
<p>Creates a new MatrixComplex object of the given size.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(10,10);
</pre> <h3><b>raw()</b></h3>
<p>Get the underlying GSL matrix object created by SWIG, useful for using gsl_matrix_* functions which do not have an OO counterpart.</p>

<pre>    my $matrix     = Math::GSL::MatrixComplex-&gt;new(3,3);
    my $gsl_matrix = $matrix-&gt;raw;
    my $stuff      = gsl_matrix_complex_get($gsl_matrix, 1, 2);
</pre> <h3><b>rows()</b></h3>
<p>Returns the number of rows in the matrix.</p>

<pre>    my $rows = $matrix-&gt;rows;
</pre> <h3><b>cols()</b></h3>
<p>Returns the number of columns in the matrix.</p>

<pre>    my $cols = $matrix-&gt;cols;
</pre> <h3><b>as_vector()</b></h3>
<p>Returns a 1xN or Nx1 matrix as a Math::GSL::VectorComplex object. Dies if called on a matrix that is not a single row or column. Useful for turning the output of col() or row() into a vector, like so:</p>

<pre>    my $vector1 = $matrix-&gt;col(0)-&gt;as_vector;
    my $vector2 = $matrix-&gt;row(1)-&gt;as_vector;
</pre> <h3><b>as_list()</b></h3>
<p>Get the contents of a Math::GSL::Matrix object as a Perl list.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3);
    ...
    my @matrix = $matrix-&gt;as_list;
</pre> <h3><b>row()</b></h3>
<p>Returns a row matrix of the row you enter.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3);
    ...
    my $matrix_row = $matrix-&gt;row(0);
</pre> <h3><b>col()</b></h3>
<p>Returns a col matrix of the column you enter.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3);
    ...
    my $matrix_col = $matrix-&gt;col(0);
</pre> <h3><b>set_row()</b></h3>
<p>Sets a the values of a row with the elements of an array.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3);
    $matrix-&gt;set_row(0, [8, 6, 2]);
</pre>
<p>You can also set multiple rows at once with chained calls: <br/> my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3); <br/> $matrix-&gt;set_row(0, [8, 6, 2]) <br/> -&gt;set_row(1, [2, 4, 1]); <br/> ...</p> <h3><b>set_col()</b></h3>
<p>Sets a the values of a column with the elements of an array.</p>

<pre>    my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3);
    $matrix-&gt;set_col(0, [8, 6, 2]);
</pre>
<p>You can also set multiple columns at once with chained calls: <br/> my $matrix = Math::GSL::MatrixComplex-&gt;new(3,3); <br/> $matrix-&gt;set_col(0, [8, 6, 2]) <br/> -&gt;set_col(1, [2, 4, 1]); <br/> ...</p> <h3><b>is_square()</b></h3>
<p>Returns true if a matrix is square, i.e. it has the same number of rows as columns, false otherwise.</p> <h3><b>det()</b></h3>
<p>Returns the determinant of a matrix (computed by LU decomposition) or dies if called on a non-square matrix.</p>

<pre>    my $det = $matrix-&gt;det();
</pre> <h3><b>zero()</b></h3>
<p>Set a matrix to the zero matrix.</p>

<pre>    $matrix-&gt;zero;
</pre> <h3><b>identity()</b></h3>
<p>Set a matrix to the identity matrix, i.e. one on the diagonal and zero elsewhere.</p>

<pre>    my $I = $matrix-&gt;identity;
</pre> <h3><b>inverse()</b></h3>
<p>Returns the inverse of a matrix or dies when called on a non-square matrix.</p>

<pre>    my $inverse = $matrix-&gt;inverse;
</pre> <h3><b>is_hermitian()</b></h3>
<p>Returns true if the matrix is hermitian, false otherwise</p>

<pre>    my $test = $matrix-&gt;is_hermitian;
</pre> <h3><b>eigenvalues()</b></h3> <h3><b>lndet()</b></h3>
<p>Returns the natural log of the absolute value of the determinant of a matrix (computed by LU decomposition) or dies if called on a non-square matrix.</p>

<pre>    my $lndet = $matrix-&gt;lndet();
</pre> <h2>DESCRIPTION</h2>
<dl> 
<dt>&quot;gsl_matrix_complex_alloc &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_calloc &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_alloc_from_block &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_alloc_from_matrix &quot;</dt> 
 
<dt>&quot;gsl_vector_complex_alloc_row_from_matrix &quot;</dt> 
 
<dt>&quot;gsl_vector_complex_alloc_col_from_matrix &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_free &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_submatrix &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_row &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_column &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_diagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_subdiagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_superdiagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_subrow &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_subcolumn &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_view_array &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_view_array_with_tda &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_view_vector &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_view_vector_with_tda &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_submatrix &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_row &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_column &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_diagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_subdiagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_superdiagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_subrow &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_subcolumn &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_view_array &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_view_array_with_tda &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_view_vector &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_view_vector_with_tda &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_get&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_ptr&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_const_ptr&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set_zero &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set_identity &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set_all &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_fread &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_fwrite &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_fscanf &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_fprintf &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_memcpy&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_swap&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_swap_rows&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_swap_columns&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_swap_rowcol&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_transpose &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_transpose_memcpy &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_isnull &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_ispos &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_isneg &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_add &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_sub &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_mul_elements &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_div_elements &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_scale &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_add_constant &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_add_diagonal &quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_get_row&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_get_col&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set_row&quot;</dt> 
 
<dt>&quot;gsl_matrix_complex_set_col&quot;</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
