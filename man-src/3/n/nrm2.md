---
title: "nrm2(3)"
name: "nrm2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nrm2/"
description: "nrm2 – nrm2: || x ||_2"
---

<p>nrm2 – nrm2: || x ||_2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>real(wp) function dnrm2 (n, x, incx) DNRM2 real(wp) function dznrm2 (n, x, incx) DZNRM2 real(wp) function scnrm2 (n, x, incx) SCNRM2 real(wp) function snrm2 (n, x, incx) SNRM2</p> <h2>Function Documentation</h2> <h3>real(wp) function dnrm2 (integer n, real(wp), dimension(*) x, integer incx)</h3>
<p><b>DNRM2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DNRM2 returns the euclidean norm of a vector via the function
!&gt; name, so that
!&gt;
!&gt;    DNRM2 := sqrt( x'*x )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER, storage spacing between elements of X
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine.  If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>August 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>real(wp) function dznrm2 (integer n, complex(wp), dimension(*) x, integer incx)</h3>
<p><b>DZNRM2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DZNRM2 returns the euclidean norm of a vector via the function
!&gt; name, so that
!&gt;
!&gt;    DZNRM2 := sqrt( x**H*x )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;         complex vector with N elements
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER, storage spacing between elements of X
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine.  If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>August 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>real(wp) function scnrm2 (integer n, complex(wp), dimension(*) x, integer incx)</h3>
<p><b>SCNRM2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SCNRM2 returns the euclidean norm of a vector via the function
!&gt; name, so that
!&gt;
!&gt;    SCNRM2 := sqrt( x**H*x )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;         complex vector with N elements
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER, storage spacing between elements of X
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine.  If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>August 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h3>real(wp) function snrm2 (integer n, real(wp), dimension(*) x, integer incx)</h3>
<p><b>SNRM2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SNRM2 returns the euclidean norm of a vector via the function
!&gt; name, so that
!&gt;
!&gt;    SNRM2 := sqrt( x'*x ).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;         number of elements in input vector(s)
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension ( 1 + ( N - 1 )*abs( INCX ) )
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER, storage spacing between elements of X
!&gt;          If INCX &gt; 0, X(1+(i-1)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX &lt; 0, X(1-(n-i)*INCX) = x(i) for 1 &lt;= i &lt;= n
!&gt;          If INCX = 0, x isn't a vector so there is no need to call
!&gt;          this subroutine.  If you call it anyway, it will count x(1)
!&gt;          in the vector norm N times.
!&gt; </pre> <p><b>Author</b></p>
<p>Edward Anderson, Lockheed Martin</p>
<p><b>Date</b></p>
<p>August 2016</p>
<p><b>Contributors:</b></p>
<p>Weslley Pereira, University of Colorado Denver, USA</p>
<p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Anderson E. (2017)
!&gt;  Algorithm 978: Safe Scaling in the Level 1 BLAS
!&gt;  ACM Trans Math Softw 44:1--28
!&gt;  https://doi.org/10.1145/3061665
!&gt;
!&gt;  Blue, James L. (1978)
!&gt;  A Portable Fortran Program to Find the Euclidean Norm of a Vector
!&gt;  ACM Trans Math Softw 4:15--23
!&gt;  https://doi.org/10.1145/355769.355771
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
