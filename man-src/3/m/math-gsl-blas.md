---
title: "Math::GSL::BLAS(3)"
name: "math-gsl-blas"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-blas/"
description: "Math::GSL::BLAS – Basic Linear Algebra Subprograms"
---

<p>Math::GSL::BLAS – Basic Linear Algebra Subprograms</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::BLAS qw/:all/;
    use Math::GSL::Matrix qw/:all/;
    # matrix-matrix product of double numbers
    my $A = Math::GSL::Matrix-&gt;new(2,2);
    $A-&gt;set_row(0, [1, 4]);
      -&gt;set_row(1, [3, 2]);
    my $B = Math::GSL::Matrix-&gt;new(2,2);
    $B-&gt;set_row(0, [2, 1]);
      -&gt;set_row(1, [5,3]);
    my $C = Math::GSL::Matrix-&gt;new(2,2);
    gsl_matrix_set_zero($C-&gt;raw);
    gsl_blas_dgemm($CblasNoTrans, $CblasNoTrans, 1, $A-&gt;raw, $B-&gt;raw, 1, $C-&gt;raw);
    my @got = $C-&gt;row(0)-&gt;as_list;
    print "The resulting matrix is: \n[";
    print "$got[0]  $got[1]\n";
    @got = $C-&gt;row(1)-&gt;as_list;
    print "$got[0]  $got[1] ]\n";
    # compute the scalar product of two vectors :
    use Math::GSL::Vector qw/:all/;
    use Math::GSL::CBLAS qw/:all/;
    my $vec1 = Math::GSL::Vector-&gt;new([1,2,3,4,5]);
    my $vec2 = Math::GSL::Vector-&gt;new([5,4,3,2,1]);
    my ($status, $result) = gsl_blas_ddot($vec1-&gt;raw, $vec2-&gt;raw);
    if($status == 0) {
        print "The function has succeeded. \n";
    }
    print "The result of the vector multiplication is $result.\n";</code></pre><h2>DESCRIPTION</h2>
<p>The functions of this module are divised into 3 levels:</p> <h3>Level 1 - Vector operations</h3>
<dl> 
<dt>&quot;gsl_blas_sdsdot&quot;</dt> 
 
<dt>&quot;gsl_blas_dsdot&quot;</dt> 
 
<dt>&quot;gsl_blas_sdot&quot;</dt> 
 
<dt>&quot;gsl_blas_ddot($x, $y)&quot;</dt> 
<dd>This function computes the scalar product x^T y for the vectors $x and $y. The function returns two values, the first is 0 if the operation succeeded, 1 otherwise and the second value is the result of the computation.</dd> 
<dt>&quot;gsl_blas_cdotu&quot;</dt> 
 
<dt>&quot;gsl_blas_cdotc&quot;</dt> 
 
<dt>&quot;gsl_blas_zdotu($x, $y, $dotu)&quot;</dt> 
<dd>This function computes the complex scalar product x^T y for the complex vectors $x and $y, returning the result in the complex number $dotu. The function returns 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_blas_zdotc($x, $y, $dotc)&quot;</dt> 
<dd>This function computes the complex conjugate scalar product x^H y for the complex vectors $x and $y, returning the result in the complex number $dotc. The function returns 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_blas_snrm2&quot; =item &quot;gsl_blas_sasum&quot;</dt> 
 
<dt>gsl_blas_dnrm2($x)</dt> 
<dd>This function computes the Euclidean norm  <pre>    ||x||_2 = \sqrt {\sum x_i^2}
    </pre> <p>of the vector $x.</p> </dd> 
<dt>gsl_blas_dasum($x)</dt> 
<dd>This function computes the absolute sum \sum |x_i| of the elements of the vector $x.</dd> 
<dt>&quot;gsl_blas_scnrm2&quot;</dt> 
 
<dt>&quot;gsl_blas_scasum&quot;</dt> 
 
