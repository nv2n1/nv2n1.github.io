---
title: "la_gbrcond(3)"
name: "la_gbrcond"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_gbrcond/"
description: "la_gbrcond – la_gbrcond: Skeel condition number estimate"
---

<p>la_gbrcond – la_gbrcond: Skeel condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_gbrcond_c (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, c, capply, info, work, rwork) CLA_GBRCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for general banded matrices. real function cla_gbrcond_x (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, x, info, work, rwork) CLA_GBRCOND_X computes the infinity norm condition number of op(A)*diag(x) for general banded matrices. double precision function dla_gbrcond (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, cmode, c, info, work, iwork) DLA_GBRCOND estimates the Skeel condition number for a general banded matrix. real function sla_gbrcond (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, cmode, c, info, work, iwork) SLA_GBRCOND estimates the Skeel condition number for a general banded matrix. double precision function zla_gbrcond_c (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, c, capply, info, work, rwork) ZLA_GBRCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for general banded matrices. double precision function zla_gbrcond_x (trans, n, kl, ku, ab, ldab, afb, ldafb, ipiv, x, info, work, rwork) ZLA_GBRCOND_X computes the infinity norm condition number of op(A)*diag(x) for general banded matrices.</p> <h2>Function Documentation</h2> <h3>real function cla_gbrcond_c (character trans, integer n, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, real, dimension( * ) c, logical capply, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_GBRCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for general banded matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_GBRCOND_C Computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a REAL vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by CGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by CGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The vector C in the formula op(A) * inv(diag(C)).
!&gt; </pre>
<p><i>CAPPLY</i></p>

<pre>!&gt;          CAPPLY is LOGICAL
!&gt;     If .TRUE. then access the vector C in the formula above.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function cla_gbrcond_x (character trans, integer n, integer kl, integer ku, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, complex, dimension( * ) x, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_GBRCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for general banded matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_GBRCOND_X Computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by CGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by CGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;     The vector X in the formula op(A) * diag(X).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function dla_gbrcond (character trans, integer n, integer kl, integer ku, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, integer cmode, double precision, dimension( * ) c, integer info, double precision, dimension( * ) work, integer, dimension( * ) iwork)</h3>
<p><b>DLA_GBRCOND</b> estimates the Skeel condition number for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLA_GBRCOND Estimates the Skeel condition number of  op(A) * op2(C)
!&gt;    where op2 is determined by CMODE as follows
!&gt;    CMODE =  1    op2(C) = C
!&gt;    CMODE =  0    op2(C) = I
!&gt;    CMODE = -1    op2(C) = inv(C)
!&gt;    The Skeel condition number  cond(A) = norminf( |inv(A)||A| )
!&gt;    is computed by computing scaling factors R such that
!&gt;    diag(R)*A*op2(C) is row equilibrated and computing the standard
!&gt;    infinity-norm condition number.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is DOUBLE PRECISION array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by DGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by DGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>CMODE</i></p>

<pre>!&gt;          CMODE is INTEGER
!&gt;     Determines op2(C) in the formula op(A) * op2(C) as follows:
!&gt;     CMODE =  1    op2(C) = C
!&gt;     CMODE =  0    op2(C) = I
!&gt;     CMODE = -1    op2(C) = inv(C)
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The vector C in the formula op(A) * op2(C).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (5*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_gbrcond (character trans, integer n, integer kl, integer ku, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, integer cmode, real, dimension( * ) c, integer info, real, dimension( * ) work, integer, dimension( * ) iwork)</h3>
<p><b>SLA_GBRCOND</b> estimates the Skeel condition number for a general banded matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLA_GBRCOND Estimates the Skeel condition number of  op(A) * op2(C)
!&gt;    where op2 is determined by CMODE as follows
!&gt;    CMODE =  1    op2(C) = C
!&gt;    CMODE =  0    op2(C) = I
!&gt;    CMODE = -1    op2(C) = inv(C)
!&gt;    The Skeel condition number  cond(A) = norminf( |inv(A)||A| )
!&gt;    is computed by computing scaling factors R such that
!&gt;    diag(R)*A*op2(C) is row equilibrated and computing the standard
!&gt;    infinity-norm condition number.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is REAL array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by SGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by SGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>CMODE</i></p>

<pre>!&gt;          CMODE is INTEGER
!&gt;     Determines op2(C) in the formula op(A) * op2(C) as follows:
!&gt;     CMODE =  1    op2(C) = C
!&gt;     CMODE =  0    op2(C) = I
!&gt;     CMODE = -1    op2(C) = inv(C)
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The vector C in the formula op(A) * op2(C).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (5*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_gbrcond_c (character trans, integer n, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, double precision, dimension( * ) c, logical capply, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_GBRCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for general banded matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_GBRCOND_C Computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a DOUBLE PRECISION vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX*16 array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by ZGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by ZGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The vector C in the formula op(A) * inv(diag(C)).
!&gt; </pre>
<p><i>CAPPLY</i></p>

<pre>!&gt;          CAPPLY is LOGICAL
!&gt;     If .TRUE. then access the vector C in the formula above.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_gbrcond_x (character trans, integer n, integer kl, integer ku, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, complex*16, dimension( * ) x, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_GBRCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for general banded matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_GBRCOND_X Computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX*16 vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX*16 array, dimension (LDAFB,N)
!&gt;     Details of the LU factorization of the band matrix A, as
!&gt;     computed by ZGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     The pivot indices from the factorization A = P*L*U
!&gt;     as computed by ZGBTRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;     The vector X in the formula op(A) * diag(X).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;     i &gt; 0:  The ith argument is invalid.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
