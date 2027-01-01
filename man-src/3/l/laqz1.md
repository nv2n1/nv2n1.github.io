---
title: "laqz1(3)"
name: "laqz1"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqz1/"
description: "laqz1 – laqz1: step in ggev3, gges3"
---

<p>laqz1 – laqz1: step in ggev3, gges3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqz1 (ilq, ilz, k, istartm, istopm, ihi, a, lda, b, ldb, nq, qstart, q, ldq, nz, zstart, z, ldz) CLAQZ1 subroutine dlaqz1 (a, lda, b, ldb, sr1, sr2, si, beta1, beta2, v) DLAQZ1 subroutine slaqz1 (a, lda, b, ldb, sr1, sr2, si, beta1, beta2, v) SLAQZ1 subroutine zlaqz1 (ilq, ilz, k, istartm, istopm, ihi, a, lda, b, ldb, nq, qstart, q, ldq, nz, zstart, z, ldz) ZLAQZ1</p> <h2>Function Documentation</h2> <h3>subroutine claqz1 (logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) k, integer, intent(in) istartm, integer, intent(in) istopm, integer, intent(in) ihi, complex, dimension( lda, * ) a, integer, intent(in) lda, complex, dimension( ldb, * ) b, integer, intent(in) ldb, integer, intent(in) nq, integer, intent(in) qstart, complex, dimension( ldq, * ) q, integer, intent(in) ldq, integer, intent(in) nz, integer, intent(in) zstart, complex, dimension( ldz, * ) z, integer, intent(in) ldz)</h3>
<p><b>CLAQZ1</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      CLAQZ1 chases a 1x1 shift bulge in a matrix pencil down a single position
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
!&gt;              (A(k+1,k),B(k+1,k)).
!&gt;              On exit, the bulge is located in
!&gt;              (A(k+2,k+1),B(k+2,k+1)).
!&gt; </pre>
<p><i>ISTARTM</i></p>

<pre>!&gt;          ISTARTM is INTEGER
!&gt; </pre>
<p><i>ISTOPM</i></p>

<pre>!&gt;          ISTOPM is INTEGER
!&gt;              Updates to (A,B) are restricted to
!&gt;              (istartm:k+2,k:istopm). It is assumed
!&gt;              without checking that istartm &lt;= k+1 and
!&gt;              k+2 &lt;= istopm
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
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
!&gt;              To columns k+2-qStart:k+3-qStart of Q.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,NQ)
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
!&gt;              To columns k+1-qStart:k+2-qStart of Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ,NZ)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine dlaqz1 (double precision, dimension( lda, * ), intent(in) a, integer, intent(in) lda, double precision, dimension( ldb, * ), intent(in) b, integer, intent(in) ldb, double precision, intent(in) sr1, double precision, intent(in) sr2, double precision, intent(in) si, double precision, intent(in) beta1, double precision, intent(in) beta2, double precision, dimension( * ), intent(out) v)</h3>
<p><b>DLAQZ1</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 3-by-3 matrix pencil (A,B), DLAQZ1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (A - (beta2*sr2 - i*si)*B)*B^(-1)*(beta1*A - (sr2 + i*si2)*B)*B^(-1).
!&gt;
!&gt;      It is assumed that either
!&gt;
!&gt;              1) sr1 = sr2
!&gt;          or
!&gt;              2) si = 0.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QZ algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;              The 3-by-3 matrix A in (*).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;              The 3-by-3 matrix B in (*).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;              The leading dimension of B as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>SR1</i></p>

<pre>!&gt;          SR1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SR2</i></p>

<pre>!&gt;          SR2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is DOUBLE PRECISION
!&gt; </pre>
<p><i>BETA1</i></p>

<pre>!&gt;          BETA1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>BETA2</i></p>

<pre>!&gt;          BETA2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine slaqz1 (real, dimension( lda, * ), intent(in) a, integer, intent(in) lda, real, dimension( ldb, * ), intent(in) b, integer, intent(in) ldb, real, intent(in) sr1, real, intent(in) sr2, real, intent(in) si, real, intent(in) beta1, real, intent(in) beta2, real, dimension( * ), intent(out) v)</h3>
<p><b>SLAQZ1</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      Given a 3-by-3 matrix pencil (A,B), SLAQZ1 sets v to a
!&gt;      scalar multiple of the first column of the product
!&gt;
!&gt;      (*)  K = (A - (beta2*sr2 - i*si)*B)*B^(-1)*(beta1*A - (sr2 + i*si2)*B)*B^(-1).
!&gt;
!&gt;      It is assumed that either
!&gt;
!&gt;              1) sr1 = sr2
!&gt;          or
!&gt;              2) si = 0.
!&gt;
!&gt;      This is useful for starting double implicit shift bulges
!&gt;      in the QZ algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;              The 3-by-3 matrix A in (*).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;              The 3-by-3 matrix B in (*).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;              The leading dimension of B as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>SR1</i></p>

<pre>!&gt;          SR1 is REAL
!&gt; </pre>
<p><i>SR2</i></p>

<pre>!&gt;          SR2 is REAL
!&gt; </pre>
<p><i>SI</i></p>

<pre>!&gt;          SI is REAL
!&gt; </pre>
<p><i>BETA1</i></p>

<pre>!&gt;          BETA1 is REAL
!&gt; </pre>
<p><i>BETA2</i></p>

<pre>!&gt;          BETA2 is REAL
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (N)
!&gt;              A scalar multiple of the first column of the
!&gt;              matrix K in (*).
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h3>subroutine zlaqz1 (logical, intent(in) ilq, logical, intent(in) ilz, integer, intent(in) k, integer, intent(in) istartm, integer, intent(in) istopm, integer, intent(in) ihi, complex*16, dimension( lda, * ) a, integer, intent(in) lda, complex*16, dimension( ldb, * ) b, integer, intent(in) ldb, integer, intent(in) nq, integer, intent(in) qstart, complex*16, dimension( ldq, * ) q, integer, intent(in) ldq, integer, intent(in) nz, integer, intent(in) zstart, complex*16, dimension( ldz, * ) z, integer, intent(in) ldz)</h3>
<p><b>ZLAQZ1</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      ZLAQZ1 chases a 1x1 shift bulge in a matrix pencil down a single position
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
!&gt;              (A(k+1,k),B(k+1,k)).
!&gt;              On exit, the bulge is located in
!&gt;              (A(k+2,k+1),B(k+2,k+1)).
!&gt; </pre>
<p><i>ISTARTM</i></p>

<pre>!&gt;          ISTARTM is INTEGER
!&gt; </pre>
<p><i>ISTOPM</i></p>

<pre>!&gt;          ISTOPM is INTEGER
!&gt;              Updates to (A,B) are restricted to
!&gt;              (istartm:k+2,k:istopm). It is assumed
!&gt;              without checking that istartm &lt;= k+1 and
!&gt;              k+2 &lt;= istopm
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;              The leading dimension of A as declared in
!&gt;              the calling procedure.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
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
!&gt;              To columns k+2-qStart:k+3-qStart of Q.
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,NQ)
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
!&gt;              To columns k+1-qStart:k+2-qStart of Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ,NZ)
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;              The leading dimension of Q as declared in
!&gt;              the calling procedure.
!&gt; </pre> <p><b>Author</b></p>
<p>Thijs Steel, KU Leuven</p>
<p><b>Date</b></p>
<p>May 2020</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