<dt>gsl_blas_dznrm2($x)</dt> 
<dd>This function computes the Euclidean norm of the complex vector $x, ||x||_2 = \sqrt {\sum (\Re(x_i)^2 + \Im(x_i)^2)}.</dd> 
<dt>gsl_blas_dzasum($x)</dt> 
<dd>This function computes the sum of the magnitudes of the real and imaginary parts of the complex vector $x, \sum |\Re(x_i)| + |\Im(x_i)|.</dd> 
<dt>&quot;gsl_blas_isamax&quot;</dt> 
 
<dt>&quot;gsl_blas_idamax&quot;</dt> 
 
<dt>&quot;gsl_blas_icamax&quot;</dt> 
 
<dt>&quot;gsl_blas_izamax &quot;</dt> 
 
<dt>&quot;gsl_blas_sswap&quot;</dt> 
 
<dt>&quot;gsl_blas_scopy&quot;</dt> 
 
<dt>&quot;gsl_blas_saxpy&quot;</dt> 
 
<dt>&quot;gsl_blas_dswap($x, $y)&quot;</dt> 
<dd>This function exchanges the elements of the vectors $x and $y. The function returns 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_blas_dcopy($x, $y)&quot;</dt> 
<dd>This function copies the elements of the vector $x into the vector $y. The function returns 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_blas_daxpy($alpha, $x, $y)&quot;</dt> 
<dd>These functions compute the sum $y = $alpha * $x + $y for the vectors $x and $y.</dd> 
<dt>&quot;gsl_blas_cswap&quot;</dt> 
 
<dt>&quot;gsl_blas_ccopy &quot;</dt> 
 
<dt>&quot;gsl_blas_caxpy&quot;</dt> 
 
<dt>&quot;gsl_blas_zswap&quot;</dt> 
 
<dt>&quot;gsl_blas_zcopy&quot;</dt> 
 
<dt>&quot;gsl_blas_zaxpy &quot;</dt> 
 
<dt>&quot;gsl_blas_srotg&quot;</dt> 
 
<dt>&quot;gsl_blas_srotmg&quot;</dt> 
 
<dt>&quot;gsl_blas_srot&quot;</dt> 
 
<dt>&quot;gsl_blas_srotm &quot;</dt> 
 
<dt>&quot;gsl_blas_drotg&quot;</dt> 
 
<dt>&quot;gsl_blas_drotmg&quot;</dt> 
 
<dt>&quot;gsl_blas_drot($x, $y, $c, $s)&quot;</dt> 
<dd>This function applies a Givens rotation (x', y') = (c x + s y, -s x + c y) to the vectors $x, $y.</dd> 
<dt>&quot;gsl_blas_drotm &quot;</dt> 
 
<dt>&quot;gsl_blas_sscal&quot;</dt> 
 
<dt>&quot;gsl_blas_dscal($alpha, $x)&quot;</dt> 
<dd>This function rescales the vector $x by the multiplicative factor $alpha.</dd> 
<dt>&quot;gsl_blas_cscal&quot;</dt> 
 
<dt>&quot;gsl_blas_zscal &quot;</dt> 
 
<dt>&quot;gsl_blas_csscal&quot;</dt> 
 
<dt>&quot;gsl_blas_zdscal&quot;</dt> 

</dl> <h3>Level 2 - Matrix-vector operations</h3>
<dl> 
<dt>&quot;gsl_blas_sgemv&quot;</dt> 
 
<dt>&quot;gsl_blas_strmv &quot;</dt> 
 
<dt>&quot;gsl_blas_strsv&quot;</dt> 
 
