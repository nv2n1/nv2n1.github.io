---
title: "geqr(3)"
name: "geqr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geqr/"
description: "geqr – geqr: QR factor, flexible"
---

<p>geqr – geqr: QR factor, flexible</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeqr (m, n, a, lda, t, tsize, work, lwork, info) CGEQR subroutine dgeqr (m, n, a, lda, t, tsize, work, lwork, info) DGEQR subroutine sgeqr (m, n, a, lda, t, tsize, work, lwork, info) SGEQR subroutine zgeqr (m, n, a, lda, t, tsize, work, lwork, info) ZGEQR</p> <h2>Function Documentation</h2> <h3>subroutine cgeqr (integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) t, integer tsize, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEQR computes a QR factorization of a complex M-by-N matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix;
!&gt;    R is an upper-triangular N-by-N matrix;
!&gt;    0 is a (M-N)-by-N zero matrix, if M &gt; N.
!&gt;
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix R
!&gt;          (R is upper triangular if M &gt;= N);
!&gt;          the elements below the diagonal are used to store part of the 
!&gt;          data structure to represent Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (MAX(5,TSIZE))
!&gt;          On exit, if INFO = 0, T(1) returns optimal (or either minimal 
!&gt;          or optimal, if query is assumed) TSIZE. See TSIZE for details.
!&gt;          Remaining T contains part of the data structure used to represent Q.
!&gt;          If one wants to apply or construct Q, then one needs to keep T 
!&gt;          (in addition to A) and pass it to further subroutines.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          If TSIZE &gt;= 5, the dimension of the array T.
!&gt;          If TSIZE = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If TSIZE = -1, the routine calculates optimal size of T for the 
!&gt;          optimum performance and returns this value in T(1).
!&gt;          If TSIZE = -2, the routine calculates minimal size of T and 
!&gt;          returns this value in T(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; The goal of the interface is to give maximum freedom to the developers for
!&gt; creating any QR factorization algorithm they wish. The triangular 
!&gt; (trapezoidal) R has to be stored in the upper part of A. The lower part of A
!&gt; and the array T can be used to store any relevant information for applying or
!&gt; constructing the Q factor. The WORK array can safely be discarded after exit.
!&gt;
!&gt; Caution: One should not expect the sizes of T and WORK to be the same from one 
!&gt; LAPACK implementation to the other, or even from one execution to the other.
!&gt; A workspace query (for T and WORK) is needed at each execution. However, 
!&gt; for a given execution, the size of T and WORK are fixed and will not change 
!&gt; from one query to the next.
!&gt;
!&gt; </pre> <p><b>Further Details particular to this LAPACK implementation:</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not 
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           CLATSQR or CGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, CGEQR will use either
!&gt;  CLATSQR (if the matrix is tall-and-skinny) or CGEQRT to compute
!&gt;  the QR factorization.
!&gt;
!&gt; </pre> <h3>subroutine dgeqr (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) t, integer tsize, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEQR computes a QR factorization of a real M-by-N matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix;
!&gt;    R is an upper-triangular N-by-N matrix;
!&gt;    0 is a (M-N)-by-N zero matrix, if M &gt; N.
!&gt;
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix R
!&gt;          (R is upper triangular if M &gt;= N);
!&gt;          the elements below the diagonal are used to store part of the 
!&gt;          data structure to represent Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (MAX(5,TSIZE))
!&gt;          On exit, if INFO = 0, T(1) returns optimal (or either minimal 
!&gt;          or optimal, if query is assumed) TSIZE. See TSIZE for details.
!&gt;          Remaining T contains part of the data structure used to represent Q.
!&gt;          If one wants to apply or construct Q, then one needs to keep T 
!&gt;          (in addition to A) and pass it to further subroutines.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          If TSIZE &gt;= 5, the dimension of the array T.
!&gt;          If TSIZE = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If TSIZE = -1, the routine calculates optimal size of T for the 
!&gt;          optimum performance and returns this value in T(1).
!&gt;          If TSIZE = -2, the routine calculates minimal size of T and 
!&gt;          returns this value in T(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; The goal of the interface is to give maximum freedom to the developers for
!&gt; creating any QR factorization algorithm they wish. The triangular 
!&gt; (trapezoidal) R has to be stored in the upper part of A. The lower part of A
!&gt; and the array T can be used to store any relevant information for applying or
!&gt; constructing the Q factor. The WORK array can safely be discarded after exit.
!&gt;
!&gt; Caution: One should not expect the sizes of T and WORK to be the same from one 
!&gt; LAPACK implementation to the other, or even from one execution to the other.
!&gt; A workspace query (for T and WORK) is needed at each execution. However, 
!&gt; for a given execution, the size of T and WORK are fixed and will not change 
!&gt; from one query to the next.
!&gt;
!&gt; </pre> <p><b>Further Details particular to this LAPACK implementation:</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not 
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           DLATSQR or DGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, DGEQR will use either
!&gt;  DLATSQR (if the matrix is tall-and-skinny) or DGEQRT to compute
!&gt;  the QR factorization.
!&gt;
!&gt; </pre> <h3>subroutine sgeqr (integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) t, integer tsize, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEQR computes a QR factorization of a real M-by-N matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix;
!&gt;    R is an upper-triangular N-by-N matrix;
!&gt;    0 is a (M-N)-by-N zero matrix, if M &gt; N.
!&gt;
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix R
!&gt;          (R is upper triangular if M &gt;= N);
!&gt;          the elements below the diagonal are used to store part of the 
!&gt;          data structure to represent Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (MAX(5,TSIZE))
!&gt;          On exit, if INFO = 0, T(1) returns optimal (or either minimal 
!&gt;          or optimal, if query is assumed) TSIZE. See TSIZE for details.
!&gt;          Remaining T contains part of the data structure used to represent Q.
!&gt;          If one wants to apply or construct Q, then one needs to keep T 
!&gt;          (in addition to A) and pass it to further subroutines.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          If TSIZE &gt;= 5, the dimension of the array T.
!&gt;          If TSIZE = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If TSIZE = -1, the routine calculates optimal size of T for the 
!&gt;          optimum performance and returns this value in T(1).
!&gt;          If TSIZE = -2, the routine calculates minimal size of T and 
!&gt;          returns this value in T(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; The goal of the interface is to give maximum freedom to the developers for
!&gt; creating any QR factorization algorithm they wish. The triangular 
!&gt; (trapezoidal) R has to be stored in the upper part of A. The lower part of A
!&gt; and the array T can be used to store any relevant information for applying or
!&gt; constructing the Q factor. The WORK array can safely be discarded after exit.
!&gt;
!&gt; Caution: One should not expect the sizes of T and WORK to be the same from one 
!&gt; LAPACK implementation to the other, or even from one execution to the other.
!&gt; A workspace query (for T and WORK) is needed at each execution. However, 
!&gt; for a given execution, the size of T and WORK are fixed and will not change 
!&gt; from one query to the next.
!&gt;
!&gt; </pre> <p><b>Further Details particular to this LAPACK implementation:</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not 
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           SLATSQR or SGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, SGEQR will use either
!&gt;  SLATSQR (if the matrix is tall-and-skinny) or SGEQRT to compute
!&gt;  the QR factorization.
!&gt;
!&gt; </pre> <h3>subroutine zgeqr (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) t, integer tsize, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGEQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEQR computes a QR factorization of a complex M-by-N matrix A:
!&gt;
!&gt;    A = Q * ( R ),
!&gt;            ( 0 )
!&gt;
!&gt; where:
!&gt;
!&gt;    Q is a M-by-M orthogonal matrix;
!&gt;    R is an upper-triangular N-by-N matrix;
!&gt;    0 is a (M-N)-by-N zero matrix, if M &gt; N.
!&gt;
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
!&gt;          On entry, the M-by-N matrix A.
!&gt;          On exit, the elements on and above the diagonal of the array
!&gt;          contain the min(M,N)-by-N upper trapezoidal matrix R
!&gt;          (R is upper triangular if M &gt;= N);
!&gt;          the elements below the diagonal are used to store part of the 
!&gt;          data structure to represent Q.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (MAX(5,TSIZE))
!&gt;          On exit, if INFO = 0, T(1) returns optimal (or either minimal 
!&gt;          or optimal, if query is assumed) TSIZE. See TSIZE for details.
!&gt;          Remaining T contains part of the data structure used to represent Q.
!&gt;          If one wants to apply or construct Q, then one needs to keep T 
!&gt;          (in addition to A) and pass it to further subroutines.
!&gt; </pre>
<p><i>TSIZE</i></p>

<pre>!&gt;          TSIZE is INTEGER
!&gt;          If TSIZE &gt;= 5, the dimension of the array T.
!&gt;          If TSIZE = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If TSIZE = -1, the routine calculates optimal size of T for the 
!&gt;          optimum performance and returns this value in T(1).
!&gt;          If TSIZE = -2, the routine calculates minimal size of T and 
!&gt;          returns this value in T(1).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) contains optimal (or either minimal
!&gt;          or optimal, if query was assumed) LWORK.
!&gt;          See LWORK for details.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= 1.
!&gt;          If LWORK = -1 or -2, then a workspace query is assumed. The routine
!&gt;          only calculates the sizes of the T and WORK arrays, returns these
!&gt;          values as the first entries of the T and WORK arrays, and no error
!&gt;          message related to T or WORK is issued by XERBLA.
!&gt;          If LWORK = -1, the routine calculates optimal size of WORK for the
!&gt;          optimal performance and returns this value in WORK(1).
!&gt;          If LWORK = -2, the routine calculates minimal size of WORK and 
!&gt;          returns this value in WORK(1).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details</b></p> 

<pre>!&gt;
!&gt; The goal of the interface is to give maximum freedom to the developers for
!&gt; creating any QR factorization algorithm they wish. The triangular 
!&gt; (trapezoidal) R has to be stored in the upper part of A. The lower part of A
!&gt; and the array T can be used to store any relevant information for applying or
!&gt; constructing the Q factor. The WORK array can safely be discarded after exit.
!&gt;
!&gt; Caution: One should not expect the sizes of T and WORK to be the same from one 
!&gt; LAPACK implementation to the other, or even from one execution to the other.
!&gt; A workspace query (for T and WORK) is needed at each execution. However, 
!&gt; for a given execution, the size of T and WORK are fixed and will not change 
!&gt; from one query to the next.
!&gt;
!&gt; </pre> <p><b>Further Details particular to this LAPACK implementation:</b></p> 

<pre>!&gt;
!&gt; These details are particular for this LAPACK implementation. Users should not 
!&gt; take them for granted. These details may change in the future, and are not likely
!&gt; true for another LAPACK implementation. These details are relevant if one wants
!&gt; to try to understand the code. They are not part of the interface.
!&gt;
!&gt; In this version,
!&gt;
!&gt;          T(2): row block size (MB)
!&gt;          T(3): column block size (NB)
!&gt;          T(6:TSIZE): data structure needed for Q, computed by
!&gt;                           ZLATSQR or ZGEQRT
!&gt;
!&gt;  Depending on the matrix dimensions M and N, and row and column
!&gt;  block sizes MB and NB returned by ILAENV, ZGEQR will use either
!&gt;  ZLATSQR (if the matrix is tall-and-skinny) or ZGEQRT to compute
!&gt;  the QR factorization.
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
