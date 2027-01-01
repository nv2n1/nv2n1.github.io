---
title: "stein(3)"
name: "stein"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stein/"
description: "stein – stein: eig, inverse iteration"
---

<p>stein – stein: eig, inverse iteration</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cstein (n, d, e, m, w, iblock, isplit, z, ldz, work, iwork, ifail, info) CSTEIN subroutine dstein (n, d, e, m, w, iblock, isplit, z, ldz, work, iwork, ifail, info) DSTEIN subroutine sstein (n, d, e, m, w, iblock, isplit, z, ldz, work, iwork, ifail, info) SSTEIN subroutine zstein (n, d, e, m, w, iblock, isplit, z, ldz, work, iwork, ifail, info) ZSTEIN</p> <h2>Function Documentation</h2> <h3>subroutine cstein (integer n, real, dimension( * ) d, real, dimension( * ) e, integer m, real, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, complex, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>CSTEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSTEIN computes the eigenvectors of a real symmetric tridiagonal
!&gt; matrix T corresponding to specified eigenvalues, using inverse
!&gt; iteration.
!&gt;
!&gt; The maximum number of iterations allowed for each eigenvector is
!&gt; specified by an internal parameter MAXITS (currently set to 5).
!&gt;
!&gt; Although the eigenvectors are real, they are stored in a complex
!&gt; array, which may be passed to CUNMTR or CUPMTR for back
!&gt; transformation to the eigenvectors of a complex Hermitian matrix
!&gt; which was reduced to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix
!&gt;          T, stored in elements 1 to N-1.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of eigenvectors to be found.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements of W contain the eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block.  ( The output array
!&gt;          W from SSTEBZ with ORDER = 'B' is expected here. )
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The submatrix indices associated with the corresponding
!&gt;          eigenvalues in W; IBLOCK(i)=1 if eigenvalue W(i) belongs to
!&gt;          the first submatrix from the top, =2 if W(i) belongs to
!&gt;          the second submatrix, etc.  ( The output array IBLOCK
!&gt;          from SSTEBZ is expected here. )
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt;          ( The output array ISPLIT from SSTEBZ is expected here. )
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, M)
!&gt;          The computed eigenvectors.  The eigenvector associated
!&gt;          with the eigenvalue W(i) is stored in the i-th column of
!&gt;          Z.  Any vector which fails to converge is set to its current
!&gt;          iterate after MAXITS iterations.
!&gt;          The imaginary parts of the eigenvectors are set to zero.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (5*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          On normal exit, all elements of IFAIL are zero.
!&gt;          If one or more eigenvectors fail to converge after
!&gt;          MAXITS iterations, then their indices are stored in
!&gt;          array IFAIL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, then i eigenvectors failed to converge
!&gt;               in MAXITS iterations.  Their indices are stored in
!&gt;               array IFAIL.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXITS  INTEGER, default = 5
!&gt;          The maximum number of iterations performed.
!&gt;
!&gt;  EXTRA   INTEGER, default = 2
!&gt;          The number of iterations performed after norm growth
!&gt;          criterion is satisfied, should be at least 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dstein (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, integer m, double precision, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>DSTEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSTEIN computes the eigenvectors of a real symmetric tridiagonal
!&gt; matrix T corresponding to specified eigenvalues, using inverse
!&gt; iteration.
!&gt;
!&gt; The maximum number of iterations allowed for each eigenvector is
!&gt; specified by an internal parameter MAXITS (currently set to 5).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix
!&gt;          T, in elements 1 to N-1.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of eigenvectors to be found.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements of W contain the eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block.  ( The output array
!&gt;          W from DSTEBZ with ORDER = 'B' is expected here. )
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The submatrix indices associated with the corresponding
!&gt;          eigenvalues in W; IBLOCK(i)=1 if eigenvalue W(i) belongs to
!&gt;          the first submatrix from the top, =2 if W(i) belongs to
!&gt;          the second submatrix, etc.  ( The output array IBLOCK
!&gt;          from DSTEBZ is expected here. )
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt;          ( The output array ISPLIT from DSTEBZ is expected here. )
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, M)
!&gt;          The computed eigenvectors.  The eigenvector associated
!&gt;          with the eigenvalue W(i) is stored in the i-th column of
!&gt;          Z.  Any vector which fails to converge is set to its current
!&gt;          iterate after MAXITS iterations.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (5*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          On normal exit, all elements of IFAIL are zero.
!&gt;          If one or more eigenvectors fail to converge after
!&gt;          MAXITS iterations, then their indices are stored in
!&gt;          array IFAIL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, then i eigenvectors failed to converge
!&gt;               in MAXITS iterations.  Their indices are stored in
!&gt;               array IFAIL.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXITS  INTEGER, default = 5
!&gt;          The maximum number of iterations performed.
!&gt;
!&gt;  EXTRA   INTEGER, default = 2
!&gt;          The number of iterations performed after norm growth
!&gt;          criterion is satisfied, should be at least 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sstein (integer n, real, dimension( * ) d, real, dimension( * ) e, integer m, real, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>SSTEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSTEIN computes the eigenvectors of a real symmetric tridiagonal
!&gt; matrix T corresponding to specified eigenvalues, using inverse
!&gt; iteration.
!&gt;
!&gt; The maximum number of iterations allowed for each eigenvector is
!&gt; specified by an internal parameter MAXITS (currently set to 5).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix
!&gt;          T, in elements 1 to N-1.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of eigenvectors to be found.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements of W contain the eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block.  ( The output array
!&gt;          W from SSTEBZ with ORDER = 'B' is expected here. )
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The submatrix indices associated with the corresponding
!&gt;          eigenvalues in W; IBLOCK(i)=1 if eigenvalue W(i) belongs to
!&gt;          the first submatrix from the top, =2 if W(i) belongs to
!&gt;          the second submatrix, etc.  ( The output array IBLOCK
!&gt;          from SSTEBZ is expected here. )
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt;          ( The output array ISPLIT from SSTEBZ is expected here. )
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, M)
!&gt;          The computed eigenvectors.  The eigenvector associated
!&gt;          with the eigenvalue W(i) is stored in the i-th column of
!&gt;          Z.  Any vector which fails to converge is set to its current
!&gt;          iterate after MAXITS iterations.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (5*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          On normal exit, all elements of IFAIL are zero.
!&gt;          If one or more eigenvectors fail to converge after
!&gt;          MAXITS iterations, then their indices are stored in
!&gt;          array IFAIL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit.
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, then i eigenvectors failed to converge
!&gt;               in MAXITS iterations.  Their indices are stored in
!&gt;               array IFAIL.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXITS  INTEGER, default = 5
!&gt;          The maximum number of iterations performed.
!&gt;
!&gt;  EXTRA   INTEGER, default = 2
!&gt;          The number of iterations performed after norm growth
!&gt;          criterion is satisfied, should be at least 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zstein (integer n, double precision, dimension( * ) d, double precision, dimension( * ) e, integer m, double precision, dimension( * ) w, integer, dimension( * ) iblock, integer, dimension( * ) isplit, complex*16, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer, dimension( * ) ifail, integer info)</h3>
<p><b>ZSTEIN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSTEIN computes the eigenvectors of a real symmetric tridiagonal
!&gt; matrix T corresponding to specified eigenvalues, using inverse
!&gt; iteration.
!&gt;
!&gt; The maximum number of iterations allowed for each eigenvector is
!&gt; specified by an internal parameter MAXITS (currently set to 5).
!&gt;
!&gt; Although the eigenvectors are real, they are stored in a complex
!&gt; array, which may be passed to ZUNMTR or ZUPMTR for back
!&gt; transformation to the eigenvectors of a complex Hermitian matrix
!&gt; which was reduced to tridiagonal form.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix
!&gt;          T, stored in elements 1 to N-1.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of eigenvectors to be found.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements of W contain the eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block.  ( The output array
!&gt;          W from DSTEBZ with ORDER = 'B' is expected here. )
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The submatrix indices associated with the corresponding
!&gt;          eigenvalues in W; IBLOCK(i)=1 if eigenvalue W(i) belongs to
!&gt;          the first submatrix from the top, =2 if W(i) belongs to
!&gt;          the second submatrix, etc.  ( The output array IBLOCK
!&gt;          from DSTEBZ is expected here. )
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into submatrices.
!&gt;          The first submatrix consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt;          ( The output array ISPLIT from DSTEBZ is expected here. )
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, M)
!&gt;          The computed eigenvectors.  The eigenvector associated
!&gt;          with the eigenvalue W(i) is stored in the i-th column of
!&gt;          Z.  Any vector which fails to converge is set to its current
!&gt;          iterate after MAXITS iterations.
!&gt;          The imaginary parts of the eigenvectors are set to zero.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (5*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>IFAIL</i></p>

<pre>!&gt;          IFAIL is INTEGER array, dimension (M)
!&gt;          On normal exit, all elements of IFAIL are zero.
!&gt;          If one or more eigenvectors fail to converge after
!&gt;          MAXITS iterations, then their indices are stored in
!&gt;          array IFAIL.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, then i eigenvectors failed to converge
!&gt;               in MAXITS iterations.  Their indices are stored in
!&gt;               array IFAIL.
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  MAXITS  INTEGER, default = 5
!&gt;          The maximum number of iterations performed.
!&gt;
!&gt;  EXTRA   INTEGER, default = 2
!&gt;          The number of iterations performed after norm growth
!&gt;          criterion is satisfied, should be at least 1.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