<dt>&quot;gsl_blas_dgemv($TransA, $alpha, $A, $x, $beta, $y)&quot; - This function computes the matrix-vector product and sum y = \alpha op(A) x + \beta y, where op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans (constant values coming from the CBLAS module). $A is a matrix and $x and $y are vectors. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dtrmv($Uplo, $TransA, $Diag, $A, $x)&quot; - This function computes the matrix-vector product x = op(A) x for the triangular matrix $A, where op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans (constant values coming from the CBLAS module). When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of the matrix is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dtrsv($Uplo, $TransA, $Diag, $A, $x)&quot; - This function computes inv(op(A)) x for the vector $x, where op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans (constant values coming from the CBLAS module). When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of the matrix is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_cgemv &quot;</dt> 
 
<dt>&quot;gsl_blas_ctrmv&quot;</dt> 
 
<dt>&quot;gsl_blas_ctrsv&quot;</dt> 
 
<dt>&quot;gsl_blas_zgemv &quot;</dt> 
 
<dt>&quot;gsl_blas_ztrmv&quot;</dt> 
 
<dt>&quot;gsl_blas_ztrsv&quot;</dt> 
 
<dt>&quot;gsl_blas_ssymv&quot;</dt> 
 
<dt>&quot;gsl_blas_sger &quot;</dt> 
 
<dt>&quot;gsl_blas_ssyr&quot;</dt> 
 
<dt>&quot;gsl_blas_ssyr2&quot;</dt> 
 
<dt>&quot;gsl_blas_dsymv&quot;</dt> 
 
<dt>&quot;gsl_blas_dger($alpha, $x, $y, $A)&quot; - This function computes the rank-1 update A = alpha x y^T + A of the matrix $A. $x and $y are vectors. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dsyr($Uplo, $alpha, $x, $A)&quot; - This function computes the symmetric rank-1 update A = \alpha x x^T + A of the symmetric matrix $A and the vector $x. Since the matrix $A is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $A are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $A are used. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dsyr2($Uplo, $alpha, $x, $y, $A)&quot; - This function computes the symmetric rank-2 update A = \alpha x y^T + \alpha y x^T + A of the symmetric matrix $A, the vector $x and vector $y. Since the matrix $A is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $A are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $A are used.</dt> 
 
<dt>&quot;gsl_blas_chemv&quot;</dt> 
 
<dt>&quot;gsl_blas_cgeru &quot;</dt> 
 
<dt>&quot;gsl_blas_cgerc&quot;</dt> 
 
<dt>&quot;gsl_blas_cher&quot;</dt> 
 
<dt>&quot;gsl_blas_cher2&quot;</dt> 
 
<dt>&quot;gsl_blas_zhemv &quot;</dt> 
 
<dt>&quot;gsl_blas_zgeru($alpha, $x, $y, $A)&quot; - This function computes the rank-1 update A = alpha x y^T + A of the complex matrix $A. $alpha is a complex number and $x and $y are complex vectors. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_zgerc&quot;</dt> 
 
<dt>&quot;gsl_blas_zher($Uplo, $alpha, $x, $A)&quot; - This function computes the hermitian rank-1 update A = \alpha x x^H + A of the hermitian matrix $A and of the complex vector $x. Since the matrix $A is hermitian only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $A are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $A are used. The imaginary elements of the diagonal are automatically set to zero. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_zher2 &quot;</dt> 

</dl> <h3>Level 3 - Matrix-matrix operations</h3>
<dl> 
<dt>&quot;gsl_blas_sgemm&quot;</dt> 
 
<dt>&quot;gsl_blas_ssymm&quot;</dt> 
 
<dt>&quot;gsl_blas_ssyrk&quot;</dt> 
 
<dt>&quot;gsl_blas_ssyr2k &quot;</dt> 
 
<dt>&quot;gsl_blas_strmm&quot;</dt> 
 
<dt>&quot;gsl_blas_strsm&quot;</dt> 
 
