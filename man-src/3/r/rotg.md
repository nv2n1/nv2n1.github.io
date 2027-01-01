---
title: "rotg(3)"
name: "rotg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rotg/"
description: "rotg – rotg: generate plane rotation (cf. lartg)"
---

<p>rotg – rotg: generate plane rotation (cf. lartg)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine crotg (a, b, c, s) CROTG generates a Givens rotation with real cosine and complex sine. subroutine drotg (a, b, c, s) DROTG subroutine srotg (a, b, c, s) SROTG subroutine zrotg (a, b, c, s) ZROTG generates a Givens rotation with real cosine and complex sine.</p> <h2>Function Documentation</h2> <h3>subroutine crotg (complex(wp) a, complex(wp) b, real(wp) c, complex(wp) s)</h3>
<p><b>CROTG</b> generates a Givens rotation with real cosine and complex sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CROTG constructs a plane rotation
!&gt;    [  c         s ] [ a ] = [ r ]
!&gt;    [ -conjg(s)  c ] [ b ]   [ 0 ]
!&gt; where c is real, s is complex, and c**2 + conjg(s)*s = 1.
!&gt;
!&gt; The computation uses the formulas
!&gt;    |x| = sqrt( Re(x)**2 + Im(x)**2 )
!&gt;    sgn(x) = x / |x|  if x /= 0
!&gt;           = 1        if x  = 0
!&gt;    c = |a| / sqrt(|a|**2 + |b|**2)
!&gt;    s = sgn(a) * conjg(b) / sqrt(|a|**2 + |b|**2)
!&gt;    r = sgn(a)*sqrt(|a|**2 + |b|**2)
!&gt; When a and b are real and r /= 0, the formulas simplify to
!&gt;    c = a / r
!&gt;    s = b / r
!&gt; the same as in SROTG when |a| &gt; |b|.  When |b| &gt;= |a|, the
!&gt; sign of c and s will be different from those computed by SROTG
!&gt; if the signs of a and b are not the same.
!&gt;
!&gt; </pre> <p><b>See also</b></p>
<p><b>lartg: generate plane rotation, more accurate than BLAS rot</b>,</p>
<p><b>lartgp: generate plane rotation, more accurate than BLAS rot</b></p> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is COMPLEX
!&gt;          On entry, the scalar a.
!&gt;          On exit, the scalar r.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX
!&gt;          The scalar b.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;          The scalar c.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX
!&gt;          The scalar s.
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
!&gt; </pre> <h3>subroutine drotg (real(wp) a, real(wp) b, real(wp) c, real(wp) s)</h3>
<p><b>DROTG</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DROTG constructs a plane rotation
!&gt;    [  c  s ] [ a ] = [ r ]
!&gt;    [ -s  c ] [ b ]   [ 0 ]
!&gt; satisfying c**2 + s**2 = 1.
!&gt;
!&gt; The computation uses the formulas
!&gt;    sigma = sgn(a)    if |a| &gt;  |b|
!&gt;          = sgn(b)    if |b| &gt;= |a|
!&gt;    r = sigma*sqrt( a**2 + b**2 )
!&gt;    c = 1; s = 0      if r = 0
!&gt;    c = a/r; s = b/r  if r != 0
!&gt; The subroutine also computes
!&gt;    z = s    if |a| &gt; |b|,
!&gt;      = 1/c  if |b| &gt;= |a| and c != 0
!&gt;      = 1    if c = 0
!&gt; This allows c and s to be reconstructed from z as follows:
!&gt;    If z = 1, set c = 0, s = 1.
!&gt;    If |z| &lt; 1, set c = sqrt(1 - z**2) and s = z.
!&gt;    If |z| &gt; 1, set c = 1/z and s = sqrt( 1 - c**2).
!&gt;
!&gt; </pre> <p><b>See also</b></p>
<p><b>lartg: generate plane rotation, more accurate than BLAS rot</b>,</p>
<p><b>lartgp: generate plane rotation, more accurate than BLAS rot</b></p> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE PRECISION
!&gt;          On entry, the scalar a.
!&gt;          On exit, the scalar r.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION
!&gt;          On entry, the scalar b.
!&gt;          On exit, the scalar z.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;          The scalar c.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;          The scalar s.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h3>subroutine srotg (real(wp) a, real(wp) b, real(wp) c, real(wp) s)</h3>
<p><b>SROTG</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SROTG constructs a plane rotation
!&gt;    [  c  s ] [ a ] = [ r ]
!&gt;    [ -s  c ] [ b ]   [ 0 ]
!&gt; satisfying c**2 + s**2 = 1.
!&gt;
!&gt; The computation uses the formulas
!&gt;    sigma = sgn(a)    if |a| &gt;  |b|
!&gt;          = sgn(b)    if |b| &gt;= |a|
!&gt;    r = sigma*sqrt( a**2 + b**2 )
!&gt;    c = 1; s = 0      if r = 0
!&gt;    c = a/r; s = b/r  if r != 0
!&gt; The subroutine also computes
!&gt;    z = s    if |a| &gt; |b|,
!&gt;      = 1/c  if |b| &gt;= |a| and c != 0
!&gt;      = 1    if c = 0
!&gt; This allows c and s to be reconstructed from z as follows:
!&gt;    If z = 1, set c = 0, s = 1.
!&gt;    If |z| &lt; 1, set c = sqrt(1 - z**2) and s = z.
!&gt;    If |z| &gt; 1, set c = 1/z and s = sqrt( 1 - c**2).
!&gt;
!&gt; </pre> <p><b>See also</b></p>
<p><b>lartg: generate plane rotation, more accurate than BLAS rot</b>,</p>
<p><b>lartgp: generate plane rotation, more accurate than BLAS rot</b></p> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is REAL
!&gt;          On entry, the scalar a.
!&gt;          On exit, the scalar r.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL
!&gt;          On entry, the scalar b.
!&gt;          On exit, the scalar z.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL
!&gt;          The scalar c.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;          The scalar s.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt; </pre> <h3>subroutine zrotg (complex(wp) a, complex(wp) b, real(wp) c, complex(wp) s)</h3>
<p><b>ZROTG</b> generates a Givens rotation with real cosine and complex sine.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZROTG constructs a plane rotation
!&gt;    [  c         s ] [ a ] = [ r ]
!&gt;    [ -conjg(s)  c ] [ b ]   [ 0 ]
!&gt; where c is real, s is complex, and c**2 + conjg(s)*s = 1.
!&gt;
!&gt; The computation uses the formulas
!&gt;    |x| = sqrt( Re(x)**2 + Im(x)**2 )
!&gt;    sgn(x) = x / |x|  if x /= 0
!&gt;           = 1        if x  = 0
!&gt;    c = |a| / sqrt(|a|**2 + |b|**2)
!&gt;    s = sgn(a) * conjg(b) / sqrt(|a|**2 + |b|**2)
!&gt;    r = sgn(a)*sqrt(|a|**2 + |b|**2)
!&gt; When a and b are real and r /= 0, the formulas simplify to
!&gt;    c = a / r
!&gt;    s = b / r
!&gt; the same as in DROTG when |a| &gt; |b|.  When |b| &gt;= |a|, the
!&gt; sign of c and s will be different from those computed by DROTG
!&gt; if the signs of a and b are not the same.
!&gt;
!&gt; </pre> <p><b>See also</b></p>
<p><b>lartg: generate plane rotation, more accurate than BLAS rot</b>,</p>
<p><b>lartgp: generate plane rotation, more accurate than BLAS rot</b></p> <p><b>Parameters</b></p>
<p><i>A</i></p>
<pre>!&gt;          A is DOUBLE COMPLEX
!&gt;          On entry, the scalar a.
!&gt;          On exit, the scalar r.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE COMPLEX
!&gt;          The scalar b.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION
!&gt;          The scalar c.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE COMPLEX
!&gt;          The scalar s.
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
