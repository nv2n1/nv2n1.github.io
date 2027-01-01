---
title: "lalsd(3)"
name: "lalsd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lalsd/"
description: "lalsd – lalsd: uses SVD for least squares, step in gelsd"
---

<p>lalsd – lalsd: uses SVD for least squares, step in gelsd</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clalsd (uplo, smlsiz, n, nrhs, d, e, b, ldb, rcond, rank, work, rwork, iwork, info) CLALSD uses the singular value decomposition of A to solve the least squares problem. subroutine dlalsd (uplo, smlsiz, n, nrhs, d, e, b, ldb, rcond, rank, work, iwork, info) DLALSD uses the singular value decomposition of A to solve the least squares problem. subroutine slalsd (uplo, smlsiz, n, nrhs, d, e, b, ldb, rcond, rank, work, iwork, info) SLALSD uses the singular value decomposition of A to solve the least squares problem. subroutine zlalsd (uplo, smlsiz, n, nrhs, d, e, b, ldb, rcond, rank, work, rwork, iwork, info) ZLALSD uses the singular value decomposition of A to solve the least squares problem.</p> <h2>Function Documentation</h2> <h3>subroutine clalsd (character uplo, integer smlsiz, integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, complex, dimension( ldb, * ) b, integer ldb, real rcond, integer rank, complex, dimension( * ) work, real, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CLALSD</b> uses the singular value decomposition of A to solve the least squares problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLALSD uses the singular value decomposition of A to solve the least
!&gt; squares problem of finding X to minimize the Euclidean norm of each
!&gt; column of A*X-B, where A is N-by-N upper bidiagonal, and X and B
!&gt; are N-by-NRHS. The solution X overwrites B.
!&gt;
!&gt; The singular values of A smaller than RCOND times the largest
!&gt; singular value are treated as zero in solving the least squares
!&gt; problem; in this case a minimum norm solution is returned.
!&gt; The actual singular values are returned in D in ascending order.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;         = 'U': D and E define an upper bidiagonal matrix.
!&gt;         = 'L': D and E define a  lower bidiagonal matrix.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the  bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B. NRHS must be at least 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit, if INFO = 0, D contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;         Contains the super-diagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem. On output, B contains the solution X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;         The singular values of A less than or equal to RCOND times
!&gt;         the largest singular value are treated as zero in solving
!&gt;         the least squares problem. If RCOND is negative,
!&gt;         machine precision is used instead.
!&gt;         For example, if diag(S)*X=B were the least squares problem,
!&gt;         where diag(S) is a diagonal matrix of singular values, the
!&gt;         solution would be X(i) = B(i) / S(i) if S(i) is greater than
!&gt;         RCOND*max(S), and X(i) = 0 if S(i) is less than or equal to
!&gt;         RCOND*max(S).
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;         The number of singular values of A greater than RCOND times
!&gt;         the largest singular value.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N * NRHS).
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension at least
!&gt;         (9*N + 2*N*SMLSIZ + 8*N*NLVL + 3*SMLSIZ*NRHS +
!&gt;         MAX( (SMLSIZ+1)**2, N*(1+NRHS) + 2*NRHS ),
!&gt;         where
!&gt;         NLVL = MAX( 0, INT( LOG_2( MIN( M,N )/(SMLSIZ+1) ) ) + 1 )
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (3*N*NLVL + 11*N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  The algorithm failed to compute a singular value while
!&gt;               working on the submatrix lying in rows and columns
!&gt;               INFO/(N+1) through MOD(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine dlalsd (character uplo, integer smlsiz, integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldb, * ) b, integer ldb, double precision rcond, integer rank, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLALSD</b> uses the singular value decomposition of A to solve the least squares problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLALSD uses the singular value decomposition of A to solve the least
!&gt; squares problem of finding X to minimize the Euclidean norm of each
!&gt; column of A*X-B, where A is N-by-N upper bidiagonal, and X and B
!&gt; are N-by-NRHS. The solution X overwrites B.
!&gt;
!&gt; The singular values of A smaller than RCOND times the largest
!&gt; singular value are treated as zero in solving the least squares
!&gt; problem; in this case a minimum norm solution is returned.
!&gt; The actual singular values are returned in D in ascending order.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;         = 'U': D and E define an upper bidiagonal matrix.
!&gt;         = 'L': D and E define a  lower bidiagonal matrix.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the  bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B. NRHS must be at least 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit, if INFO = 0, D contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;         Contains the super-diagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem. On output, B contains the solution X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;         The singular values of A less than or equal to RCOND times
!&gt;         the largest singular value are treated as zero in solving
!&gt;         the least squares problem. If RCOND is negative,
!&gt;         machine precision is used instead.
!&gt;         For example, if diag(S)*X=B were the least squares problem,
!&gt;         where diag(S) is a diagonal matrix of singular values, the
!&gt;         solution would be X(i) = B(i) / S(i) if S(i) is greater than
!&gt;         RCOND*max(S), and X(i) = 0 if S(i) is less than or equal to
!&gt;         RCOND*max(S).
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;         The number of singular values of A greater than RCOND times
!&gt;         the largest singular value.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension at least
!&gt;         (9*N + 2*N*SMLSIZ + 8*N*NLVL + N*NRHS + (SMLSIZ+1)**2),
!&gt;         where NLVL = max(0, INT(log_2 (N/(SMLSIZ+1))) + 1).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension at least
!&gt;         (3*N*NLVL + 11*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  The algorithm failed to compute a singular value while
!&gt;               working on the submatrix lying in rows and columns
!&gt;               INFO/(N+1) through MOD(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine slalsd (character uplo, integer smlsiz, integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldb, * ) b, integer ldb, real rcond, integer rank, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLALSD</b> uses the singular value decomposition of A to solve the least squares problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLALSD uses the singular value decomposition of A to solve the least
!&gt; squares problem of finding X to minimize the Euclidean norm of each
!&gt; column of A*X-B, where A is N-by-N upper bidiagonal, and X and B
!&gt; are N-by-NRHS. The solution X overwrites B.
!&gt;
!&gt; The singular values of A smaller than RCOND times the largest
!&gt; singular value are treated as zero in solving the least squares
!&gt; problem; in this case a minimum norm solution is returned.
!&gt; The actual singular values are returned in D in ascending order.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;         = 'U': D and E define an upper bidiagonal matrix.
!&gt;         = 'L': D and E define a  lower bidiagonal matrix.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the  bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B. NRHS must be at least 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit, if INFO = 0, D contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;         Contains the super-diagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem. On output, B contains the solution X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;         The singular values of A less than or equal to RCOND times
!&gt;         the largest singular value are treated as zero in solving
!&gt;         the least squares problem. If RCOND is negative,
!&gt;         machine precision is used instead.
!&gt;         For example, if diag(S)*X=B were the least squares problem,
!&gt;         where diag(S) is a diagonal matrix of singular values, the
!&gt;         solution would be X(i) = B(i) / S(i) if S(i) is greater than
!&gt;         RCOND*max(S), and X(i) = 0 if S(i) is less than or equal to
!&gt;         RCOND*max(S).
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;         The number of singular values of A greater than RCOND times
!&gt;         the largest singular value.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension at least
!&gt;         (9*N + 2*N*SMLSIZ + 8*N*NLVL + N*NRHS + (SMLSIZ+1)**2),
!&gt;         where NLVL = max(0, INT(log_2 (N/(SMLSIZ+1))) + 1).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension at least
!&gt;         (3*N*NLVL + 11*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  The algorithm failed to compute a singular value while
!&gt;               working on the submatrix lying in rows and columns
!&gt;               INFO/(N+1) through MOD(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h3>subroutine zlalsd (character uplo, integer smlsiz, integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, complex*16, dimension( ldb, * ) b, integer ldb, double precision rcond, integer rank, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZLALSD</b> uses the singular value decomposition of A to solve the least squares problem.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLALSD uses the singular value decomposition of A to solve the least
!&gt; squares problem of finding X to minimize the Euclidean norm of each
!&gt; column of A*X-B, where A is N-by-N upper bidiagonal, and X and B
!&gt; are N-by-NRHS. The solution X overwrites B.
!&gt;
!&gt; The singular values of A smaller than RCOND times the largest
!&gt; singular value are treated as zero in solving the least squares
!&gt; problem; in this case a minimum norm solution is returned.
!&gt; The actual singular values are returned in D in ascending order.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;         = 'U': D and E define an upper bidiagonal matrix.
!&gt;         = 'L': D and E define a  lower bidiagonal matrix.
!&gt; </pre>
<p><i>SMLSIZ</i></p>

<pre>!&gt;          SMLSIZ is INTEGER
!&gt;         The maximum size of the subproblems at the bottom of the
!&gt;         computation tree.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;         The dimension of the  bidiagonal matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;         The number of columns of B. NRHS must be at least 1.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;         On entry D contains the main diagonal of the bidiagonal
!&gt;         matrix. On exit, if INFO = 0, D contains its singular values.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;         Contains the super-diagonal entries of the bidiagonal matrix.
!&gt;         On exit, E has been destroyed.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;         On input, B contains the right hand sides of the least
!&gt;         squares problem. On output, B contains the solution X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;         The leading dimension of B in the calling subprogram.
!&gt;         LDB must be at least max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;         The singular values of A less than or equal to RCOND times
!&gt;         the largest singular value are treated as zero in solving
!&gt;         the least squares problem. If RCOND is negative,
!&gt;         machine precision is used instead.
!&gt;         For example, if diag(S)*X=B were the least squares problem,
!&gt;         where diag(S) is a diagonal matrix of singular values, the
!&gt;         solution would be X(i) = B(i) / S(i) if S(i) is greater than
!&gt;         RCOND*max(S), and X(i) = 0 if S(i) is less than or equal to
!&gt;         RCOND*max(S).
!&gt; </pre>
<p><i>RANK</i></p>

<pre>!&gt;          RANK is INTEGER
!&gt;         The number of singular values of A greater than RCOND times
!&gt;         the largest singular value.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N * NRHS)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension at least
!&gt;         (9*N + 2*N*SMLSIZ + 8*N*NLVL + 3*SMLSIZ*NRHS +
!&gt;         MAX( (SMLSIZ+1)**2, N*(1+NRHS) + 2*NRHS ),
!&gt;         where
!&gt;         NLVL = MAX( 0, INT( LOG_2( MIN( M,N )/(SMLSIZ+1) ) ) + 1 )
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension at least
!&gt;         (3*N*NLVL + 11*N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;         = 0:  successful exit.
!&gt;         &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt;         &gt; 0:  The algorithm failed to compute a singular value while
!&gt;               working on the submatrix lying in rows and columns
!&gt;               INFO/(N+1) through MOD(INFO,N+1).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Ming Gu and Ren-Cang Li, Computer Science Division, University of California at Berkeley, USA
<br/>
Osni Marques, LBNL/NERSC, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
