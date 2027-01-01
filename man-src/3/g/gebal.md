---
title: "gebal(3)"
name: "gebal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gebal/"
description: "gebal – gebal: balance matrix"
---

<p>gebal – gebal: balance matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgebal (job, n, a, lda, ilo, ihi, scale, info) CGEBAL subroutine dgebal (job, n, a, lda, ilo, ihi, scale, info) DGEBAL subroutine sgebal (job, n, a, lda, ilo, ihi, scale, info) SGEBAL subroutine zgebal (job, n, a, lda, ilo, ihi, scale, info) ZGEBAL</p> <h2>Function Documentation</h2> <h3>subroutine cgebal (character job, integer n, complex, dimension( lda, * ) a, integer lda, integer ilo, integer ihi, real, dimension( * ) scale, integer info)</h3>
<p><b>CGEBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEBAL balances a general complex matrix A.  This involves, first,
!&gt; permuting A by a similarity transformation to isolate eigenvalues
!&gt; in the first 1 to ILO-1 and last IHI+1 to N elements on the
!&gt; diagonal; and second, applying a diagonal similarity transformation
!&gt; to rows and columns ILO to IHI to make the rows and columns as
!&gt; close in norm as possible.  Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrix, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, SCALE(I) = 1.0
!&gt;                  for i = 1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 if i &gt; j and j = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied to
!&gt;          A.  If P(j) is the index of the row and column interchanged
!&gt;          with row and column j and D(j) is the scaling factor
!&gt;          applied to row and column j, then
!&gt;          SCALE(j) = P(j)    for j = 1,...,ILO-1
!&gt;                   = D(j)    for j = ILO,...,IHI
!&gt;                   = P(j)    for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The permutations consist of row and column interchanges which put
!&gt;  the matrix in the form
!&gt;
!&gt;             ( T1   X   Y  )
!&gt;     P A P = (  0   B   Z  )
!&gt;             (  0   0   T2 )
!&gt;
!&gt;  where T1 and T2 are upper triangular matrices whose eigenvalues lie
!&gt;  along the diagonal.  The column indices ILO and IHI mark the starting
!&gt;  and ending columns of the submatrix B. Balancing consists of applying
!&gt;  a diagonal similarity transformation inv(D) * B * D to make the
!&gt;  1-norms of each row of B and its corresponding column nearly equal.
!&gt;  The output matrix is
!&gt;
!&gt;     ( T1     X*D          Y    )
!&gt;     (  0  inv(D)*B*D  inv(D)*Z ).
!&gt;     (  0      0           T2   )
!&gt;
!&gt;  Information about the permutations P and the diagonal matrix D is
!&gt;  returned in the vector SCALE.
!&gt;
!&gt;  This subroutine is based on the EISPACK routine CBAL.
!&gt;
!&gt;  Modified by Tzu-Yi Chen, Computer Science Division, University of
!&gt;    California at Berkeley, USA
!&gt;
!&gt;  Refactored by Evert Provoost, Department of Computer Science,
!&gt;    KU Leuven, Belgium
!&gt; </pre> <h3>subroutine dgebal (character job, integer n, double precision, dimension( lda, * ) a, integer lda, integer ilo, integer ihi, double precision, dimension( * ) scale, integer info)</h3>
<p><b>DGEBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEBAL balances a general real matrix A.  This involves, first,
!&gt; permuting A by a similarity transformation to isolate eigenvalues
!&gt; in the first 1 to ILO-1 and last IHI+1 to N elements on the
!&gt; diagonal; and second, applying a diagonal similarity transformation
!&gt; to rows and columns ILO to IHI to make the rows and columns as
!&gt; close in norm as possible.  Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrix, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, SCALE(I) = 1.0
!&gt;                  for i = 1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 if i &gt; j and j = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied to
!&gt;          A.  If P(j) is the index of the row and column interchanged
!&gt;          with row and column j and D(j) is the scaling factor
!&gt;          applied to row and column j, then
!&gt;          SCALE(j) = P(j)    for j = 1,...,ILO-1
!&gt;                   = D(j)    for j = ILO,...,IHI
!&gt;                   = P(j)    for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The permutations consist of row and column interchanges which put
!&gt;  the matrix in the form
!&gt;
!&gt;             ( T1   X   Y  )
!&gt;     P A P = (  0   B   Z  )
!&gt;             (  0   0   T2 )
!&gt;
!&gt;  where T1 and T2 are upper triangular matrices whose eigenvalues lie
!&gt;  along the diagonal.  The column indices ILO and IHI mark the starting
!&gt;  and ending columns of the submatrix B. Balancing consists of applying
!&gt;  a diagonal similarity transformation inv(D) * B * D to make the
!&gt;  1-norms of each row of B and its corresponding column nearly equal.
!&gt;  The output matrix is
!&gt;
!&gt;     ( T1     X*D          Y    )
!&gt;     (  0  inv(D)*B*D  inv(D)*Z ).
!&gt;     (  0      0           T2   )
!&gt;
!&gt;  Information about the permutations P and the diagonal matrix D is
!&gt;  returned in the vector SCALE.
!&gt;
!&gt;  This subroutine is based on the EISPACK routine BALANC.
!&gt;
!&gt;  Modified by Tzu-Yi Chen, Computer Science Division, University of
!&gt;    California at Berkeley, USA
!&gt;
!&gt;  Refactored by Evert Provoost, Department of Computer Science,
!&gt;    KU Leuven, Belgium
!&gt; </pre> <h3>subroutine sgebal (character job, integer n, real, dimension( lda, * ) a, integer lda, integer ilo, integer ihi, real, dimension( * ) scale, integer info)</h3>
<p><b>SGEBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEBAL balances a general real matrix A.  This involves, first,
!&gt; permuting A by a similarity transformation to isolate eigenvalues
!&gt; in the first 1 to ILO-1 and last IHI+1 to N elements on the
!&gt; diagonal; and second, applying a diagonal similarity transformation
!&gt; to rows and columns ILO to IHI to make the rows and columns as
!&gt; close in norm as possible.  Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrix, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, SCALE(I) = 1.0
!&gt;                  for i = 1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 if i &gt; j and j = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied to
!&gt;          A.  If P(j) is the index of the row and column interchanged
!&gt;          with row and column j and D(j) is the scaling factor
!&gt;          applied to row and column j, then
!&gt;          SCALE(j) = P(j)    for j = 1,...,ILO-1
!&gt;                   = D(j)    for j = ILO,...,IHI
!&gt;                   = P(j)    for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The permutations consist of row and column interchanges which put
!&gt;  the matrix in the form
!&gt;
!&gt;             ( T1   X   Y  )
!&gt;     P A P = (  0   B   Z  )
!&gt;             (  0   0   T2 )
!&gt;
!&gt;  where T1 and T2 are upper triangular matrices whose eigenvalues lie
!&gt;  along the diagonal.  The column indices ILO and IHI mark the starting
!&gt;  and ending columns of the submatrix B. Balancing consists of applying
!&gt;  a diagonal similarity transformation inv(D) * B * D to make the
!&gt;  1-norms of each row of B and its corresponding column nearly equal.
!&gt;  The output matrix is
!&gt;
!&gt;     ( T1     X*D          Y    )
!&gt;     (  0  inv(D)*B*D  inv(D)*Z ).
!&gt;     (  0      0           T2   )
!&gt;
!&gt;  Information about the permutations P and the diagonal matrix D is
!&gt;  returned in the vector SCALE.
!&gt;
!&gt;  This subroutine is based on the EISPACK routine BALANC.
!&gt;
!&gt;  Modified by Tzu-Yi Chen, Computer Science Division, University of
!&gt;    California at Berkeley, USA
!&gt;
!&gt;  Refactored by Evert Provoost, Department of Computer Science,
!&gt;    KU Leuven, Belgium
!&gt; </pre> <h3>subroutine zgebal (character job, integer n, complex*16, dimension( lda, * ) a, integer lda, integer ilo, integer ihi, double precision, dimension( * ) scale, integer info)</h3>
<p><b>ZGEBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEBAL balances a general complex matrix A.  This involves, first,
!&gt; permuting A by a similarity transformation to isolate eigenvalues
!&gt; in the first 1 to ILO-1 and last IHI+1 to N elements on the
!&gt; diagonal; and second, applying a diagonal similarity transformation
!&gt; to rows and columns ILO to IHI to make the rows and columns as
!&gt; close in norm as possible.  Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrix, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, SCALE(I) = 1.0
!&gt;                  for i = 1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 if i &gt; j and j = 1,...,ILO-1 or I = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied to
!&gt;          A.  If P(j) is the index of the row and column interchanged
!&gt;          with row and column j and D(j) is the scaling factor
!&gt;          applied to row and column j, then
!&gt;          SCALE(j) = P(j)    for j = 1,...,ILO-1
!&gt;                   = D(j)    for j = ILO,...,IHI
!&gt;                   = P(j)    for j = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The permutations consist of row and column interchanges which put
!&gt;  the matrix in the form
!&gt;
!&gt;             ( T1   X   Y  )
!&gt;     P A P = (  0   B   Z  )
!&gt;             (  0   0   T2 )
!&gt;
!&gt;  where T1 and T2 are upper triangular matrices whose eigenvalues lie
!&gt;  along the diagonal.  The column indices ILO and IHI mark the starting
!&gt;  and ending columns of the submatrix B. Balancing consists of applying
!&gt;  a diagonal similarity transformation inv(D) * B * D to make the
!&gt;  1-norms of each row of B and its corresponding column nearly equal.
!&gt;  The output matrix is
!&gt;
!&gt;     ( T1     X*D          Y    )
!&gt;     (  0  inv(D)*B*D  inv(D)*Z ).
!&gt;     (  0      0           T2   )
!&gt;
!&gt;  Information about the permutations P and the diagonal matrix D is
!&gt;  returned in the vector SCALE.
!&gt;
!&gt;  This subroutine is based on the EISPACK routine CBAL.
!&gt;
!&gt;  Modified by Tzu-Yi Chen, Computer Science Division, University of
!&gt;    California at Berkeley, USA
!&gt;
!&gt;  Refactored by Evert Provoost, Department of Computer Science,
!&gt;    KU Leuven, Belgium
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
