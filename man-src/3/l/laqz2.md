---
title: "laqz2(3)"
name: "laqz2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqz2/"
description: "laqz2 – laqz2: step in ggev3, gges3"
---

<p>laqz2 – laqz2: step in ggev3, gges3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine claqz2 (ilschur, ilq, ilz, n, ilo, ihi, nw, a, lda, b, ldb, q, ldq, z, ldz, ns, nd, alpha, beta, qc, ldqc, zc, ldzc, work, lwork, rwork, rec, info) CLAQZ2 subroutine dlaqz2 (ilq, ilz, k, istartm, istopm, ihi, a, lda, b, ldb, nq, qstart, q, ldq, nz, zstart, z, ldz) DLAQZ2 subroutine slaqz2 (ilq, ilz, k, istartm, istopm, ihi, a, lda, b, ldb, nq, qstart, q, ldq, nz, zstart, z, ldz) SLAQZ2 recursive subroutine zlaqz2 (ilschur, ilq, ilz, n, ilo, ihi, nw, a, lda, b, ldb, q, ldq, z, ldz, ns, nd, alpha, beta, qc, ldqc, zc, ldzc, work, lwork, rwork, rec, info) ZLAQZ2</p> <h2>Function Documentation</h2> <h3>recursive subroutine claqz2 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nw, complex, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, integer, intent(out) ns, integer, intent(out) nd, complex, dimension( * ), intent(inout) alpha, complex, dimension( * ), intent(inout) beta, complex, dimension( ldqc, * ) qc, integer, intent(in) ldqc, complex, dimension( ldzc, * ) zc, integer, intent(in) ldzc, complex, dimension( * ) work, integer, intent(in) lwork, real, dimension( * ) rwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>CLAQZ2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQZ2 performs AED
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ILSCHUR</i></p>
<pre>!&gt;          ILSCHUR is LOGICAL
!&gt;              Determines whether or not to update the full Schur form
!&gt; </pre>
<p><i>ILQ</i></p>

<pre>!&gt;          ILQ is LOGICAL
!&gt;              Determines whether or not to update the matrix Q
!&gt; </pre>
<p><i>ILZ</i></p>

<pre>!&gt;          ILZ is LOGICAL
!&gt;              Determines whether or not to update the matrix Z
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of (A,B) which
!&gt;          are to be normalized
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          The desired size of the deflation window.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB, N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ, N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged eigenvalues available to
!&gt;          use as shifts.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues found.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array, dimension (N)
!&gt;          Each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = ALPHA(j) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>QC</i></p>

<pre>!&gt;          QC is COMPLEX array, dimension (LDQC, NW)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is COMPLEX array, dimension (LDZC, NW)
!&gt; </pre>
<p><i>LDZC</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine dlaqz2 (logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) k, integer, intent(in) istartm, integer, intent(in) istopm, integer, intent(in) ihi, double precision, dimension( lda, * ) a, integer, intent(in) lda, double precision, dimension( ldb, * ) b, integer, intent(in) ldb, integer, intent(in) nq, integer, intent(in) qstart, double precision, dimension( ldq, * ) q, integer, intent(in) ldq, integer, intent(in) nz, integer, intent(in) zstart, double precision, dimension( ldz, * ) z, integer, intent(in) ldz)</h3>
<p><b>DLAQZ2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      DLAQZ2 chases a 2x2 shift bulge in a matrix pencil down a single position
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ILQ</i></p>
<pre>!&gt;          ILQ is LOGICAL
!&gt;              Determines whether or not to update the matrix Q
!&gt; </pre>
<p><i>ILZ</i></p>

<pre>!&gt;          ILZ is LOGICAL
!&gt;              Determines whether or not to update the matrix Z
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;              Index indicating the position of the bulge.
!&gt;              On entry, the bulge is located in
!&gt;              (A(k+1:k+2,k:k+1),B(k+1:k+2,k:k+1)).
!&gt;              On exit, the bulge is located in
!&gt;              (A(k+2:k+3,k+1:k+2),B(k+2:k+3,k+1:k+2)).
!&gt; </pre>
<p><i>ISTARTM</i></p>

<pre>!&gt;          ISTARTM is INTEGER
!&gt; </pre>
<p><i>ISTOPM</i></p>

<pre>!&gt;          ISTOPM is INTEGER
!&gt;              Updates to (A,B) are restricted to
!&gt;              (istartm:k+3,k:istopm). It is assumed
!&gt;              without checking that istartm &lt;= k+1 and
!&gt;              k+2 &lt;= istopm
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;              The leading dimension of B as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>NQ</i></p>

<pre>!&gt;          NQ is INTEGER
!&gt;              The order of the matrix Q
!&gt; </pre>
<p><i>QSTART</i></p>

<pre>!&gt;          QSTART is INTEGER
!&gt;              Start index of the matrix Q. Rotations are applied
!&gt;              To columns k+2-qStart:k+4-qStart of Q.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,NQ)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;              The order of the matrix Z
!&gt; </pre>
<p><i>ZSTART</i></p>

