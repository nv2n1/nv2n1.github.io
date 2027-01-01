---
title: "lag2(3)"
name: "lag2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lag2/"
description: "lag2 – lag2: 2x2 eig"
---

<p>lag2 – lag2: 2x2 eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlag2 (a, lda, b, ldb, safmin, scale1, scale2, wr1, wr2, wi) DLAG2 computes the eigenvalues of a 2-by-2 generalized eigenvalue problem, with scaling as necessary to avoid over-/underflow. subroutine slag2 (a, lda, b, ldb, safmin, scale1, scale2, wr1, wr2, wi) SLAG2 computes the eigenvalues of a 2-by-2 generalized eigenvalue problem, with scaling as necessary to avoid over-/underflow.</p> <h2>Function Documentation</h2> <h3>subroutine dlag2 (double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision safmin, double precision scale1, double precision scale2, double precision wr1, double precision wr2, double precision wi)</h3>
<p><b>DLAG2</b> computes the eigenvalues of a 2-by-2 generalized eigenvalue problem, with scaling as necessary to avoid over-/underflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAG2 computes the eigenvalues of a 2 x 2 generalized eigenvalue
!&gt; problem  A - w B, with scaling as necessary to avoid over-/underflow.
!&gt;
!&gt; The scaling factor  results in a modified eigenvalue equation
!&gt;
!&gt;     s A - w B
!&gt;
!&gt; where  s  is a non-negative scaling factor chosen so that  w,  w B,
!&gt; and  s A  do not overflow and, if possible, do not underflow, either.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA, 2)
!&gt;          On entry, the 2 x 2 matrix A.  It is assumed that its 1-norm
!&gt;          is less than 1/SAFMIN.  Entries less than
!&gt;          sqrt(SAFMIN)*norm(A) are subject to being treated as zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= 2.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, 2)
!&gt;          On entry, the 2 x 2 upper triangular matrix B.  It is
!&gt;          assumed that the one-norm of B is less than 1/SAFMIN.  The
!&gt;          diagonals should be at least sqrt(SAFMIN) times the largest
!&gt;          element of B (in absolute value); if a diagonal is smaller
!&gt;          than that, then  +/- sqrt(SAFMIN) will be used instead of
!&gt;          that diagonal.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= 2.
!&gt; </pre>
<p><i>SAFMIN</i></p>

<pre>!&gt;          SAFMIN is DOUBLE PRECISION
!&gt;          The smallest positive number s.t. 1/SAFMIN does not
!&gt;          overflow.  (This should always be DLAMCH('S') -- it is an
!&gt;          argument in order to avoid having to call DLAMCH frequently.)
!&gt; </pre>
<p><i>SCALE1</i></p>

<pre>!&gt;          SCALE1 is DOUBLE PRECISION
!&gt;          A scaling factor used to avoid over-/underflow in the
!&gt;          eigenvalue equation which defines the first eigenvalue.  If
!&gt;          the eigenvalues are complex, then the eigenvalues are
!&gt;          ( WR1  +/-  WI i ) / SCALE1  (which may lie outside the
!&gt;          exponent range of the machine), SCALE1=SCALE2, and SCALE1
!&gt;          will always be positive.  If the eigenvalues are real, then
!&gt;          the first (real) eigenvalue is  WR1 / SCALE1 , but this may
!&gt;          overflow or underflow, and in fact, SCALE1 may be zero or
!&gt;          less than the underflow threshold if the exact eigenvalue
!&gt;          is sufficiently large.
!&gt; </pre>
<p><i>SCALE2</i></p>

<pre>!&gt;          SCALE2 is DOUBLE PRECISION
!&gt;          A scaling factor used to avoid over-/underflow in the
!&gt;          eigenvalue equation which defines the second eigenvalue.  If
!&gt;          the eigenvalues are complex, then SCALE2=SCALE1.  If the
!&gt;          eigenvalues are real, then the second (real) eigenvalue is
!&gt;          WR2 / SCALE2 , but this may overflow or underflow, and in
!&gt;          fact, SCALE2 may be zero or less than the underflow
!&gt;          threshold if the exact eigenvalue is sufficiently large.
!&gt; </pre>
<p><i>WR1</i></p>

<pre>!&gt;          WR1 is DOUBLE PRECISION
!&gt;          If the eigenvalue is real, then WR1 is SCALE1 times the
!&gt;          eigenvalue closest to the (2,2) element of A B**(-1).  If the
!&gt;          eigenvalue is complex, then WR1=WR2 is SCALE1 times the real
!&gt;          part of the eigenvalues.
!&gt; </pre>
<p><i>WR2</i></p>

