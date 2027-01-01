---
title: "lartg(3)"
name: "lartg"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lartg/"
description: "lartg – lartg: generate plane rotation, more accurate than BLAS rot"
---

<p>lartg – lartg: generate plane rotation, more accurate than BLAS rot</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clartg (f, g, c, s, r) CLARTG generates a plane rotation with real cosine and complex sine. subroutine dlartg (f, g, c, s, r) DLARTG generates a plane rotation with real cosine and real sine. subroutine slartg (f, g, c, s, r) SLARTG generates a plane rotation with real cosine and real sine. subroutine zlartg (f, g, c, s, r) ZLARTG generates a plane rotation with real cosine and complex sine.</p> <h2>Function Documentation</h2> <h3>subroutine clartg (complex(wp) f, complex(wp) g, real(wp) c, complex(wp) s, complex(wp) r)</h3>
<p><b>CLARTG</b> generates a plane rotation with real cosine and complex sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARTG generates a plane rotation so that
!&gt;
!&gt;    [  C         S  ] . [ F ]  =  [ R ]
!&gt;    [ -conjg(S)  C  ]   [ G ]     [ 0 ]
!&gt;
!&gt; where C is real and C**2 + |S|**2 = 1.
!&gt;
!&gt; The mathematical formulas used for C and S are
!&gt;
!&gt;    sgn(x) = {  x / |x|,   x != 0
!&gt;             {  1,         x  = 0
!&gt;
!&gt;    R = sgn(F) * sqrt(|F|**2 + |G|**2)
!&gt;
!&gt;    C = |F| / sqrt(|F|**2 + |G|**2)
!&gt;
!&gt;    S = sgn(F) * conjg(G) / sqrt(|F|**2 + |G|**2)
!&gt;
!&gt; Special conditions:
!&gt;    If G=0, then C=1 and S=0.
!&gt;    If F=0, then C=0 and S is chosen so that R is real.
!&gt;
!&gt; When F and G are real, the formulas simplify to C = F/R and
!&gt; S = G/R, and the returned values of C, S, and R should be
!&gt; identical to those returned by SLARTG.
!&gt;
!&gt; The algorithm used to compute these quantities incorporates scaling
!&gt; to avoid overflow or underflow in computing the square root of the
!&gt; sum of squares.
!&gt;
!&gt; This is the same routine CROTG fom BLAS1, except that
!&gt; F and G are unchanged on return.
!&gt;
!&gt; Below, wp=&gt;sp stands for single precision from LA_CONSTANTS module.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is COMPLEX(wp)
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is COMPLEX(wp)
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL(wp)
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX(wp)
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is COMPLEX(wp)
!&gt;          The nonzero component of the rotated vector.
!&gt; </pre> <p><b>Author</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Date</b></p>
<p>December 2021</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; Based on the algorithm from
!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h3>subroutine dlartg (real(wp) f, real(wp) g, real(wp) c, real(wp) s, real(wp) r)</h3>
<p><b>DLARTG</b> generates a plane rotation with real cosine and real sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARTG generates a plane rotation so that
!&gt;
!&gt;    [  C  S  ]  .  [ F ]  =  [ R ]
!&gt;    [ -S  C  ]     [ G ]     [ 0 ]
!&gt;
!&gt; where C**2 + S**2 = 1.
!&gt;
!&gt; The mathematical formulas used for C and S are
!&gt;    R = sign(F) * sqrt(F**2 + G**2)
!&gt;    C = F / R
!&gt;    S = G / R
!&gt; Hence C &gt;= 0. The algorithm used to compute these quantities
!&gt; incorporates scaling to avoid overflow or underflow in computing the
!&gt; square root of the sum of squares.
!&gt;
!&gt; This version is discontinuous in R at F = 0 but it returns the same
!&gt; C and S as ZLARTG for complex inputs (F,0) and (G,0).
!&gt;
!&gt; This is a more accurate version of the BLAS1 routine DROTG,
!&gt; with the following other differences:
!&gt;    F and G are unchanged on return.
!&gt;    If G=0, then C=1 and S=0.
!&gt;    If F=0 and (G .ne. 0), then C=0 and S=sign(1,G) without doing any
!&gt;       floating point operations (saves work in DBDSQR when
!&gt;       there are zeros on the diagonal).
!&gt;
!&gt; Below, wp=&gt;dp stands for double precision from LA_CONSTANTS module.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is REAL(wp)
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL(wp)
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL(wp)
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL(wp)
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL(wp)
!&gt;          The nonzero component of the rotated vector.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>July 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h3>subroutine slartg (real(wp) f, real(wp) g, real(wp) c, real(wp) s, real(wp) r)</h3>
<p><b>SLARTG</b> generates a plane rotation with real cosine and real sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARTG generates a plane rotation so that
!&gt;
!&gt;    [  C  S  ]  .  [ F ]  =  [ R ]
!&gt;    [ -S  C  ]     [ G ]     [ 0 ]
!&gt;
!&gt; where C**2 + S**2 = 1.
!&gt;
!&gt; The mathematical formulas used for C and S are
!&gt;    R = sign(F) * sqrt(F**2 + G**2)
!&gt;    C = F / R
!&gt;    S = G / R
!&gt; Hence C &gt;= 0. The algorithm used to compute these quantities
!&gt; incorporates scaling to avoid overflow or underflow in computing the
!&gt; square root of the sum of squares.
!&gt;
!&gt; This version is discontinuous in R at F = 0 but it returns the same
!&gt; C and S as CLARTG for complex inputs (F,0) and (G,0).
!&gt;
!&gt; This is a more accurate version of the BLAS1 routine SROTG,
!&gt; with the following other differences:
!&gt;    F and G are unchanged on return.
!&gt;    If G=0, then C=1 and S=0.
!&gt;    If F=0 and (G .ne. 0), then C=0 and S=sign(1,G) without doing any
!&gt;       floating point operations (saves work in SBDSQR when
!&gt;       there are zeros on the diagonal).
!&gt;
!&gt; Below, wp=&gt;sp stands for single precision from LA_CONSTANTS module.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is REAL(wp)
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is REAL(wp)
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL(wp)
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL(wp)
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL(wp)
!&gt;          The nonzero component of the rotated vector.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>July 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h3>subroutine zlartg (complex(wp) f, complex(wp) g, real(wp) c, complex(wp) s, complex(wp) r)</h3>
<p><b>ZLARTG</b> generates a plane rotation with real cosine and complex sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARTG generates a plane rotation so that
!&gt;
!&gt;    [  C         S  ] . [ F ]  =  [ R ]
!&gt;    [ -conjg(S)  C  ]   [ G ]     [ 0 ]
!&gt;
!&gt; where C is real and C**2 + |S|**2 = 1.
!&gt;
!&gt; The mathematical formulas used for C and S are
!&gt;
!&gt;    sgn(x) = {  x / |x|,   x != 0
!&gt;             {  1,         x  = 0
!&gt;
!&gt;    R = sgn(F) * sqrt(|F|**2 + |G|**2)
!&gt;
!&gt;    C = |F| / sqrt(|F|**2 + |G|**2)
!&gt;
!&gt;    S = sgn(F) * conjg(G) / sqrt(|F|**2 + |G|**2)
!&gt;
!&gt; Special conditions:
!&gt;    If G=0, then C=1 and S=0.
!&gt;    If F=0, then C=0 and S is chosen so that R is real.
!&gt;
!&gt; When F and G are real, the formulas simplify to C = F/R and
!&gt; S = G/R, and the returned values of C, S, and R should be
!&gt; identical to those returned by DLARTG.
!&gt;
!&gt; The algorithm used to compute these quantities incorporates scaling
!&gt; to avoid overflow or underflow in computing the square root of the
!&gt; sum of squares.
!&gt;
!&gt; This is the same routine ZROTG fom BLAS1, except that
!&gt; F and G are unchanged on return.
!&gt;
!&gt; Below, wp=&gt;dp stands for double precision from LA_CONSTANTS module.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>F</i></p>
<pre>!&gt;          F is COMPLEX(wp)
!&gt;          The first component of vector to be rotated.
!&gt; </pre>
<p><i>G</i></p>

<pre>!&gt;          G is COMPLEX(wp)
!&gt;          The second component of vector to be rotated.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL(wp)
!&gt;          The cosine of the rotation.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX(wp)
!&gt;          The sine of the rotation.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is COMPLEX(wp)
!&gt;          The nonzero component of the rotated vector.
!&gt; </pre> <p><b>Author</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Date</b></p>
<p>December 2021</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; Based on the algorithm from
!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
