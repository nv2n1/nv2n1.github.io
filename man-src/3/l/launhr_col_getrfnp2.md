---
title: "launhr_col_getrfnp2(3)"
name: "launhr_col_getrfnp2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-launhr_col_getrfnp2/"
description: "launhr_col_getrfnp2 – la{un,or}hr_col_getrfnp2: LU factor without pivoting, level 2"
---

<p>launhr_col_getrfnp2 – la{un,or}hr_col_getrfnp2: LU factor without pivoting, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine claunhr_col_getrfnp2 (m, n, a, lda, d, info) CLAUNHR_COL_GETRFNP2 recursive subroutine dlaorhr_col_getrfnp2 (m, n, a, lda, d, info) DLAORHR_COL_GETRFNP2 recursive subroutine slaorhr_col_getrfnp2 (m, n, a, lda, d, info) SLAORHR_COL_GETRFNP2 recursive subroutine zlaunhr_col_getrfnp2 (m, n, a, lda, d, info) ZLAUNHR_COL_GETRFNP2</p> <h2>Function Documentation</h2> <h3>recursive subroutine claunhr_col_getrfnp2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) d, integer info)</h3>
<p><b>CLAUNHR_COL_GETRFNP2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAUNHR_COL_GETRFNP2 computes the modified LU factorization without
!&gt; pivoting of a complex general M-by-N matrix A. The factorization has
!&gt; the form:
!&gt;
!&gt;     A - S = L * U,
!&gt;
!&gt; where:
!&gt;    S is a m-by-n diagonal sign matrix with the diagonal D, so that
!&gt;    D(i) = S(i,i), 1 &lt;= i &lt;= min(M,N). The diagonal D is constructed
!&gt;    as D(i)=-SIGN(A(i,i)), where A(i,i) is the value after performing
!&gt;    i-1 steps of Gaussian elimination. This means that the diagonal
!&gt;    element at each step of  Gaussian elimination is at
!&gt;    least one in absolute value (so that division-by-zero not
!&gt;    possible during the division by the diagonal element);
!&gt;
!&gt;    L is a M-by-N lower triangular matrix with unit diagonal elements
!&gt;    (lower trapezoidal if M &gt; N);
!&gt;
!&gt;    and U is a M-by-N upper triangular matrix
!&gt;    (upper trapezoidal if M &lt; N).
!&gt;
!&gt; This routine is an auxiliary routine used in the Householder
!&gt; reconstruction routine CUNHR_COL. In CUNHR_COL, this routine is
!&gt; applied to an M-by-N matrix A with orthonormal columns, where each
!&gt; element is bounded by one in absolute value. With the choice of
!&gt; the matrix S above, one can show that the diagonal element at each
!&gt; step of Gaussian elimination is the largest (in absolute value) in
!&gt; the column on or below the diagonal, so that no pivoting is required
!&gt; for numerical stability [1].
!&gt;
!&gt; For more details on the Householder reconstruction algorithm,
!&gt; including the modified LU factorization, see [1].
!&gt;
!&gt; This is the recursive version of the LU factorization algorithm.
!&gt; Denote A - S by B. The algorithm divides the matrix B into four
!&gt; submatrices:
!&gt;
!&gt;        [  B11 | B12  ]  where B11 is n1 by n1,
!&gt;    B = [ -----|----- ]        B21 is (m-n1) by n1,
!&gt;        [  B21 | B22  ]        B12 is n1 by n2,
!&gt;                               B22 is (m-n1) by n2,
!&gt;                               with n1 = min(m,n)/2, n2 = n-n1.
!&gt;
!&gt;
!&gt; The subroutine calls itself to factor B11, solves for B21,
!&gt; solves for B12, updates B22, then calls itself to factor B22.
!&gt;
!&gt; For more details on the recursive LU algorithm, see [2].
!&gt;
!&gt; CLAUNHR_COL_GETRFNP2 is called to factorize a block by the blocked
!&gt; routine CLAUNHR_COL_GETRFNP, which uses blocked code calling
!&gt; Level 3 BLAS to update the submatrix. However, CLAUNHR_COL_GETRFNP2
!&gt; is self-sufficient and can be used without CLAUNHR_COL_GETRFNP.
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt;
!&gt; [2] , F. Gustavson, IBM J. of Res. and Dev.,
!&gt;     vol. 41, no. 6, pp. 737-755, 1997.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A-S=L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension min(M,N)
!&gt;          The diagonal elements of the diagonal M-by-N sign matrix S,
!&gt;          D(i) = S(i,i), where 1 &lt;= i &lt;= min(M,N). The elements can be
!&gt;          only ( +1.0, 0.0 ) or (-1.0, 0.0 ).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>recursive subroutine dlaorhr_col_getrfnp2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) d, integer info)</h3>
<p><b>DLAORHR_COL_GETRFNP2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAORHR_COL_GETRFNP2 computes the modified LU factorization without
!&gt; pivoting of a real general M-by-N matrix A. The factorization has
!&gt; the form:
!&gt;
!&gt;     A - S = L * U,
!&gt;
!&gt; where:
!&gt;    S is a m-by-n diagonal sign matrix with the diagonal D, so that
!&gt;    D(i) = S(i,i), 1 &lt;= i &lt;= min(M,N). The diagonal D is constructed
!&gt;    as D(i)=-SIGN(A(i,i)), where A(i,i) is the value after performing
!&gt;    i-1 steps of Gaussian elimination. This means that the diagonal
!&gt;    element at each step of  Gaussian elimination is at
!&gt;    least one in absolute value (so that division-by-zero not
!&gt;    possible during the division by the diagonal element);
!&gt;
!&gt;    L is a M-by-N lower triangular matrix with unit diagonal elements
!&gt;    (lower trapezoidal if M &gt; N);
!&gt;
!&gt;    and U is a M-by-N upper triangular matrix
!&gt;    (upper trapezoidal if M &lt; N).
!&gt;
!&gt; This routine is an auxiliary routine used in the Householder
!&gt; reconstruction routine DORHR_COL. In DORHR_COL, this routine is
!&gt; applied to an M-by-N matrix A with orthonormal columns, where each
!&gt; element is bounded by one in absolute value. With the choice of
!&gt; the matrix S above, one can show that the diagonal element at each
!&gt; step of Gaussian elimination is the largest (in absolute value) in
!&gt; the column on or below the diagonal, so that no pivoting is required
!&gt; for numerical stability [1].
!&gt;
!&gt; For more details on the Householder reconstruction algorithm,
!&gt; including the modified LU factorization, see [1].
!&gt;
!&gt; This is the recursive version of the LU factorization algorithm.
!&gt; Denote A - S by B. The algorithm divides the matrix B into four
!&gt; submatrices:
!&gt;
!&gt;        [  B11 | B12  ]  where B11 is n1 by n1,
!&gt;    B = [ -----|----- ]        B21 is (m-n1) by n1,
!&gt;        [  B21 | B22  ]        B12 is n1 by n2,
!&gt;                               B22 is (m-n1) by n2,
!&gt;                               with n1 = min(m,n)/2, n2 = n-n1.
!&gt;
!&gt;
!&gt; The subroutine calls itself to factor B11, solves for B21,
!&gt; solves for B12, updates B22, then calls itself to factor B22.
!&gt;
!&gt; For more details on the recursive LU algorithm, see [2].
!&gt;
!&gt; DLAORHR_COL_GETRFNP2 is called to factorize a block by the blocked
!&gt; routine DLAORHR_COL_GETRFNP, which uses blocked code calling
!&gt; Level 3 BLAS to update the submatrix. However, DLAORHR_COL_GETRFNP2
!&gt; is self-sufficient and can be used without DLAORHR_COL_GETRFNP.
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt;
!&gt; [2] , F. Gustavson, IBM J. of Res. and Dev.,
!&gt;     vol. 41, no. 6, pp. 737-755, 1997.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A-S=L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension min(M,N)
!&gt;          The diagonal elements of the diagonal M-by-N sign matrix S,
!&gt;          D(i) = S(i,i), where 1 &lt;= i &lt;= min(M,N). The elements can
!&gt;          be only plus or minus one.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>recursive subroutine slaorhr_col_getrfnp2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) d, integer info)</h3>
<p><b>SLAORHR_COL_GETRFNP2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAORHR_COL_GETRFNP2 computes the modified LU factorization without
!&gt; pivoting of a real general M-by-N matrix A. The factorization has
!&gt; the form:
!&gt;
!&gt;     A - S = L * U,
!&gt;
!&gt; where:
!&gt;    S is a m-by-n diagonal sign matrix with the diagonal D, so that
!&gt;    D(i) = S(i,i), 1 &lt;= i &lt;= min(M,N). The diagonal D is constructed
!&gt;    as D(i)=-SIGN(A(i,i)), where A(i,i) is the value after performing
!&gt;    i-1 steps of Gaussian elimination. This means that the diagonal
!&gt;    element at each step of  Gaussian elimination is at
!&gt;    least one in absolute value (so that division-by-zero not
!&gt;    possible during the division by the diagonal element);
!&gt;
!&gt;    L is a M-by-N lower triangular matrix with unit diagonal elements
!&gt;    (lower trapezoidal if M &gt; N);
!&gt;
!&gt;    and U is a M-by-N upper triangular matrix
!&gt;    (upper trapezoidal if M &lt; N).
!&gt;
!&gt; This routine is an auxiliary routine used in the Householder
!&gt; reconstruction routine SORHR_COL. In SORHR_COL, this routine is
!&gt; applied to an M-by-N matrix A with orthonormal columns, where each
!&gt; element is bounded by one in absolute value. With the choice of
!&gt; the matrix S above, one can show that the diagonal element at each
!&gt; step of Gaussian elimination is the largest (in absolute value) in
!&gt; the column on or below the diagonal, so that no pivoting is required
!&gt; for numerical stability [1].
!&gt;
!&gt; For more details on the Householder reconstruction algorithm,
!&gt; including the modified LU factorization, see [1].
!&gt;
!&gt; This is the recursive version of the LU factorization algorithm.
!&gt; Denote A - S by B. The algorithm divides the matrix B into four
!&gt; submatrices:
!&gt;
!&gt;        [  B11 | B12  ]  where B11 is n1 by n1,
!&gt;    B = [ -----|----- ]        B21 is (m-n1) by n1,
!&gt;        [  B21 | B22  ]        B12 is n1 by n2,
!&gt;                               B22 is (m-n1) by n2,
!&gt;                               with n1 = min(m,n)/2, n2 = n-n1.
!&gt;
!&gt;
!&gt; The subroutine calls itself to factor B11, solves for B21,
!&gt; solves for B12, updates B22, then calls itself to factor B22.
!&gt;
!&gt; For more details on the recursive LU algorithm, see [2].
!&gt;
!&gt; SLAORHR_COL_GETRFNP2 is called to factorize a block by the blocked
!&gt; routine SLAORHR_COL_GETRFNP, which uses blocked code calling
!&gt; Level 3 BLAS to update the submatrix. However, SLAORHR_COL_GETRFNP2
!&gt; is self-sufficient and can be used without SLAORHR_COL_GETRFNP.
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt;
!&gt; [2] , F. Gustavson, IBM J. of Res. and Dev.,
!&gt;     vol. 41, no. 6, pp. 737-755, 1997.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A-S=L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension min(M,N)
!&gt;          The diagonal elements of the diagonal M-by-N sign matrix S,
!&gt;          D(i) = S(i,i), where 1 &lt;= i &lt;= min(M,N). The elements can
!&gt;          be only plus or minus one.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>recursive subroutine zlaunhr_col_getrfnp2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) d, integer info)</h3>
<p><b>ZLAUNHR_COL_GETRFNP2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAUNHR_COL_GETRFNP2 computes the modified LU factorization without
!&gt; pivoting of a complex general M-by-N matrix A. The factorization has
!&gt; the form:
!&gt;
!&gt;     A - S = L * U,
!&gt;
!&gt; where:
!&gt;    S is a m-by-n diagonal sign matrix with the diagonal D, so that
!&gt;    D(i) = S(i,i), 1 &lt;= i &lt;= min(M,N). The diagonal D is constructed
!&gt;    as D(i)=-SIGN(A(i,i)), where A(i,i) is the value after performing
!&gt;    i-1 steps of Gaussian elimination. This means that the diagonal
!&gt;    element at each step of  Gaussian elimination is at
!&gt;    least one in absolute value (so that division-by-zero not
!&gt;    possible during the division by the diagonal element);
!&gt;
!&gt;    L is a M-by-N lower triangular matrix with unit diagonal elements
!&gt;    (lower trapezoidal if M &gt; N);
!&gt;
!&gt;    and U is a M-by-N upper triangular matrix
!&gt;    (upper trapezoidal if M &lt; N).
!&gt;
!&gt; This routine is an auxiliary routine used in the Householder
!&gt; reconstruction routine ZUNHR_COL. In ZUNHR_COL, this routine is
!&gt; applied to an M-by-N matrix A with orthonormal columns, where each
!&gt; element is bounded by one in absolute value. With the choice of
!&gt; the matrix S above, one can show that the diagonal element at each
!&gt; step of Gaussian elimination is the largest (in absolute value) in
!&gt; the column on or below the diagonal, so that no pivoting is required
!&gt; for numerical stability [1].
!&gt;
!&gt; For more details on the Householder reconstruction algorithm,
!&gt; including the modified LU factorization, see [1].
!&gt;
!&gt; This is the recursive version of the LU factorization algorithm.
!&gt; Denote A - S by B. The algorithm divides the matrix B into four
!&gt; submatrices:
!&gt;
!&gt;        [  B11 | B12  ]  where B11 is n1 by n1,
!&gt;    B = [ -----|----- ]        B21 is (m-n1) by n1,
!&gt;        [  B21 | B22  ]        B12 is n1 by n2,
!&gt;                               B22 is (m-n1) by n2,
!&gt;                               with n1 = min(m,n)/2, n2 = n-n1.
!&gt;
!&gt;
!&gt; The subroutine calls itself to factor B11, solves for B21,
!&gt; solves for B12, updates B22, then calls itself to factor B22.
!&gt;
!&gt; For more details on the recursive LU algorithm, see [2].
!&gt;
!&gt; ZLAUNHR_COL_GETRFNP2 is called to factorize a block by the blocked
!&gt; routine ZLAUNHR_COL_GETRFNP, which uses blocked code calling
!&gt; Level 3 BLAS to update the submatrix. However, ZLAUNHR_COL_GETRFNP2
!&gt; is self-sufficient and can be used without ZLAUNHR_COL_GETRFNP.
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt;
!&gt; [2] , F. Gustavson, IBM J. of Res. and Dev.,
!&gt;     vol. 41, no. 6, pp. 737-755, 1997.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A-S=L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension min(M,N)
!&gt;          The diagonal elements of the diagonal M-by-N sign matrix S,
!&gt;          D(i) = S(i,i), where 1 &lt;= i &lt;= min(M,N). The elements can be
!&gt;          only ( +1.0, 0.0 ) or (-1.0, 0.0 ).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