<pre>!&gt;          WR2 is DOUBLE PRECISION
!&gt;          If the eigenvalue is real, then WR2 is SCALE2 times the
!&gt;          other eigenvalue.  If the eigenvalue is complex, then
!&gt;          WR1=WR2 is SCALE1 times the real part of the eigenvalues.
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION
!&gt;          If the eigenvalue is real, then WI is zero.  If the
!&gt;          eigenvalue is complex, then WI is SCALE1 times the imaginary
!&gt;          part of the eigenvalues.  WI will always be non-negative.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slag2 (real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real safmin, real scale1, real scale2, real wr1, real wr2, real wi)</h3>
<p><b>SLAG2</b> computes the eigenvalues of a 2-by-2 generalized eigenvalue problem, with scaling as necessary to avoid over-/underflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAG2 computes the eigenvalues of a 2 x 2 generalized eigenvalue
!&gt; problem  A - w B, with scaling as necessary to avoid over-/underflow.
!&gt;
!&gt; The scaling factor  results in a modified eigenvalue equation
!&gt;
!&gt;     s A - w B
!&gt;
!&gt; where  s  is a non-negative scaling factor chosen so that  w,  w B,
!&gt; and  s A  do not overflow and, if possible, do not underflow, either.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL array, dimension (LDA, 2)
!&gt;          On entry, the 2 x 2 matrix A.  It is assumed that its 1-norm
!&gt;          is less than 1/SAFMIN.  Entries less than
!&gt;          sqrt(SAFMIN)*norm(A) are subject to being treated as zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= 2.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, 2)
!&gt;          On entry, the 2 x 2 upper triangular matrix B.  It is
!&gt;          assumed that the one-norm of B is less than 1/SAFMIN.  The
!&gt;          diagonals should be at least sqrt(SAFMIN) times the largest
!&gt;          element of B (in absolute value); if a diagonal is smaller
!&gt;          than that, then  +/- sqrt(SAFMIN) will be used instead of
!&gt;          that diagonal.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= 2.
!&gt; </pre>
<p><i>SAFMIN</i></p>

<pre>!&gt;          SAFMIN is REAL
!&gt;          The smallest positive number s.t. 1/SAFMIN does not
!&gt;          overflow.  (This should always be SLAMCH('S') -- it is an
!&gt;          argument in order to avoid having to call SLAMCH frequently.)
!&gt; </pre>
<p><i>SCALE1</i></p>

<pre>!&gt;          SCALE1 is REAL
!&gt;          A scaling factor used to avoid over-/underflow in the
!&gt;          eigenvalue equation which defines the first eigenvalue.  If
!&gt;          the eigenvalues are complex, then the eigenvalues are
!&gt;          ( WR1  +/-  WI i ) / SCALE1  (which may lie outside the
!&gt;          exponent range of the machine), SCALE1=SCALE2, and SCALE1
!&gt;          will always be positive.  If the eigenvalues are real, then
!&gt;          the first (real) eigenvalue is  WR1 / SCALE1 , but this may
!&gt;          overflow or underflow, and in fact, SCALE1 may be zero or
!&gt;          less than the underflow threshold if the exact eigenvalue
!&gt;          is sufficiently large.
!&gt; </pre>
<p><i>SCALE2</i></p>

<pre>!&gt;          SCALE2 is REAL
!&gt;          A scaling factor used to avoid over-/underflow in the
!&gt;          eigenvalue equation which defines the second eigenvalue.  If
!&gt;          the eigenvalues are complex, then SCALE2=SCALE1.  If the
!&gt;          eigenvalues are real, then the second (real) eigenvalue is
!&gt;          WR2 / SCALE2 , but this may overflow or underflow, and in
!&gt;          fact, SCALE2 may be zero or less than the underflow
!&gt;          threshold if the exact eigenvalue is sufficiently large.
!&gt; </pre>
<p><i>WR1</i></p>

<pre>!&gt;          WR1 is REAL
!&gt;          If the eigenvalue is real, then WR1 is SCALE1 times the
!&gt;          eigenvalue closest to the (2,2) element of A B**(-1).  If the
!&gt;          eigenvalue is complex, then WR1=WR2 is SCALE1 times the real
!&gt;          part of the eigenvalues.
!&gt; </pre>
<p><i>WR2</i></p>

<pre>!&gt;          WR2 is REAL
!&gt;          If the eigenvalue is real, then WR2 is SCALE2 times the
!&gt;          other eigenvalue.  If the eigenvalue is complex, then
!&gt;          WR1=WR2 is SCALE1 times the real part of the eigenvalues.
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL
!&gt;          If the eigenvalue is real, then WI is zero.  If the
!&gt;          eigenvalue is complex, then WI is SCALE1 times the imaginary
!&gt;          part of the eigenvalues.  WI will always be non-negative.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
