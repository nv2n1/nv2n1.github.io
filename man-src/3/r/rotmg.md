---
title: "rotmg(3)"
name: "rotmg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotmg/"
description: "rotmg – rotmg: generate modified (fast) plane rotation"
---

<p>rotmg – rotmg: generate modified (fast) plane rotation</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine drotmg (dd1, dd2, dx1, dy1, dparam) DROTMG subroutine srotmg (sd1, sd2, sx1, sy1, sparam) SROTMG</p> <h2>Function Documentation</h2> <h3>subroutine drotmg (double precision dd1, double precision dd2, double precision dx1, double precision dy1, double precision, dimension(5) dparam)</h3>
<p><b>DROTMG</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CONSTRUCT THE MODIFIED GIVENS TRANSFORMATION MATRIX H WHICH ZEROS
!&gt;    THE SECOND COMPONENT OF THE 2-VECTOR  (DSQRT(DD1)*DX1,DSQRT(DD2)*&gt;    DY2)**T.
!&gt;    WITH DPARAM(1)=DFLAG, H HAS ONE OF THE FOLLOWING FORMS..
!&gt;
!&gt;    DFLAG=-1.D0     DFLAG=0.D0        DFLAG=1.D0     DFLAG=-2.D0
!&gt;
!&gt;      (DH11  DH12)    (1.D0  DH12)    (DH11  1.D0)    (1.D0  0.D0)
!&gt;    H=(          )    (          )    (          )    (          )
!&gt;      (DH21  DH22),   (DH21  1.D0),   (-1.D0 DH22),   (0.D0  1.D0).
!&gt;    LOCATIONS 2-4 OF DPARAM CONTAIN DH11, DH21, DH12, AND DH22
!&gt;    RESPECTIVELY. (VALUES OF 1.D0, -1.D0, OR 0.D0 IMPLIED BY THE
!&gt;    VALUE OF DPARAM(1) ARE NOT STORED IN DPARAM.)
!&gt;
!&gt;    THE VALUES OF GAMSQ AND RGAMSQ SET IN THE DATA STATEMENT MAY BE
!&gt;    INEXACT.  THIS IS OK AS THEY ARE ONLY USED FOR TESTING THE SIZE
!&gt;    OF DD1 AND DD2.  ALL ACTUAL SCALING OF DATA IS DONE USING GAM.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>DD1</i></p>
<pre>!&gt;          DD1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DD2</i></p>

<pre>!&gt;          DD2 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DX1</i></p>

<pre>!&gt;          DX1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DY1</i></p>

<pre>!&gt;          DY1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>DPARAM</i></p>

<pre>!&gt;          DPARAM is DOUBLE PRECISION array, dimension (5)
!&gt;     DPARAM(1)=DFLAG
!&gt;     DPARAM(2)=DH11
!&gt;     DPARAM(3)=DH21
!&gt;     DPARAM(4)=DH12
!&gt;     DPARAM(5)=DH22
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine srotmg (real sd1, real sd2, real sx1, real sy1, real, dimension(5) sparam)</h3>
<p><b>SROTMG</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CONSTRUCT THE MODIFIED GIVENS TRANSFORMATION MATRIX H WHICH ZEROS
!&gt;    THE SECOND COMPONENT OF THE 2-VECTOR  (SQRT(SD1)*SX1,SQRT(SD2)*&gt;    SY2)**T.
!&gt;    WITH SPARAM(1)=SFLAG, H HAS ONE OF THE FOLLOWING FORMS..
!&gt;
!&gt;    SFLAG=-1.E0     SFLAG=0.E0        SFLAG=1.E0     SFLAG=-2.E0
!&gt;
!&gt;      (SH11  SH12)    (1.E0  SH12)    (SH11  1.E0)    (1.E0  0.E0)
!&gt;    H=(          )    (          )    (          )    (          )
!&gt;      (SH21  SH22),   (SH21  1.E0),   (-1.E0 SH22),   (0.E0  1.E0).
!&gt;    LOCATIONS 2-4 OF SPARAM CONTAIN SH11,SH21,SH12, AND SH22
!&gt;    RESPECTIVELY. (VALUES OF 1.E0, -1.E0, OR 0.E0 IMPLIED BY THE
!&gt;    VALUE OF SPARAM(1) ARE NOT STORED IN SPARAM.)
!&gt;
!&gt;    THE VALUES OF GAMSQ AND RGAMSQ SET IN THE DATA STATEMENT MAY BE
!&gt;    INEXACT.  THIS IS OK AS THEY ARE ONLY USED FOR TESTING THE SIZE
!&gt;    OF SD1 AND SD2.  ALL ACTUAL SCALING OF DATA IS DONE USING GAM.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>SD1</i></p>
<pre>!&gt;          SD1 is REAL
!&gt; </pre>
<p><i>SD2</i></p>

<pre>!&gt;          SD2 is REAL
!&gt; </pre>
<p><i>SX1</i></p>

<pre>!&gt;          SX1 is REAL
!&gt; </pre>
<p><i>SY1</i></p>

<pre>!&gt;          SY1 is REAL
!&gt; </pre>
<p><i>SPARAM</i></p>

<pre>!&gt;          SPARAM is REAL array, dimension (5)
!&gt;     SPARAM(1)=SFLAG
!&gt;     SPARAM(2)=SH11
!&gt;     SPARAM(3)=SH21
!&gt;     SPARAM(4)=SH12
!&gt;     SPARAM(5)=SH22
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
