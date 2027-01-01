---
title: "laein(3)"
name: "laein"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laein/"
description: "laein – laein: eigvec by Hessenberg inverse iteration"
---

<p>laein – laein: eigvec by Hessenberg inverse iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claein (rightv, noinit, n, h, ldh, w, v, b, ldb, rwork, eps3, smlnum, info) CLAEIN computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration. subroutine dlaein (rightv, noinit, n, h, ldh, wr, wi, vr, vi, b, ldb, work, eps3, smlnum, bignum, info) DLAEIN computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration. subroutine slaein (rightv, noinit, n, h, ldh, wr, wi, vr, vi, b, ldb, work, eps3, smlnum, bignum, info) SLAEIN computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration. subroutine zlaein (rightv, noinit, n, h, ldh, w, v, b, ldb, rwork, eps3, smlnum, info) ZLAEIN computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration.</p> <h2>Function Documentation</h2> <h3>subroutine claein (logical rightv, logical noinit, integer n, complex, dimension( ldh, * ) h, integer ldh, complex w, complex, dimension( * ) v, complex, dimension( ldb, * ) b, integer ldb, real, dimension( * ) rwork, real eps3, real smlnum, integer info)</h3>
<p><b>CLAEIN</b> computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAEIN uses inverse iteration to find a right or left eigenvector
!&gt; corresponding to the eigenvalue W of a complex upper Hessenberg
!&gt; matrix H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RIGHTV</i></p>
<pre>!&gt;          RIGHTV is LOGICAL
!&gt;          = .TRUE. : compute right eigenvector;
!&gt;          = .FALSE.: compute left eigenvector.
!&gt; </pre>
<p><i>NOINIT</i></p>

<pre>!&gt;          NOINIT is LOGICAL
!&gt;          = .TRUE. : no initial vector supplied in V
!&gt;          = .FALSE.: initial vector supplied in V.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX
!&gt;          The eigenvalue of H whose corresponding right or left
!&gt;          eigenvector is to be computed.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (N)
!&gt;          On entry, if NOINIT = .FALSE., V must contain a starting
!&gt;          vector for inverse iteration; otherwise V need not be set.
!&gt;          On exit, V contains the computed eigenvector, normalized so
!&gt;          that the component of largest magnitude has magnitude 1; here
!&gt;          the magnitude of a complex number (x,y) is taken to be
!&gt;          |x| + |y|.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>EPS3</i></p>

<pre>!&gt;          EPS3 is REAL
!&gt;          A small machine-dependent value which is used to perturb
!&gt;          close eigenvalues, and to replace zero pivots.
!&gt; </pre>
<p><i>SMLNUM</i></p>

<pre>!&gt;          SMLNUM is REAL
!&gt;          A machine-dependent value close to the underflow threshold.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          = 1:  inverse iteration did not converge; V is set to the
!&gt;                last iterate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaein (logical rightv, logical noinit, integer n, double precision, dimension( ldh, * ) h, integer ldh, double precision wr, double precision wi, double precision, dimension( * ) vr, double precision, dimension( * ) vi, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) work, double precision eps3, double precision smlnum, double precision bignum, integer info)</h3>
<p><b>DLAEIN</b> computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAEIN uses inverse iteration to find a right or left eigenvector
!&gt; corresponding to the eigenvalue (WR,WI) of a real upper Hessenberg
!&gt; matrix H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RIGHTV</i></p>
<pre>!&gt;          RIGHTV is LOGICAL
!&gt;          = .TRUE. : compute right eigenvector;
!&gt;          = .FALSE.: compute left eigenvector.
!&gt; </pre>
<p><i>NOINIT</i></p>

<pre>!&gt;          NOINIT is LOGICAL
!&gt;          = .TRUE. : no initial vector supplied in (VR,VI).
!&gt;          = .FALSE.: initial vector supplied in (VR,VI).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION
!&gt;          The real and imaginary parts of the eigenvalue of H whose
!&gt;          corresponding right or left eigenvector is to be computed.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>VI</i></p>

<pre>!&gt;          VI is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, if NOINIT = .FALSE. and WI = 0.0, VR must contain
!&gt;          a real starting vector for inverse iteration using the real
!&gt;          eigenvalue WR; if NOINIT = .FALSE. and WI.ne.0.0, VR and VI
!&gt;          must contain the real and imaginary parts of a complex
!&gt;          starting vector for inverse iteration using the complex
!&gt;          eigenvalue (WR,WI); otherwise VR and VI need not be set.
!&gt;          On exit, if WI = 0.0 (real eigenvalue), VR contains the
!&gt;          computed real eigenvector; if WI.ne.0.0 (complex eigenvalue),
!&gt;          VR and VI contain the real and imaginary parts of the
!&gt;          computed complex eigenvector. The eigenvector is normalized
!&gt;          so that the component of largest magnitude has magnitude 1;
!&gt;          here the magnitude of a complex number (x,y) is taken to be
!&gt;          |x| + |y|.
!&gt;          VI is not referenced if WI = 0.0.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= N+1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>EPS3</i></p>

<pre>!&gt;          EPS3 is DOUBLE PRECISION
!&gt;          A small machine-dependent value which is used to perturb
!&gt;          close eigenvalues, and to replace zero pivots.
!&gt; </pre>
<p><i>SMLNUM</i></p>

<pre>!&gt;          SMLNUM is DOUBLE PRECISION
!&gt;          A machine-dependent value close to the underflow threshold.
!&gt; </pre>
<p><i>BIGNUM</i></p>

