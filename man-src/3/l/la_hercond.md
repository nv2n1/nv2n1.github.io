---
title: "la_hercond(3)"
name: "la_hercond"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_hercond/"
description: "la_hercond – la_hercond: Skeel condition number estimate"
---

<p>la_hercond – la_hercond: Skeel condition number estimate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real function cla_hercond_c (uplo, n, a, lda, af, ldaf, ipiv, c, capply, info, work, rwork) CLA_HERCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for Hermitian indefinite matrices. real function cla_hercond_x (uplo, n, a, lda, af, ldaf, ipiv, x, info, work, rwork) CLA_HERCOND_X computes the infinity norm condition number of op(A)*diag(x) for Hermitian indefinite matrices. real function cla_syrcond_c (uplo, n, a, lda, af, ldaf, ipiv, c, capply, info, work, rwork) CLA_SYRCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for symmetric indefinite matrices. real function cla_syrcond_x (uplo, n, a, lda, af, ldaf, ipiv, x, info, work, rwork) CLA_SYRCOND_X computes the infinity norm condition number of op(A)*diag(x) for symmetric indefinite matrices. double precision function dla_syrcond (uplo, n, a, lda, af, ldaf, ipiv, cmode, c, info, work, iwork) DLA_SYRCOND estimates the Skeel condition number for a symmetric indefinite matrix. real function sla_syrcond (uplo, n, a, lda, af, ldaf, ipiv, cmode, c, info, work, iwork) SLA_SYRCOND estimates the Skeel condition number for a symmetric indefinite matrix. double precision function zla_hercond_c (uplo, n, a, lda, af, ldaf, ipiv, c, capply, info, work, rwork) ZLA_HERCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for Hermitian indefinite matrices. double precision function zla_hercond_x (uplo, n, a, lda, af, ldaf, ipiv, x, info, work, rwork) ZLA_HERCOND_X computes the infinity norm condition number of op(A)*diag(x) for Hermitian indefinite matrices. double precision function zla_syrcond_c (uplo, n, a, lda, af, ldaf, ipiv, c, capply, info, work, rwork) ZLA_SYRCOND_C computes the infinity norm condition number of op(A)*inv(diag(c)) for symmetric indefinite matrices. double precision function zla_syrcond_x (uplo, n, a, lda, af, ldaf, ipiv, x, info, work, rwork) ZLA_SYRCOND_X computes the infinity norm condition number of op(A)*diag(x) for symmetric indefinite matrices.</p> <h2>Function Documentation</h2> <h3>real function cla_hercond_c (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension ( * ) c, logical capply, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_HERCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for Hermitian indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_HERCOND_C computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a REAL vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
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

<p>NAG Ltd.</p> <h3>real function cla_hercond_x (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex, dimension( * ) x, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_HERCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for Hermitian indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_HERCOND_X computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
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

<p>NAG Ltd.</p> <h3>real function cla_syrcond_c (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) c, logical capply, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_SYRCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for symmetric indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_SYRCOND_C Computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a REAL vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CSYTRF.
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

<p>NAG Ltd.</p> <h3>real function cla_syrcond_x (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex, dimension( * ) x, integer info, complex, dimension( * ) work, real, dimension( * ) rwork)</h3>
<p><b>CLA_SYRCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for symmetric indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CLA_SYRCOND_X Computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CSYTRF.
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

<p>NAG Ltd.</p> <h3>double precision function dla_syrcond (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, integer cmode, double precision, dimension( * ) c, integer info, double precision, dimension( * ) work, integer, dimension( * ) iwork)</h3>
<p><b>DLA_SYRCOND</b> estimates the Skeel condition number for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DLA_SYRCOND estimates the Skeel condition number of  op(A) * op2(C)
!&gt;    where op2 is determined by CMODE as follows
!&gt;    CMODE =  1    op2(C) = C
!&gt;    CMODE =  0    op2(C) = I
!&gt;    CMODE = -1    op2(C) = inv(C)
!&gt;    The Skeel condition number cond(A) = norminf( |inv(A)||A| )
!&gt;    is computed by computing scaling factors R such that
!&gt;    diag(R)*A*op2(C) is row equilibrated and computing the standard
!&gt;    infinity-norm condition number.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by DSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by DSYTRF.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>real function sla_syrcond (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, integer cmode, real, dimension( * ) c, integer info, real, dimension( * ) work, integer, dimension( * ) iwork)</h3>
<p><b>SLA_SYRCOND</b> estimates the Skeel condition number for a symmetric indefinite matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SLA_SYRCOND estimates the Skeel condition number of  op(A) * op2(C)
!&gt;    where op2 is determined by CMODE as follows
!&gt;    CMODE =  1    op2(C) = C
!&gt;    CMODE =  0    op2(C) = I
!&gt;    CMODE = -1    op2(C) = inv(C)
!&gt;    The Skeel condition number cond(A) = norminf( |inv(A)||A| )
!&gt;    is computed by computing scaling factors R such that
!&gt;    diag(R)*A*op2(C) is row equilibrated and computing the standard
!&gt;    infinity-norm condition number.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by SSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by SSYTRF.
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

<pre>!&gt;          WORK is REAL array, dimension (3*N).
!&gt;     Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N).
!&gt;     Workspace.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>double precision function zla_hercond_c (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension ( * ) c, logical capply, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_HERCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for Hermitian indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_HERCOND_C computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a DOUBLE PRECISION vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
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

<p>NAG Ltd.</p> <h3>double precision function zla_hercond_x (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex*16, dimension( * ) x, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_HERCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for Hermitian indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_HERCOND_X computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX*16 vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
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

<p>NAG Ltd.</p> <h3>double precision function zla_syrcond_c (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) c, logical capply, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_SYRCOND_C</b> computes the infinity norm condition number of op(A)*inv(diag(c)) for symmetric indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_SYRCOND_C Computes the infinity norm condition number of
!&gt;    op(A) * inv(diag(C)) where C is a DOUBLE PRECISION vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZSYTRF.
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

<p>NAG Ltd.</p> <h3>double precision function zla_syrcond_x (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex*16, dimension( * ) x, integer info, complex*16, dimension( * ) work, double precision, dimension( * ) rwork)</h3>
<p><b>ZLA_SYRCOND_X</b> computes the infinity norm condition number of op(A)*diag(x) for symmetric indefinite matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZLA_SYRCOND_X Computes the infinity norm condition number of
!&gt;    op(A) * diag(X) where X is a COMPLEX*16 vector.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZSYTRF.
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