<dt>&quot;gsl_blas_dgemm($TransA, $TransB, $alpha, $A, $B, $beta, $C)&quot; - This function computes the matrix-matrix product and sum C = \alpha op(A) op(B) + \beta C where op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans and similarly for the parameter $TransB. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dsymm($Side, $Uplo, $alpha, $A, $B, $beta, $C)&quot; - This function computes the matrix-matrix product and sum C = \alpha A B + \beta C for $Side is $CblasLeft and C = \alpha B A + \beta C for $Side is $CblasRight, where the matrix $A is symmetric. When $Uplo is $CblasUpper then the upper triangle and diagonal of $A are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $A are used. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dsyrk($Uplo, $Trans, $alpha, $A, $beta, $C)&quot; - This function computes a rank-k update of the symmetric matrix $C, C = \alpha A A^T + \beta C when $Trans is $CblasNoTrans and C = \alpha A^T A + \beta C when $Trans is $CblasTrans. Since the matrix $C is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dsyr2k($Uplo, $Trans, $alpha, $A, $B, $beta, $C)&quot; - This function computes a rank-2k update of the symmetric matrix $C, C = \alpha A B^T + \alpha B A^T + \beta C when $Trans is $CblasNoTrans and C = \alpha A^T B + \alpha B^T A + \beta C when $Trans is $CblasTrans. Since the matrix $C is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dtrmm($Side, $Uplo, $TransA, $Diag, $alpha, $A, $B)&quot; - This function computes the matrix-matrix product B = \alpha op(A) B for $Side is $CblasLeft and B = \alpha B op(A) for $Side is $CblasRight. The matrix $A is triangular and op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans. When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of $A is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_dtrsm($Side, $Uplo, $TransA, $Diag, $alpha, $A, $B)&quot; - This function computes the inverse-matrix matrix product B = \alpha op(inv(A))B for $Side is $CblasLeft and B = \alpha B op(inv(A)) for $Side is $CblasRight. The matrix $A is triangular and op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans. When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of $A is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_cgemm&quot;</dt> 
 
<dt>&quot;gsl_blas_csymm&quot;</dt> 
 
<dt>&quot;gsl_blas_csyrk&quot;</dt> 
 
<dt>&quot;gsl_blas_csyr2k &quot;</dt> 
 
<dt>&quot;gsl_blas_ctrmm&quot;</dt> 
 
<dt>&quot;gsl_blas_ctrsm&quot;</dt> 
 
<dt>&quot;gsl_blas_zgemm($TransA, $TransB, $alpha, $A, $B, $beta, $C)&quot; - This function computes the matrix-matrix product and sum C = \alpha op(A) op(B) + \beta C where op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans and similarly for the parameter $TransB. The function returns 0 if the operation succeeded, 1 otherwise. $A, $B and $C are complex matrices</dt> 
 
<dt>&quot;gsl_blas_zsymm($Side, $Uplo, $alpha, $A, $B, $beta, $C)&quot; - This function computes the matrix-matrix product and sum C = \alpha A B + \beta C for $Side is $CblasLeft and C = \alpha B A + \beta C for $Side is $CblasRight, where the matrix $A is symmetric. When $Uplo is $CblasUpper then the upper triangle and diagonal of $A are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $A are used. $A, $B and $C are complex matrices. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_zsyrk($Uplo, $Trans, $alpha, $A, $beta, $C)&quot; - This function computes a rank-k update of the symmetric complex matrix $C, C = \alpha A A^T + \beta C when $Trans is $CblasNoTrans and C = \alpha A^T A + \beta C when $Trans is $CblasTrans. Since the matrix $C is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 
 
<dt>&quot;gsl_blas_zsyr2k($Uplo, $Trans, $alpha, $A, $B, $beta, $C)&quot; - This function computes a rank-2k update of the symmetric matrix $C, C = \alpha A B^T + \alpha B A^T + \beta C when $Trans is $CblasNoTrans and C = \alpha A^T B + \alpha B^T A + \beta C when $Trans is $CblasTrans. Since the matrix $C is symmetric only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The function returns 0 if the operation succeeded, 1 otherwise. $A, $B and $C are complex matrices and $beta is a complex number.</dt> 
 