<pre>!&gt;          BIGNUM is DOUBLE PRECISION
!&gt;          A machine-dependent value close to the overflow threshold.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          = 1:  inverse iteration did not converge; VR is set to the
!&gt;                last iterate, and so is VI if WI.ne.0.0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaein (logical rightv, logical noinit, integer n, real, dimension( ldh, * ) h, integer ldh, real wr, real wi, real, dimension( * ) vr, real, dimension( * ) vi, real, dimension( ldb, * ) b, integer ldb, real, dimension( * ) work, real eps3, real smlnum, real bignum, integer info)</h3>
<p><b>SLAEIN</b> computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAEIN uses inverse iteration to find a right or left eigenvector
!&gt; corresponding to the eigenvalue (WR,WI) of a real upper Hessenberg
!&gt; matrix H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RIGHTV</i></p>
<pre>!&gt;          RIGHTV is LOGICAL
!&gt;          = .TRUE. : compute right eigenvector;
!&gt;          = .FALSE.: compute left eigenvector.
!&gt; </pre>
<p><i>NOINIT</i></p>

<pre>!&gt;          NOINIT is LOGICAL
!&gt;          = .TRUE. : no initial vector supplied in (VR,VI).
!&gt;          = .FALSE.: initial vector supplied in (VR,VI).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL
!&gt;          The real and imaginary parts of the eigenvalue of H whose
!&gt;          corresponding right or left eigenvector is to be computed.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (N)
!&gt; </pre>
<p><i>VI</i></p>

<pre>!&gt;          VI is REAL array, dimension (N)
!&gt;          On entry, if NOINIT = .FALSE. and WI = 0.0, VR must contain
!&gt;          a real starting vector for inverse iteration using the real
!&gt;          eigenvalue WR; if NOINIT = .FALSE. and WI.ne.0.0, VR and VI
!&gt;          must contain the real and imaginary parts of a complex
!&gt;          starting vector for inverse iteration using the complex
!&gt;          eigenvalue (WR,WI); otherwise VR and VI need not be set.
!&gt;          On exit, if WI = 0.0 (real eigenvalue), VR contains the
!&gt;          computed real eigenvector; if WI.ne.0.0 (complex eigenvalue),
!&gt;          VR and VI contain the real and imaginary parts of the
!&gt;          computed complex eigenvector. The eigenvector is normalized
!&gt;          so that the component of largest magnitude has magnitude 1;
!&gt;          here the magnitude of a complex number (x,y) is taken to be
!&gt;          |x| + |y|.
!&gt;          VI is not referenced if WI = 0.0.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= N+1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>EPS3</i></p>

<pre>!&gt;          EPS3 is REAL
!&gt;          A small machine-dependent value which is used to perturb
!&gt;          close eigenvalues, and to replace zero pivots.
!&gt; </pre>
<p><i>SMLNUM</i></p>

<pre>!&gt;          SMLNUM is REAL
!&gt;          A machine-dependent value close to the underflow threshold.
!&gt; </pre>
<p><i>BIGNUM</i></p>

<pre>!&gt;          BIGNUM is REAL
!&gt;          A machine-dependent value close to the overflow threshold.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          = 1:  inverse iteration did not converge; VR is set to the
!&gt;                last iterate, and so is VI if WI.ne.0.0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaein (logical rightv, logical noinit, integer n, complex*16, dimension( ldh, * ) h, integer ldh, complex*16 w, complex*16, dimension( * ) v, complex*16, dimension( ldb, * ) b, integer ldb, double precision, dimension( * ) rwork, double precision eps3, double precision smlnum, integer info)</h3>
<p><b>ZLAEIN</b> computes a specified right or left eigenvector of an upper Hessenberg matrix by inverse iteration.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAEIN uses inverse iteration to find a right or left eigenvector
!&gt; corresponding to the eigenvalue W of a complex upper Hessenberg
!&gt; matrix H.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RIGHTV</i></p>
<pre>!&gt;          RIGHTV is LOGICAL
!&gt;          = .TRUE. : compute right eigenvector;
!&gt;          = .FALSE.: compute left eigenvector.
!&gt; </pre>
<p><i>NOINIT</i></p>

<pre>!&gt;          NOINIT is LOGICAL
!&gt;          = .TRUE. : no initial vector supplied in V
!&gt;          = .FALSE.: initial vector supplied in V.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix H.  N &gt;= 0.
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 array, dimension (LDH,N)
!&gt;          The upper Hessenberg matrix H.
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the array H.  LDH &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16
!&gt;          The eigenvalue of H whose corresponding right or left
!&gt;          eigenvector is to be computed.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (N)
!&gt;          On entry, if NOINIT = .FALSE., V must contain a starting
!&gt;          vector for inverse iteration; otherwise V need not be set.
!&gt;          On exit, V contains the computed eigenvector, normalized so
!&gt;          that the component of largest magnitude has magnitude 1; here
!&gt;          the magnitude of a complex number (x,y) is taken to be
!&gt;          |x| + |y|.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>EPS3</i></p>

<pre>!&gt;          EPS3 is DOUBLE PRECISION
!&gt;          A small machine-dependent value which is used to perturb
!&gt;          close eigenvalues, and to replace zero pivots.
!&gt; </pre>
<p><i>SMLNUM</i></p>

<pre>!&gt;          SMLNUM is DOUBLE PRECISION
!&gt;          A machine-dependent value close to the underflow threshold.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          = 1:  inverse iteration did not converge; V is set to the
!&gt;                last iterate.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
