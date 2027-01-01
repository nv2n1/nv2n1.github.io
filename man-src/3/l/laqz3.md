---
title: "laqz3(3)"
name: "laqz3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqz3/"
description: "laqz3 – laqz3: step in ggev3, gges3"
---

<p>laqz3 – laqz3: step in ggev3, gges3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqz3 (ilschur, ilq, ilz, n, ilo, ihi, nshifts, nblock_desired, alpha, beta, a, lda, b, ldb, q, ldq, z, ldz, qc, ldqc, zc, ldzc, work, lwork, info) CLAQZ3 recursive subroutine dlaqz3 (ilschur, ilq, ilz, n, ilo, ihi, nw, a, lda, b, ldb, q, ldq, z, ldz, ns, nd, alphar, alphai, beta, qc, ldqc, zc, ldzc, work, lwork, rec, info) DLAQZ3 recursive subroutine slaqz3 (ilschur, ilq, ilz, n, ilo, ihi, nw, a, lda, b, ldb, q, ldq, z, ldz, ns, nd, alphar, alphai, beta, qc, ldqc, zc, ldzc, work, lwork, rec, info) SLAQZ3 subroutine zlaqz3 (ilschur, ilq, ilz, n, ilo, ihi, nshifts, nblock_desired, alpha, beta, a, lda, b, ldb, q, ldq, z, ldz, qc, ldqc, zc, ldzc, work, lwork, info) ZLAQZ3</p> <h2>Function Documentation</h2> <h3>subroutine claqz3 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nshifts, integer, intent(in) nblock_desired, complex, dimension( * ), intent(inout) alpha, complex, dimension( * ), intent(inout) beta, complex, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, complex, dimension( ldqc, * ), intent(inout) qc, integer, intent(in) ldqc, complex, dimension( ldzc, * ), intent(inout) zc, integer, intent(in) ldzc, complex, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(out) info)</h3>
<p><b>CLAQZ3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQZ3 Executes a single multishift QZ sweep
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
!&gt; </pre>
<p><i>NSHIFTS</i></p>

<pre>!&gt;          NSHIFTS is INTEGER
!&gt;          The desired number of shifts to use
!&gt; </pre>
<p><i>NBLOCK_DESIRED</i></p>

<pre>!&gt;          NBLOCK_DESIRED is INTEGER
!&gt;          The desired size of the computational windows
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX array. SR contains
!&gt;          the alpha parts of the shifts to use.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX array. SS contains
!&gt;          the scale of the shifts to use.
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
<p><i>QC</i></p>

<pre>!&gt;          QC is COMPLEX array, dimension (LDQC, NBLOCK_DESIRED)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is COMPLEX array, dimension (LDZC, NBLOCK_DESIRED)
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>recursive subroutine dlaqz3 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nw, double precision, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, double precision, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, double precision, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, double precision, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, integer, intent(out) ns, integer, intent(out) nd, double precision, dimension( * ), intent(inout) alphar, double precision, dimension( * ), intent(inout) alphai, double precision, dimension( * ), intent(inout) beta, double precision, dimension( ldqc, * ) qc, integer, intent(in) ldqc, double precision, dimension( ldzc, * ) zc, integer, intent(in) ldzc, double precision, dimension( * ) work, integer, intent(in) lwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>DLAQZ3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQZ3 performs AED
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ, N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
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
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is DOUBLE PRECISION array, dimension (N)
!&gt;          The real parts of each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is DOUBLE PRECISION array, dimension (N)
!&gt;          The imaginary parts of each scalar alpha defining an
!&gt;          eigenvalue of GNEP.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) = -ALPHAI(j).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = (ALPHAR(j),ALPHAI(j)) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>QC</i></p>

<pre>!&gt;          QC is DOUBLE PRECISION array, dimension (LDQC, NW)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is DOUBLE PRECISION array, dimension (LDZC, NW)
!&gt; </pre>
<p><i>LDZC</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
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
<p>May 2020</p> <h3>recursive subroutine slaqz3 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nw, real, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, real, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, real, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, real, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, integer, intent(out) ns, integer, intent(out) nd, real, dimension( * ), intent(inout) alphar, real, dimension( * ), intent(inout) alphai, real, dimension( * ), intent(inout) beta, real, dimension( ldqc, * ) qc, integer, intent(in) ldqc, real, dimension( ldzc, * ) zc, integer, intent(in) ldzc, real, dimension( * ) work, integer, intent(in) lwork, integer, intent(in) rec, integer, intent(out) info)</h3>
<p><b>SLAQZ3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQZ3 performs AED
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

<pre>!&gt;          A is REAL array, dimension (LDA, N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max( 1, N ).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max( 1, N ).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ, N)
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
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
<p><i>ALPHAR</i></p>

<pre>!&gt;          ALPHAR is REAL array, dimension (N)
!&gt;          The real parts of each scalar alpha defining an eigenvalue
!&gt;          of GNEP.
!&gt; </pre>
<p><i>ALPHAI</i></p>

<pre>!&gt;          ALPHAI is REAL array, dimension (N)
!&gt;          The imaginary parts of each scalar alpha defining an
!&gt;          eigenvalue of GNEP.
!&gt;          If ALPHAI(j) is zero, then the j-th eigenvalue is real; if
!&gt;          positive, then the j-th and (j+1)-st eigenvalues are a
!&gt;          complex conjugate pair, with ALPHAI(j+1) = -ALPHAI(j).
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL array, dimension (N)
!&gt;          The scalars beta that define the eigenvalues of GNEP.
!&gt;          Together, the quantities alpha = (ALPHAR(j),ALPHAI(j)) and
!&gt;          beta = BETA(j) represent the j-th eigenvalue of the matrix
!&gt;          pair (A,B), in one of the forms lambda = alpha/beta or
!&gt;          mu = beta/alpha.  Since either lambda or mu may overflow,
!&gt;          they should not, in general, be computed.
!&gt; </pre>
<p><i>QC</i></p>

<pre>!&gt;          QC is REAL array, dimension (LDQC, NW)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is REAL array, dimension (LDZC, NW)
!&gt; </pre>
<p><i>LDZC</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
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
<p>May 2020</p> <h3>subroutine zlaqz3 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nshifts, integer, intent(in) nblock_desired, complex*16, dimension( * ), intent(inout) alpha, complex*16, dimension( * ), intent(inout) beta, complex*16, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, complex*16, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, complex*16, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, complex*16, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, complex*16, dimension( ldqc, * ), intent(inout) qc, integer, intent(in) ldqc, complex*16, dimension( ldzc, * ), intent(inout) zc, integer, intent(in) ldzc, complex*16, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(out) info)</h3>
<p><b>ZLAQZ3</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQZ3 Executes a single multishift QZ sweep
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
!&gt; </pre>
<p><i>NSHIFTS</i></p>

<pre>!&gt;          NSHIFTS is INTEGER
!&gt;          The desired number of shifts to use
!&gt; </pre>
<p><i>NBLOCK_DESIRED</i></p>

<pre>!&gt;          NBLOCK_DESIRED is INTEGER
!&gt;          The desired size of the computational windows
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16 array. SR contains
!&gt;          the alpha parts of the shifts to use.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16 array. SS contains
!&gt;          the scale of the shifts to use.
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
<p><i>QC</i></p>

<pre>!&gt;          QC is COMPLEX*16 array, dimension (LDQC, NBLOCK_DESIRED)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is COMPLEX*16 array, dimension (LDZC, NBLOCK_DESIRED)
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
