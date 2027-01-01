---
title: "laqhe(3)"
name: "laqhe"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqhe/"
description: "laqhe – laqhe: row/col scale matrix"
---

<p>laqhe – laqhe: row/col scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqhe (uplo, n, a, lda, s, scond, amax, equed) CLAQHE scales a Hermitian matrix. subroutine claqsy (uplo, n, a, lda, s, scond, amax, equed) CLAQSY scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ. subroutine dlaqsy (uplo, n, a, lda, s, scond, amax, equed) DLAQSY scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ. subroutine slaqsy (uplo, n, a, lda, s, scond, amax, equed) SLAQSY scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ. subroutine zlaqhe (uplo, n, a, lda, s, scond, amax, equed) ZLAQHE scales a Hermitian matrix. subroutine zlaqsy (uplo, n, a, lda, s, scond, amax, equed) ZLAQSY scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ.</p> <h2>Function Documentation</h2> <h3>subroutine claqhe (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQHE</b> scales a Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQHE equilibrates a Hermitian matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine claqsy (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQSY</b> scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQSY equilibrates a symmetric matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaqsy (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>DLAQSY</b> scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQSY equilibrates a symmetric matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaqsy (character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>SLAQSY</b> scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQSY equilibrates a symmetric matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is REAL
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is REAL
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaqhe (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQHE</b> scales a Hermitian matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQHE equilibrates a Hermitian matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaqsy (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQSY</b> scales a symmetric/Hermitian matrix, using scaling factors computed by spoequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQSY equilibrates a symmetric matrix A using the scaling factors
!&gt; in the vector S.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if EQUED = 'Y', the equilibrated matrix:
!&gt;          diag(S) * A * diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(N,1).
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A.
!&gt; </pre>
<p><i>SCOND</i></p>

<pre>!&gt;          SCOND is DOUBLE PRECISION
!&gt;          Ratio of the smallest S(i) to the largest S(i).
!&gt; </pre>
<p><i>AMAX</i></p>

<pre>!&gt;          AMAX is DOUBLE PRECISION
!&gt;          Absolute value of largest matrix entry.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies whether or not equilibration was done.
!&gt;          = 'N':  No equilibration.
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  THRESH is a threshold value used to decide if scaling should be done
!&gt;  based on the ratio of the scaling factors.  If SCOND &lt; THRESH,
!&gt;  scaling is done.
!&gt;
!&gt;  LARGE and SMALL are threshold values used to decide if scaling should
!&gt;  be done based on the absolute size of the largest matrix element.
!&gt;  If AMAX &gt; LARGE or AMAX &lt; SMALL, scaling is done.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
