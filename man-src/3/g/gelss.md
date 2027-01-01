---
title: "gelss(3)"
name: "gelss"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelss/"
description: "gelss – gelss: least squares using SVD, QR iteration"
---

<p>gelss – gelss: least squares using SVD, QR iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgelss (m, n, nrhs, a, lda, b, ldb, s, rcond, rank, work, lwork, rwork, info) CGELSS solves overdetermined or underdetermined systems for GE matrices subroutine dgelss (m, n, nrhs, a, lda, b, ldb, s, rcond, rank, work, lwork, info) DGELSS solves overdetermined or underdetermined systems for GE matrices subroutine sgelss (m, n, nrhs, a, lda, b, ldb, s, rcond, rank, work, lwork, info) SGELSS solves overdetermined or underdetermined systems for GE matrices subroutine zgelss (m, n, nrhs, a, lda, b, ldb, s, rcond, rank, work, lwork, rwork, info) ZGELSS solves overdetermined or underdetermined systems for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgelss (integer m, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, real, dimension( * ) s, real rcond, integer rank, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGELSS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGELSS computes the minimum norm solution to a complex linear
!&gt; least squares problem:
!&gt;
!&gt; Minimize 2-norm(| b - A*x |).
!&gt;
!&gt; using the singular value decomposition (SVD) of A. A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution matrix
!&gt; X.
!&gt;
!&gt; The effective rank of A is determined by treating as zero those
!&gt; singular values which are less than RCOND times the largest singular
!&gt; value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the first min(m,n) rows of A are overwritten with
!&gt;          its right singular vectors, stored rowwise.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, B is overwritten by the N-by-NRHS solution matrix X.
!&gt;          If m &gt;= n and RANK = n, the residual sum-of-squares for
!&gt;          the solution in the i-th column is given by the sum of
!&gt;          squares of the modulus of elements n+1:m in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A in decreasing order.
!&gt;          The condition number of A in the 2-norm = S(1)/S(min(m,n)).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          RCOND is used to determine the effective rank of A.
!&gt;          Singular values S(i) &lt;= RCOND*S(1) are treated as zero.
!&gt;          If RCOND &lt; 0, machine precision is used instead.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the number of singular values
!&gt;          which are greater than RCOND*S(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1, and also:
!&gt;          LWORK &gt;=  2*min(M,N) + max(M,N,NRHS)
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (5*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the algorithm for computing the SVD failed to converge;
!&gt;                if INFO = i, i off-diagonal elements of an intermediate
!&gt;                bidiagonal form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgelss (integer m, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) s, double precision rcond, integer rank, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGELSS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGELSS computes the minimum norm solution to a real linear least
!&gt; squares problem:
!&gt;
!&gt; Minimize 2-norm(| b - A*x |).
!&gt;
!&gt; using the singular value decomposition (SVD) of A. A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution matrix
!&gt; X.
!&gt;
!&gt; The effective rank of A is determined by treating as zero those
!&gt; singular values which are less than RCOND times the largest singular
!&gt; value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the first min(m,n) rows of A are overwritten with
!&gt;          its right singular vectors, stored rowwise.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, B is overwritten by the N-by-NRHS solution
!&gt;          matrix X.  If m &gt;= n and RANK = n, the residual
!&gt;          sum-of-squares for the solution in the i-th column is given
!&gt;          by the sum of squares of elements n+1:m in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,max(M,N)).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A in decreasing order.
!&gt;          The condition number of A in the 2-norm = S(1)/S(min(m,n)).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          RCOND is used to determine the effective rank of A.
!&gt;          Singular values S(i) &lt;= RCOND*S(1) are treated as zero.
!&gt;          If RCOND &lt; 0, machine precision is used instead.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the number of singular values
!&gt;          which are greater than RCOND*S(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1, and also:
!&gt;          LWORK &gt;= 3*min(M,N) + max( 2*min(M,N), max(M,N), NRHS )
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the algorithm for computing the SVD failed to converge;
!&gt;                if INFO = i, i off-diagonal elements of an intermediate
!&gt;                bidiagonal form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgelss (integer m, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) s, real rcond, integer rank, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGELSS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGELSS computes the minimum norm solution to a real linear least
!&gt; squares problem:
!&gt;
!&gt; Minimize 2-norm(| b - A*x |).
!&gt;
!&gt; using the singular value decomposition (SVD) of A. A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution matrix
!&gt; X.
!&gt;
!&gt; The effective rank of A is determined by treating as zero those
!&gt; singular values which are less than RCOND times the largest singular
!&gt; value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the first min(m,n) rows of A are overwritten with
!&gt;          its right singular vectors, stored rowwise.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, B is overwritten by the N-by-NRHS solution
!&gt;          matrix X.  If m &gt;= n and RANK = n, the residual
!&gt;          sum-of-squares for the solution in the i-th column is given
!&gt;          by the sum of squares of elements n+1:m in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,max(M,N)).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (min(M,N))
!&gt;          The singular values of A in decreasing order.
!&gt;          The condition number of A in the 2-norm = S(1)/S(min(m,n)).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          RCOND is used to determine the effective rank of A.
!&gt;          Singular values S(i) &lt;= RCOND*S(1) are treated as zero.
!&gt;          If RCOND &lt; 0, machine precision is used instead.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the number of singular values
!&gt;          which are greater than RCOND*S(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1, and also:
!&gt;          LWORK &gt;= 3*min(M,N) + max( 2*min(M,N), max(M,N), NRHS )
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the algorithm for computing the SVD failed to converge;
!&gt;                if INFO = i, i off-diagonal elements of an intermediate
!&gt;                bidiagonal form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgelss (integer m, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) s, double precision rcond, integer rank, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGELSS solves overdetermined or underdetermined systems for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGELSS computes the minimum norm solution to a complex linear
!&gt; least squares problem:
!&gt;
!&gt; Minimize 2-norm(| b - A*x |).
!&gt;
!&gt; using the singular value decomposition (SVD) of A. A is an M-by-N
!&gt; matrix which may be rank-deficient.
!&gt;
!&gt; Several right hand side vectors b and solution vectors x can be
!&gt; handled in a single call; they are stored as the columns of the
!&gt; M-by-NRHS right hand side matrix B and the N-by-NRHS solution matrix
!&gt; X.
!&gt;
!&gt; The effective rank of A is determined by treating as zero those
!&gt; singular values which are less than RCOND times the largest singular
!&gt; value.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X. NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the first min(m,n) rows of A are overwritten with
!&gt;          its right singular vectors, stored rowwise.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the M-by-NRHS right hand side matrix B.
!&gt;          On exit, B is overwritten by the N-by-NRHS solution matrix X.
!&gt;          If m &gt;= n and RANK = n, the residual sum-of-squares for
!&gt;          the solution in the i-th column is given by the sum of
!&gt;          squares of the modulus of elements n+1:m in that column.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (min(M,N))
!&gt;          The singular values of A in decreasing order.
!&gt;          The condition number of A in the 2-norm = S(1)/S(min(m,n)).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          RCOND is used to determine the effective rank of A.
!&gt;          Singular values S(i) &lt;= RCOND*S(1) are treated as zero.
!&gt;          If RCOND &lt; 0, machine precision is used instead.
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;          The effective rank of A, i.e., the number of singular values
!&gt;          which are greater than RCOND*S(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1, and also:
!&gt;          LWORK &gt;=  2*min(M,N) + max(M,N,NRHS)
!&gt;          For good performance, LWORK should generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (5*min(M,N))
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  the algorithm for computing the SVD failed to converge;
!&gt;                if INFO = i, i off-diagonal elements of an intermediate
!&gt;                bidiagonal form did not converge to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
