---
title: "laqhp(3)"
name: "laqhp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laqhp/"
description: "laqhp – laqhp: row/col scale matrix"
---

<p>laqhp – laqhp: row/col scale matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claqhp (uplo, n, ap, s, scond, amax, equed) CLAQHP scales a Hermitian matrix stored in packed form. subroutine claqsp (uplo, n, ap, s, scond, amax, equed) CLAQSP scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ. subroutine dlaqsp (uplo, n, ap, s, scond, amax, equed) DLAQSP scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ. subroutine slaqsp (uplo, n, ap, s, scond, amax, equed) SLAQSP scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ. subroutine zlaqhp (uplo, n, ap, s, scond, amax, equed) ZLAQHP scales a Hermitian matrix stored in packed form. subroutine zlaqsp (uplo, n, ap, s, scond, amax, equed) ZLAQSP scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ.</p> <h2>Function Documentation</h2> <h3>subroutine claqhp (character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQHP</b> scales a Hermitian matrix stored in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQHP equilibrates a Hermitian matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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

<p>NAG Ltd.</p> <h3>subroutine claqsp (character uplo, integer n, complex, dimension( * ) ap, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>CLAQSP</b> scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAQSP equilibrates a symmetric matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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

<p>NAG Ltd.</p> <h3>subroutine dlaqsp (character uplo, integer n, double precision, dimension( * ) ap, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>DLAQSP</b> scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAQSP equilibrates a symmetric matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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

<p>NAG Ltd.</p> <h3>subroutine slaqsp (character uplo, integer n, real, dimension( * ) ap, real, dimension( * ) s, real scond, real amax, character equed)</h3>
<p><b>SLAQSP</b> scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAQSP equilibrates a symmetric matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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

<p>NAG Ltd.</p> <h3>subroutine zlaqhp (character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQHP</b> scales a Hermitian matrix stored in packed form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQHP equilibrates a Hermitian matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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

<p>NAG Ltd.</p> <h3>subroutine zlaqsp (character uplo, integer n, complex*16, dimension( * ) ap, double precision, dimension( * ) s, double precision scond, double precision amax, character equed)</h3>
<p><b>ZLAQSP</b> scales a symmetric/Hermitian matrix in packed storage, using scaling factors computed by sppequ.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAQSP equilibrates a symmetric matrix A using the scaling factors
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array.  The j-th column of A
!&gt;          is stored in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;
!&gt;          On exit, the equilibrated matrix:  diag(S) * A * diag(S), in
!&gt;          the same storage format as A.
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