<pre>!&gt;          ZSTART is INTEGER
!&gt;              Start index of the matrix Z. Rotations are applied
!&gt;              To columns k+1-qStart:k+3-qStart of Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ,NZ)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine slaqz2 (logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) k, integer, intent(in) istartm, integer, intent(in) istopm, integer, intent(in) ihi, real, dimension( lda, * ) a, integer, intent(in) lda, real, dimension( ldb, * ) b, integer, intent(in) ldb, integer, intent(in) nq, integer, intent(in) qstart, real, dimension( ldq, * ) q, integer, intent(in) ldq, integer, intent(in) nz, integer, intent(in) zstart, real, dimension( ldz, * ) z, integer, intent(in) ldz)</h3>
<p><b>SLAQZ2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      SLAQZ2 chases a 2x2 shift bulge in a matrix pencil down a single position
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ILQ</i></p>
<pre>!&gt;          ILQ is LOGICAL
!&gt;              Determines whether or not to update the matrix Q
!&gt; </pre>
<p><i>ILZ</i></p>

<pre>!&gt;          ILZ is LOGICAL
!&gt;              Determines whether or not to update the matrix Z
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;              Index indicating the position of the bulge.
!&gt;              On entry, the bulge is located in
!&gt;              (A(k+1:k+2,k:k+1),B(k+1:k+2,k:k+1)).
!&gt;              On exit, the bulge is located in
!&gt;              (A(k+2:k+3,k+1:k+2),B(k+2:k+3,k+1:k+2)).
!&gt; </pre>
<p><i>ISTARTM</i></p>

<pre>!&gt;          ISTARTM is INTEGER
!&gt; </pre>
<p><i>ISTOPM</i></p>

<pre>!&gt;          ISTOPM is INTEGER
!&gt;              Updates to (A,B) are restricted to
!&gt;              (istartm:k+3,k:istopm). It is assumed
!&gt;              without checking that istartm &lt;= k+1 and
!&gt;              k+2 &lt;= istopm
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;              The leading dimension of B as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>NQ</i></p>

<pre>!&gt;          NQ is INTEGER
!&gt;              The order of the matrix Q
!&gt; </pre>
<p><i>QSTART</i></p>

<pre>!&gt;          QSTART is INTEGER
!&gt;              Start index of the matrix Q. Rotations are applied
!&gt;              To columns k+2-qStart:k+4-qStart of Q.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,NQ)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>NZ</i></p>

<pre>!&gt;          NZ is INTEGER
!&gt;              The order of the matrix Z
!&gt; </pre>
<p><i>ZSTART</i></p>

<pre>!&gt;          ZSTART is INTEGER
!&gt;              Start index of the matrix Z. Rotations are applied
!&gt;              To columns k+1-qStart:k+3-qStart of Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ,NZ)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>recursive subroutine zlaqz2 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nw, complex*16, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex*16, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex*16, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex*16, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, integer, intent(out) ns, integer, intent(out) nd, complex*16, dimension( * ), intent(inout) alpha, complex*16, dimension( * ), intent(inout) beta, complex*16, dimension( ldqc, * ) qc, integer, intent(in) ldqc, complex*16, dimension( ldzc, * ) zc, integer, intent(in) ldzc, complex*16, dimension( * ) work, integer, intent(in) lwork, double precision, dimension( * ) rwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>ZLAQZ2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQZ2 performs AED
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ILSCHUR</i></p>
<pre>!&gt;          ILSCHUR is LOGICAL
!&gt;              Determines whether or not to update the full Schur form
!&gt; </pre>
<p><i>ILQ</i></p>

<pre>!&gt;          ILQ is LOGICAL
!&gt;              Determines whether or not to update the matrix Q
!&gt; </pre>
<p><i>ILZ</i></p>

<pre>!&gt;          ILZ is LOGICAL
!&gt;              Determines whether or not to update the matrix Z
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A, B, Q, and Z.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI mark the rows and columns of (A,B) which
!&gt;          are to be normalized
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          The desired size of the deflation window.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB, N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ, N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>NS</i></p>

<pre>!&gt;          NS is INTEGER
!&gt;          The number of unconverged eigenvalues available to
!&gt;          use as shifts.
!&gt; </pre>
<p><i>ND</i></p>

<pre>!&gt;          ND is INTEGER
!&gt;          The number of converged eigenvalues found.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array, dimension (N)
!&gt;          Each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = ALPHA(j) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>QC</i></p>

<pre>!&gt;          QC is COMPLEX*16 array, dimension (LDQC, NW)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is COMPLEX*16 array, dimension (LDZC, NW)
!&gt; </pre>
<p><i>LDZC</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO &gt;= 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>REC</i></p>

<pre>!&gt;          REC is INTEGER
!&gt;             REC indicates the current recursion level. Should be set
!&gt;             to 0 on first call.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
