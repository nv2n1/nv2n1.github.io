---
title: "gghd3(3)"
name: "gghd3"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gghd3/"
description: "gghd3 – gghd3: reduction to Hessenberg, level 3"
---

<p>gghd3 – gghd3: reduction to Hessenberg, level 3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgghd3 (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, work, lwork, info) CGGHD3 subroutine dgghd3 (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, work, lwork, info) DGGHD3 subroutine sgghd3 (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, work, lwork, info) SGGHD3 subroutine zgghd3 (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, work, lwork, info) ZGGHD3</p> <h2>Function Documentation</h2> <h3>subroutine cgghd3 (character compq, character compz, integer n, integer ilo, integer ihi, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGGHD3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; CGGHD3 reduces a pair of complex matrices (A,B) to generalized upper
!&gt; Hessenberg form using unitary transformations, where A is a
!&gt; general matrix and B is upper triangular.  The form of the
!&gt; generalized eigenvalue problem is
!&gt;    A*x = lambda*B*x,
!&gt; and B is typically made upper triangular by computing its QR
!&gt; factorization and moving the unitary matrix Q to the left side
!&gt; of the equation.
!&gt;
!&gt; This subroutine simultaneously reduces A to a Hessenberg matrix H:
!&gt;    Q**H*A*Z = H
!&gt; and transforms B to another upper triangular matrix T:
!&gt;    Q**H*B*Z = T
!&gt; in order to reduce the problem to its standard form
!&gt;    H*y = lambda*T*y
!&gt; where y = Z**H*x.
!&gt;
!&gt; The unitary matrices Q and Z are determined as products of Givens
!&gt; rotations.  They may either be formed explicitly, or they may be
!&gt; postmultiplied into input matrices Q1 and Z1, so that
!&gt;
!&gt;      Q1 * A * Z1**H = (Q1*Q) * H * (Z1*Z)**H
!&gt;
!&gt;      Q1 * B * Z1**H = (Q1*Q) * T * (Z1*Z)**H
!&gt;
!&gt; If Q1 is the unitary matrix from the QR factorization of B in the
!&gt; original equation A*x = lambda*B*x, then CGGHD3 reduces the original
!&gt; problem to generalized Hessenberg form.
!&gt;
!&gt; This is a blocked variant of CGGHRD, using matrix-matrix
!&gt; multiplications for parts of the computation to enhance performance.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': do not compute Q;
!&gt;          = 'I': Q is initialized to the unit matrix, and the
!&gt;                 unitary matrix Q is returned;
!&gt;          = 'V': Q must contain a unitary matrix Q1 on entry,
!&gt;                 and the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': do not compute Z;
!&gt;          = 'I': Z is initialized to the unit matrix, and the
!&gt;                 unitary matrix Z is returned;
!&gt;          = 'V': Z must contain a unitary matrix Z1 on entry,
!&gt;                 and the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI mark the rows and columns of A which are to be
!&gt;          reduced.  It is assumed that A is already upper triangular
!&gt;          in rows and columns 1:ILO-1 and IHI+1:N.  ILO and IHI are
!&gt;          normally set by a previous call to CGGBAL; otherwise they
!&gt;          should be set to 1 and N respectively.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          rest is set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, the upper triangular matrix T = Q**H B Z.  The
!&gt;          elements below the diagonal are set to zero.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1, typically
!&gt;          from the QR factorization of B.
!&gt;          On exit, if COMPQ='I', the unitary matrix Q, and if
!&gt;          COMPQ = 'V', the product Q1*Q.
!&gt;          Not referenced if COMPQ='N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= N if COMPQ='V' or 'I'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1.
!&gt;          On exit, if COMPZ='I', the unitary matrix Z, and if
!&gt;          COMPZ = 'V', the product Z1*Z.
!&gt;          Not referenced if COMPZ='N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.
!&gt;          LDZ &gt;= N if COMPZ='V' or 'I'; LDZ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= 6*N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine reduces A to Hessenberg form and maintains B in triangular form
!&gt;  using a blocked variant of Moler and Stewart's original algorithm,
!&gt;  as described by Kagstrom, Kressner, Quintana-Orti, and Quintana-Orti
!&gt;  (BIT 2008).
!&gt; </pre> <h3>subroutine dgghd3 (character compq, character compz, integer n, integer ilo, integer ihi, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGGHD3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGHD3 reduces a pair of real matrices (A,B) to generalized upper
!&gt; Hessenberg form using orthogonal transformations, where A is a
!&gt; general matrix and B is upper triangular.  The form of the
!&gt; generalized eigenvalue problem is
!&gt;    A*x = lambda*B*x,
!&gt; and B is typically made upper triangular by computing its QR
!&gt; factorization and moving the orthogonal matrix Q to the left side
!&gt; of the equation.
!&gt;
!&gt; This subroutine simultaneously reduces A to a Hessenberg matrix H:
!&gt;    Q**T*A*Z = H
!&gt; and transforms B to another upper triangular matrix T:
!&gt;    Q**T*B*Z = T
!&gt; in order to reduce the problem to its standard form
!&gt;    H*y = lambda*T*y
!&gt; where y = Z**T*x.
!&gt;
!&gt; The orthogonal matrices Q and Z are determined as products of Givens
!&gt; rotations.  They may either be formed explicitly, or they may be
!&gt; postmultiplied into input matrices Q1 and Z1, so that
!&gt;
!&gt;      Q1 * A * Z1**T = (Q1*Q) * H * (Z1*Z)**T
!&gt;
!&gt;      Q1 * B * Z1**T = (Q1*Q) * T * (Z1*Z)**T
!&gt;
!&gt; If Q1 is the orthogonal matrix from the QR factorization of B in the
!&gt; original equation A*x = lambda*B*x, then DGGHD3 reduces the original
!&gt; problem to generalized Hessenberg form.
!&gt;
!&gt; This is a blocked variant of DGGHRD, using matrix-matrix
!&gt; multiplications for parts of the computation to enhance performance.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': do not compute Q;
!&gt;          = 'I': Q is initialized to the unit matrix, and the
!&gt;                 orthogonal matrix Q is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry,
!&gt;                 and the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': do not compute Z;
!&gt;          = 'I': Z is initialized to the unit matrix, and the
!&gt;                 orthogonal matrix Z is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry,
!&gt;                 and the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI mark the rows and columns of A which are to be
!&gt;          reduced.  It is assumed that A is already upper triangular
!&gt;          in rows and columns 1:ILO-1 and IHI+1:N.  ILO and IHI are
!&gt;          normally set by a previous call to DGGBAL; otherwise they
!&gt;          should be set to 1 and N respectively.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          rest is set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, the upper triangular matrix T = Q**T B Z.  The
!&gt;          elements below the diagonal are set to zero.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the orthogonal matrix Q1,
!&gt;          typically from the QR factorization of B.
!&gt;          On exit, if COMPQ='I', the orthogonal matrix Q, and if
!&gt;          COMPQ = 'V', the product Q1*Q.
!&gt;          Not referenced if COMPQ='N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= N if COMPQ='V' or 'I'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix Z1.
!&gt;          On exit, if COMPZ='I', the orthogonal matrix Z, and if
!&gt;          COMPZ = 'V', the product Z1*Z.
!&gt;          Not referenced if COMPZ='N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.
!&gt;          LDZ &gt;= N if COMPZ='V' or 'I'; LDZ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= 6*N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine reduces A to Hessenberg form and maintains B in triangular form
!&gt;  using a blocked variant of Moler and Stewart's original algorithm,
!&gt;  as described by Kagstrom, Kressner, Quintana-Orti, and Quintana-Orti
!&gt;  (BIT 2008).
!&gt; </pre> <h3>subroutine sgghd3 (character compq, character compz, integer n, integer ilo, integer ihi, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGGHD3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGHD3 reduces a pair of real matrices (A,B) to generalized upper
!&gt; Hessenberg form using orthogonal transformations, where A is a
!&gt; general matrix and B is upper triangular.  The form of the
!&gt; generalized eigenvalue problem is
!&gt;    A*x = lambda*B*x,
!&gt; and B is typically made upper triangular by computing its QR
!&gt; factorization and moving the orthogonal matrix Q to the left side
!&gt; of the equation.
!&gt;
!&gt; This subroutine simultaneously reduces A to a Hessenberg matrix H:
!&gt;    Q**T*A*Z = H
!&gt; and transforms B to another upper triangular matrix T:
!&gt;    Q**T*B*Z = T
!&gt; in order to reduce the problem to its standard form
!&gt;    H*y = lambda*T*y
!&gt; where y = Z**T*x.
!&gt;
!&gt; The orthogonal matrices Q and Z are determined as products of Givens
!&gt; rotations.  They may either be formed explicitly, or they may be
!&gt; postmultiplied into input matrices Q1 and Z1, so that
!&gt;
!&gt;      Q1 * A * Z1**T = (Q1*Q) * H * (Z1*Z)**T
!&gt;
!&gt;      Q1 * B * Z1**T = (Q1*Q) * T * (Z1*Z)**T
!&gt;
!&gt; If Q1 is the orthogonal matrix from the QR factorization of B in the
!&gt; original equation A*x = lambda*B*x, then SGGHD3 reduces the original
!&gt; problem to generalized Hessenberg form.
!&gt;
!&gt; This is a blocked variant of SGGHRD, using matrix-matrix
!&gt; multiplications for parts of the computation to enhance performance.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': do not compute Q;
!&gt;          = 'I': Q is initialized to the unit matrix, and the
!&gt;                 orthogonal matrix Q is returned;
!&gt;          = 'V': Q must contain an orthogonal matrix Q1 on entry,
!&gt;                 and the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': do not compute Z;
!&gt;          = 'I': Z is initialized to the unit matrix, and the
!&gt;                 orthogonal matrix Z is returned;
!&gt;          = 'V': Z must contain an orthogonal matrix Z1 on entry,
!&gt;                 and the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI mark the rows and columns of A which are to be
!&gt;          reduced.  It is assumed that A is already upper triangular
!&gt;          in rows and columns 1:ILO-1 and IHI+1:N.  ILO and IHI are
!&gt;          normally set by a previous call to SGGBAL; otherwise they
!&gt;          should be set to 1 and N respectively.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          rest is set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, the upper triangular matrix T = Q**T B Z.  The
!&gt;          elements below the diagonal are set to zero.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the orthogonal matrix Q1,
!&gt;          typically from the QR factorization of B.
!&gt;          On exit, if COMPQ='I', the orthogonal matrix Q, and if
!&gt;          COMPQ = 'V', the product Q1*Q.
!&gt;          Not referenced if COMPQ='N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= N if COMPQ='V' or 'I'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the orthogonal matrix Z1.
!&gt;          On exit, if COMPZ='I', the orthogonal matrix Z, and if
!&gt;          COMPZ = 'V', the product Z1*Z.
!&gt;          Not referenced if COMPZ='N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.
!&gt;          LDZ &gt;= N if COMPZ='V' or 'I'; LDZ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= 6*N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine reduces A to Hessenberg form and maintains B in triangular form
!&gt;  using a blocked variant of Moler and Stewart's original algorithm,
!&gt;  as described by Kagstrom, Kressner, Quintana-Orti, and Quintana-Orti
!&gt;  (BIT 2008).
!&gt; </pre> <h3>subroutine zgghd3 (character compq, character compz, integer n, integer ilo, integer ihi, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGGHD3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGHD3 reduces a pair of complex matrices (A,B) to generalized upper
!&gt; Hessenberg form using unitary transformations, where A is a
!&gt; general matrix and B is upper triangular.  The form of the
!&gt; generalized eigenvalue problem is
!&gt;    A*x = lambda*B*x,
!&gt; and B is typically made upper triangular by computing its QR
!&gt; factorization and moving the unitary matrix Q to the left side
!&gt; of the equation.
!&gt;
!&gt; This subroutine simultaneously reduces A to a Hessenberg matrix H:
!&gt;    Q**H*A*Z = H
!&gt; and transforms B to another upper triangular matrix T:
!&gt;    Q**H*B*Z = T
!&gt; in order to reduce the problem to its standard form
!&gt;    H*y = lambda*T*y
!&gt; where y = Z**H*x.
!&gt;
!&gt; The unitary matrices Q and Z are determined as products of Givens
!&gt; rotations.  They may either be formed explicitly, or they may be
!&gt; postmultiplied into input matrices Q1 and Z1, so that
!&gt;      Q1 * A * Z1**H = (Q1*Q) * H * (Z1*Z)**H
!&gt;      Q1 * B * Z1**H = (Q1*Q) * T * (Z1*Z)**H
!&gt; If Q1 is the unitary matrix from the QR factorization of B in the
!&gt; original equation A*x = lambda*B*x, then ZGGHD3 reduces the original
!&gt; problem to generalized Hessenberg form.
!&gt;
!&gt; This is a blocked variant of CGGHRD, using matrix-matrix
!&gt; multiplications for parts of the computation to enhance performance.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'N': do not compute Q;
!&gt;          = 'I': Q is initialized to the unit matrix, and the
!&gt;                 unitary matrix Q is returned;
!&gt;          = 'V': Q must contain a unitary matrix Q1 on entry,
!&gt;                 and the product Q1*Q is returned.
!&gt; </pre>
<p><i>COMPZ</i></p>

<pre>!&gt;          COMPZ is CHARACTER*1
!&gt;          = 'N': do not compute Z;
!&gt;          = 'I': Z is initialized to the unit matrix, and the
!&gt;                 unitary matrix Z is returned;
!&gt;          = 'V': Z must contain a unitary matrix Z1 on entry,
!&gt;                 and the product Z1*Z is returned.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;
!&gt;          ILO and IHI mark the rows and columns of A which are to be
!&gt;          reduced.  It is assumed that A is already upper triangular
!&gt;          in rows and columns 1:ILO-1 and IHI+1:N.  ILO and IHI are
!&gt;          normally set by a previous call to ZGGBAL; otherwise they
!&gt;          should be set to 1 and N respectively.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, the N-by-N general matrix to be reduced.
!&gt;          On exit, the upper triangle and the first subdiagonal of A
!&gt;          are overwritten with the upper Hessenberg matrix H, and the
!&gt;          rest is set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt;          On entry, the N-by-N upper triangular matrix B.
!&gt;          On exit, the upper triangular matrix T = Q**H B Z.  The
!&gt;          elements below the diagonal are set to zero.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt;          On entry, if COMPQ = 'V', the unitary matrix Q1, typically
!&gt;          from the QR factorization of B.
!&gt;          On exit, if COMPQ='I', the unitary matrix Q, and if
!&gt;          COMPQ = 'V', the product Q1*Q.
!&gt;          Not referenced if COMPQ='N'.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= N if COMPQ='V' or 'I'; LDQ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, if COMPZ = 'V', the unitary matrix Z1.
!&gt;          On exit, if COMPZ='I', the unitary matrix Z, and if
!&gt;          COMPZ = 'V', the product Z1*Z.
!&gt;          Not referenced if COMPZ='N'.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.
!&gt;          LDZ &gt;= N if COMPZ='V' or 'I'; LDZ &gt;= 1 otherwise.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of the array WORK. LWORK &gt;= 1.
!&gt;          For optimum performance LWORK &gt;= 6*N*NB, where NB is the
!&gt;          optimal blocksize.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine reduces A to Hessenberg form and maintains B in triangular form
!&gt;  using a blocked variant of Moler and Stewart's original algorithm,
!&gt;  as described by Kagstrom, Kressner, Quintana-Orti, and Quintana-Orti
!&gt;  (BIT 2008).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
