---
title: "gghrd(3)"
name: "gghrd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gghrd/"
description: "gghrd – gghrd: reduction to Hessenberg"
---

<p>gghrd – gghrd: reduction to Hessenberg</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgghrd (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, info) CGGHRD subroutine dgghrd (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, info) DGGHRD subroutine sgghrd (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, info) SGGHRD subroutine zgghrd (compq, compz, n, ilo, ihi, a, lda, b, ldb, q, ldq, z, ldz, info) ZGGHRD</p> <h2>Function Documentation</h2> <h3>subroutine cgghrd (character compq, character compz, integer n, integer ilo, integer ihi, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>CGGHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGHRD reduces a pair of complex matrices (A,B) to generalized upper
!&gt; Hessenberg form using unitary transformations, where A is a
!&gt; general matrix and B is upper triangular.  The form of the generalized
!&gt; eigenvalue problem is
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
!&gt; original equation A*x = lambda*B*x, then CGGHRD reduces the original
!&gt; problem to generalized Hessenberg form.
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
!&gt;  This routine reduces A to Hessenberg and B to triangular form by
!&gt;  an unblocked reduction, as described in _Matrix_Computations_,
!&gt;  by Golub and van Loan (Johns Hopkins Press).
!&gt; </pre> <h3>subroutine dgghrd (character compq, character compz, integer n, integer ilo, integer ihi, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>DGGHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGHRD reduces a pair of real matrices (A,B) to generalized upper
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
!&gt; original equation A*x = lambda*B*x, then DGGHRD reduces the original
!&gt; problem to generalized Hessenberg form.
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
!&gt;  This routine reduces A to Hessenberg and B to triangular form by
!&gt;  an unblocked reduction, as described in _Matrix_Computations_,
!&gt;  by Golub and Van Loan (Johns Hopkins Press.)
!&gt; </pre> <h3>subroutine sgghrd (character compq, character compz, integer n, integer ilo, integer ihi, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldq, * ) q, integer ldq, real, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>SGGHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGHRD reduces a pair of real matrices (A,B) to generalized upper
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
!&gt; original equation A*x = lambda*B*x, then SGGHRD reduces the original
!&gt; problem to generalized Hessenberg form.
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
!&gt;  This routine reduces A to Hessenberg and B to triangular form by
!&gt;  an unblocked reduction, as described in _Matrix_Computations_,
!&gt;  by Golub and Van Loan (Johns Hopkins Press.)
!&gt; </pre> <h3>subroutine zgghrd (character compq, character compz, integer n, integer ilo, integer ihi, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( ldz, * ) z, integer ldz, integer info)</h3>
<p><b>ZGGHRD</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGHRD reduces a pair of complex matrices (A,B) to generalized upper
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
!&gt; original equation A*x = lambda*B*x, then ZGGHRD reduces the original
!&gt; problem to generalized Hessenberg form.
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
!&gt;  This routine reduces A to Hessenberg and B to triangular form by
!&gt;  an unblocked reduction, as described in _Matrix_Computations_,
!&gt;  by Golub and van Loan (Johns Hopkins Press).
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
