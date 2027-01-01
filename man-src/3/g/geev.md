---
title: "geev(3)"
name: "geev"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geev/"
description: "geev – geev: eig"
---

<p>geev – geev: eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgeev (jobvl, jobvr, n, a, lda, w, vl, ldvl, vr, ldvr, work, lwork, rwork, info) CGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine dgeev (jobvl, jobvr, n, a, lda, wr, wi, vl, ldvl, vr, ldvr, work, lwork, info) DGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine sgeev (jobvl, jobvr, n, a, lda, wr, wi, vl, ldvl, vr, ldvr, work, lwork, info) SGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices subroutine zgeev (jobvl, jobvr, n, a, lda, w, vl, ldvl, vr, ldvr, work, lwork, rwork, info) ZGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgeev (character jobvl, character jobvr, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) w, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEEV computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of are computed.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          W contains the computed eigenvalues.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          u(j) = VL(:,j), the j-th column of VL.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          v(j) = VR(:,j), the j-th column of VR.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors have been computed;
!&gt;                elements i+1:N of W contain eigenvalues which have
!&gt;                converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgeev (character jobvl, character jobvr, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) wr, double precision, dimension( * ) wi, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> DGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEEV computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate-transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues.  Complex
!&gt;          conjugate pairs of eigenvalues appear consecutively
!&gt;          with the eigenvalue having the positive imaginary part
!&gt;          first.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          If the j-th eigenvalue is real, then u(j) = VL(:,j),
!&gt;          the j-th column of VL.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then u(j) = VL(:,j) + i*VL(:,j+1) and
!&gt;          u(j+1) = VL(:,j) - i*VL(:,j+1).
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          If the j-th eigenvalue is real, then v(j) = VR(:,j),
!&gt;          the j-th column of VR.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then v(j) = VR(:,j) + i*VR(:,j+1) and
!&gt;          v(j+1) = VR(:,j) - i*VR(:,j+1).
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N), and
!&gt;          if JOBVL = 'V' or JOBVR = 'V', LWORK &gt;= 4*N.  For good
!&gt;          performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors have been computed;
!&gt;                elements i+1:N of WR and WI contain eigenvalues which
!&gt;                have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgeev (character jobvl, character jobvr, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) wr, real, dimension( * ) wi, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b> SGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEEV computes for an N-by-N real nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate-transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of A are computed.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;          WR and WI contain the real and imaginary parts,
!&gt;          respectively, of the computed eigenvalues.  Complex
!&gt;          conjugate pairs of eigenvalues appear consecutively
!&gt;          with the eigenvalue having the positive imaginary part
!&gt;          first.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          If the j-th eigenvalue is real, then u(j) = VL(:,j),
!&gt;          the j-th column of VL.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then u(j) = VL(:,j) + i*VL(:,j+1) and
!&gt;          u(j+1) = VL(:,j) - i*VL(:,j+1).
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          If the j-th eigenvalue is real, then v(j) = VR(:,j),
!&gt;          the j-th column of VR.
!&gt;          If the j-th and (j+1)-st eigenvalues form a complex
!&gt;          conjugate pair, then v(j) = VR(:,j) + i*VR(:,j+1) and
!&gt;          v(j+1) = VR(:,j) - i*VR(:,j+1).
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,3*N), and
!&gt;          if JOBVL = 'V' or JOBVR = 'V', LWORK &gt;= 4*N.  For good
!&gt;          performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors have been computed;
!&gt;                elements i+1:N of WR and WI contain eigenvalues which
!&gt;                have converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgeev (character jobvl, character jobvr, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) w, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGEEV computes the eigenvalues and, optionally, the left and/or right eigenvectors for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEEV computes for an N-by-N complex nonsymmetric matrix A, the
!&gt; eigenvalues and, optionally, the left and/or right eigenvectors.
!&gt;
!&gt; The right eigenvector v(j) of A satisfies
!&gt;                  A * v(j) = lambda(j) * v(j)
!&gt; where lambda(j) is its eigenvalue.
!&gt; The left eigenvector u(j) of A satisfies
!&gt;               u(j)**H * A = lambda(j) * u(j)**H
!&gt; where u(j)**H denotes the conjugate transpose of u(j).
!&gt;
!&gt; The computed eigenvectors are normalized to have Euclidean norm
!&gt; equal to 1 and largest component real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOBVL</i></p>
<pre>!&gt;          JOBVL is CHARACTER*1
!&gt;          = 'N': left eigenvectors of A are not computed;
!&gt;          = 'V': left eigenvectors of are computed.
!&gt; </pre>
<p><i>JOBVR</i></p>

<pre>!&gt;          JOBVR is CHARACTER*1
!&gt;          = 'N': right eigenvectors of A are not computed;
!&gt;          = 'V': right eigenvectors of A are computed.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the N-by-N matrix A.
!&gt;          On exit, A has been overwritten.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          W contains the computed eigenvalues.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,N)
!&gt;          If JOBVL = 'V', the left eigenvectors u(j) are stored one
!&gt;          after another in the columns of VL, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVL = 'N', VL is not referenced.
!&gt;          u(j) = VL(:,j), the j-th column of VL.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.  LDVL &gt;= 1; if
!&gt;          JOBVL = 'V', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,N)
!&gt;          If JOBVR = 'V', the right eigenvectors v(j) are stored one
!&gt;          after another in the columns of VR, in the same order
!&gt;          as their eigenvalues.
!&gt;          If JOBVR = 'N', VR is not referenced.
!&gt;          v(j) = VR(:,j), the j-th column of VR.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.  LDVR &gt;= 1; if
!&gt;          JOBVR = 'V', LDVR &gt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,2*N).
!&gt;          For good performance, LWORK must generally be larger.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;          &gt; 0:  if INFO = i, the QR algorithm failed to compute all the
!&gt;                eigenvalues, and no eigenvectors have been computed;
!&gt;                elements i+1:N of W contain eigenvalues which have
!&gt;                converged.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