<dt>&quot;gsl_blas_ztrmm($Side, $Uplo, $TransA, $Diag, $alpha, $A, $B)&quot; - This function computes the matrix-matrix product B = \alpha op(A) B for $Side is $CblasLeft and B = \alpha B op(A) for $Side is $CblasRight. The matrix $A is triangular and op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans. When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of $A is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise. $A and $B are complex matrices and $alpha is a complex number.</dt> 
 
<dt>&quot;gsl_blas_ztrsm($Side, $Uplo, $TransA, $Diag, $alpha, $A, $B)&quot; - This function computes the inverse-matrix matrix product B = \alpha op(inv(A))B for $Side is $CblasLeft and B = \alpha B op(inv(A)) for $Side is $CblasRight. The matrix $A is triangular and op(A) = A, A^T, A^H for $TransA = $CblasNoTrans, $CblasTrans, $CblasConjTrans. When $Uplo is $CblasUpper then the upper triangle of $A is used, and when $Uplo is $CblasLower then the lower triangle of $A is used. If $Diag is $CblasNonUnit then the diagonal of $A is used, but if $Diag is $CblasUnit then the diagonal elements of the matrix $A are taken as unity and are not referenced. The function returns 0 if the operation succeeded, 1 otherwise. $A and $B are complex matrices and $alpha is a complex number.</dt> 
 
<dt>&quot;gsl_blas_chemm&quot;</dt> 
 
<dt>&quot;gsl_blas_cherk&quot;</dt> 
 
<dt>&quot;gsl_blas_cher2k&quot;</dt> 
 
<dt>&quot;gsl_blas_zhemm($Side, $Uplo, $alpha, $A, $B, $beta, $C)&quot; - This function computes the matrix-matrix product and sum C = \alpha A B + \beta C for $Side is $CblasLeft and C = \alpha B A + \beta C for $Side is $CblasRight, where the matrix $A is hermitian. When Uplo is CblasUpper then the upper triangle and diagonal of A are used, and when Uplo is CblasLower then the lower triangle and diagonal of A are used. The imaginary elements of the diagonal are automatically set to zero.</dt> 
 
<dt>&quot;gsl_blas_zherk($Uplo, $Trans, $alpha, $A, $beta, $C)&quot; - This function computes a rank-k update of the hermitian matrix $C, C = \alpha A A^H + \beta C when $Trans is $CblasNoTrans and C = \alpha A^H A + \beta C when $Trans is $CblasTrans. Since the matrix $C is hermitian only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The imaginary elements of the diagonal are automatically set to zero. The function returns 0 if the operation succeeded, 1 otherwise. $A, $B and $C are complex matrices and $alpha and $beta are complex numbers.</dt> 
 
<dt>&quot;gsl_blas_zher2k($Uplo, $Trans, $alpha, $A, $B, $beta, $C)&quot; - This function computes a rank-2k update of the hermitian matrix $C, C = \alpha A B^H + \alpha^* B A^H + \beta C when $Trans is $CblasNoTrans and C = \alpha A^H B + \alpha^* B^H A + \beta C when $Trans is $CblasConjTrans. Since the matrix $C is hermitian only its upper half or lower half need to be stored. When $Uplo is $CblasUpper then the upper triangle and diagonal of $C are used, and when $Uplo is $CblasLower then the lower triangle and diagonal of $C are used. The imaginary elements of the diagonal are automatically set to zero. The function returns 0 if the operation succeeded, 1 otherwise.</dt> 

</dl>
<p>You have to add the functions you want to use inside the qw /put_function_here /. You can also write use Math::GSL::BLAS qw/:all/ to use all available functions of the module. Other tags are also available, here is a complete list of all tags for this module :</p>
<dl> 
<dt>&quot;level1&quot;</dt> 
 
<dt>&quot;level2&quot;</dt> 
 
<dt>&quot;level3&quot;</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
