---
title: "heequb(3)"
name: "heequb"
section: "3"
letter: "h"
url: "/docs/linux/man/3-heequb/"
description: "heequb – {he,sy}equb: equilibration, power of 2"
---

<p>heequb – {he,sy}equb: equilibration, power of 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cheequb (uplo, n, a, lda, s, scond, amax, work, info) CHEEQUB subroutine csyequb (uplo, n, a, lda, s, scond, amax, work, info) CSYEQUB subroutine dsyequb (uplo, n, a, lda, s, scond, amax, work, info) DSYEQUB subroutine ssyequb (uplo, n, a, lda, s, scond, amax, work, info) SSYEQUB subroutine zheequb (uplo, n, a, lda, s, scond, amax, work, info) ZHEEQUB subroutine zsyequb (uplo, n, a, lda, s, scond, amax, work, info) ZSYEQUB</p> <h2>Function Documentation</h2> <h3>subroutine cheequb (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, complex, dimension( * ) work, integer info)</h3>
<p><b>CHEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEEQUB computes row and column scalings intended to equilibrate a
!&gt; Hermitian matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The N-by-N Hermitian matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h3>subroutine csyequb (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, complex, dimension( * ) work, integer info)</h3>
<p><b>CSYEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The N-by-N symmetric matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h3>subroutine dsyequb (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, double precision, dimension( * ) work, integer info)</h3>
<p><b>DSYEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The N-by-N symmetric matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h3>subroutine ssyequb (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, real, dimension( * ) work, integer info)</h3>
<p><b>SSYEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The N-by-N symmetric matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h3>subroutine zheequb (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZHEEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEEQUB computes row and column scalings intended to equilibrate a
!&gt; Hermitian matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The N-by-N Hermitian matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h3>subroutine zsyequb (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, complex*16, dimension( * ) work, integer info)</h3>
<p><b>ZSYEQUB</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYEQUB computes row and column scalings intended to equilibrate a
!&gt; symmetric matrix A (with respect to the Euclidean norm) and reduce
!&gt; its condition number. The scale factors S are computed by the BIN
!&gt; algorithm (see references) so that the scaled matrix B with elements
!&gt; B(i,j) = S(i)*A(i,j)*S(j) has a condition number within a factor N of
!&gt; the smallest possible condition number over all possible diagonal
!&gt; scalings.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A. N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The N-by-N symmetric matrix whose scaling factors are to be
!&gt;          computed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          If INFO = 0, S contains the scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          If INFO = 0, S contains the ratio of the smallest S(i) to
!&gt;          the largest S(i). If SCOND &gt;= 0.1 and AMAX is neither too
!&gt;          large nor too small, it is not worth scaling by S.
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Largest absolute value of any matrix element. If AMAX is
!&gt;          very close to overflow or very close to underflow, the
!&gt;          matrix should be scaled.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the i-th diagonal element is nonpositive.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>References:</b></p>
<p>Livne, O.E. and Golub, G.H., &quot;Scaling by Binormalization&quot;,
<br/>
Numerical Algorithms, vol. 35, no. 1, pp. 97-120, January 2004.
<br/>
DOI 10.1023/B:NUMA.0000016606.32820.69
<br/>
Tech report version: http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.3.1679</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
