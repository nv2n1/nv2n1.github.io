---
title: "laqz4(3)"
name: "laqz4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqz4/"
description: "laqz4 – laqz4: step in ggev3, gges3"
---

<p>laqz4 – laqz4: step in ggev3, gges3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaqz4 (ilschur, ilq, ilz, n, ilo, ihi, nshifts, nblock_desired, sr, si, ss, a, lda, b, ldb, q, ldq, z, ldz, qc, ldqc, zc, ldzc, work, lwork, info) DLAQZ4 subroutine slaqz4 (ilschur, ilq, ilz, n, ilo, ihi, nshifts, nblock_desired, sr, si, ss, a, lda, b, ldb, q, ldq, z, ldz, qc, ldqc, zc, ldzc, work, lwork, info) SLAQZ4</p> <h2>Function Documentation</h2> <h3>subroutine dlaqz4 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nshifts, integer, intent(in) nblock_desired, double precision, dimension( * ), intent(inout) sr, double precision, dimension( * ), intent(inout) si, double precision, dimension( * ), intent(inout) ss, double precision, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, double precision, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, double precision, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, double precision, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, double precision, dimension( ldqc, * ), intent(inout) qc, integer, intent(in) ldqc, double precision, dimension( ldzc, * ), intent(inout) zc, integer, intent(in) ldzc, double precision, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(out) info)</h3>
<p><b>DLAQZ4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQZ4 Executes a single multishift QZ sweep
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
<p><i>SR</i></p>

<pre>!&gt;          SR is DOUBLE PRECISION array. SR contains
!&gt;          the real parts of the shifts to use.
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is DOUBLE PRECISION array. SI contains
!&gt;          the imaginary parts of the shifts to use.
!&gt; </pre>
<p><i>SS</i></p>

<pre>!&gt;          SS is DOUBLE PRECISION array. SS contains
!&gt;          the scale of the shifts to use.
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
<p><i>QC</i></p>

<pre>!&gt;          QC is DOUBLE PRECISION array, dimension (LDQC, NBLOCK_DESIRED)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is DOUBLE PRECISION array, dimension (LDZC, NBLOCK_DESIRED)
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine slaqz4 (logical, intent(in) ilschur, logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) n, integer, intent(in) ilo, integer, intent(in) ihi, integer, intent(in) nshifts, integer, intent(in) nblock_desired, real, dimension( * ), intent(inout) sr, real, dimension( * ), intent(inout) si, real, dimension( * ), intent(inout) ss, real, dimension( lda, * ), intent(inout) a, integer, intent(in) lda, real, dimension( ldb, * ), intent(inout) b, integer, intent(in) ldb, real, dimension( ldq, * ), intent(inout) q, integer, intent(in) ldq, real, dimension( ldz, * ), intent(inout) z, integer, intent(in) ldz, real, dimension( ldqc, * ), intent(inout) qc, integer, intent(in) ldqc, real, dimension( ldzc, * ), intent(inout) zc, integer, intent(in) ldzc, real, dimension( * ), intent(inout) work, integer, intent(in) lwork, integer, intent(out) info)</h3>
<p><b>SLAQZ4</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQZ4 Executes a single multishift QZ sweep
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
<p><i>SR</i></p>

<pre>!&gt;          SR is REAL array. SR contains
!&gt;          the real parts of the shifts to use.
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is REAL array. SI contains
!&gt;          the imaginary parts of the shifts to use.
!&gt; </pre>
<p><i>SS</i></p>

<pre>!&gt;          SS is REAL array. SS contains
!&gt;          the scale of the shifts to use.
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
<p><i>QC</i></p>

<pre>!&gt;          QC is REAL array, dimension (LDQC, NBLOCK_DESIRED)
!&gt; </pre>
<p><i>LDQC</i></p>

<pre>!&gt;          LDQC is INTEGER
!&gt; </pre>
<p><i>ZC</i></p>

<pre>!&gt;          ZC is REAL array, dimension (LDZC, NBLOCK_DESIRED)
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
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
