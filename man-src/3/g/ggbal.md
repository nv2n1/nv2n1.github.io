---
title: "ggbal(3)"
name: "ggbal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggbal/"
description: "ggbal – ggbal: balance matrix"
---

<p>ggbal – ggbal: balance matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggbal (job, n, a, lda, b, ldb, ilo, ihi, lscale, rscale, work, info) CGGBAL subroutine dggbal (job, n, a, lda, b, ldb, ilo, ihi, lscale, rscale, work, info) DGGBAL subroutine sggbal (job, n, a, lda, b, ldb, ilo, ihi, lscale, rscale, work, info) SGGBAL subroutine zggbal (job, n, a, lda, b, ldb, ilo, ihi, lscale, rscale, work, info) ZGGBAL</p> <h2>Function Documentation</h2> <h3>subroutine cggbal (character job, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, real, dimension( * ) work, integer info)</h3>
<p><b>CGGBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGBAL balances a pair of general complex matrices (A,B).  This
!&gt; involves, first, permuting A and B by similarity transformations to
!&gt; isolate eigenvalues in the first 1 to ILO$-$1 and last IHI+1 to N
!&gt; elements on the diagonal; and second, applying a diagonal similarity
!&gt; transformation to rows and columns ILO to IHI to make the rows
!&gt; and columns as close in norm as possible. Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrices, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors in the
!&gt; generalized eigenvalue problem A*x = lambda*B*x.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A and B:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, LSCALE(I) = 1.0
!&gt;                  and RSCALE(I) = 1.0 for i=1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit, A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On entry, the input matrix B.
!&gt;          On exit, B is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If P(j) is the index of the
!&gt;          row interchanged with row j, and D(j) is the scaling factor
!&gt;          applied to row j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If P(j) is the index of the
!&gt;          column interchanged with column j, and D(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (lwork)
!&gt;          lwork must be at least max(1,6*N) when JOB = 'S' or 'B', and
!&gt;          at least 1 when JOB = 'N' or 'P'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. WARD, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine dggbal (character job, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, double precision, dimension( * ) work, integer info)</h3>
<p><b>DGGBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGBAL balances a pair of general real matrices (A,B).  This
!&gt; involves, first, permuting A and B by similarity transformations to
!&gt; isolate eigenvalues in the first 1 to ILO$-$1 and last IHI+1 to N
!&gt; elements on the diagonal; and second, applying a diagonal similarity
!&gt; transformation to rows and columns ILO to IHI to make the rows
!&gt; and columns as close in norm as possible. Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrices, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors in the
!&gt; generalized eigenvalue problem A*x = lambda*B*x.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A and B:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, LSCALE(I) = 1.0
!&gt;                  and RSCALE(I) = 1.0 for i = 1,...,N.
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On entry, the input matrix B.
!&gt;          On exit,  B is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If P(j) is the index of the
!&gt;          row interchanged with row j, and D(j)
!&gt;          is the scaling factor applied to row j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If P(j) is the index of the
!&gt;          column interchanged with column j, and D(j)
!&gt;          is the scaling factor applied to column j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (lwork)
!&gt;          lwork must be at least max(1,6*N) when JOB = 'S' or 'B', and
!&gt;          at least 1 when JOB = 'N' or 'P'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. WARD, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine sggbal (character job, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, real, dimension( * ) work, integer info)</h3>
<p><b>SGGBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGBAL balances a pair of general real matrices (A,B).  This
!&gt; involves, first, permuting A and B by similarity transformations to
!&gt; isolate eigenvalues in the first 1 to ILO$-$1 and last IHI+1 to N
!&gt; elements on the diagonal; and second, applying a diagonal similarity
!&gt; transformation to rows and columns ILO to IHI to make the rows
!&gt; and columns as close in norm as possible. Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrices, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors in the
!&gt; generalized eigenvalue problem A*x = lambda*B*x.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A and B:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, LSCALE(I) = 1.0
!&gt;                  and RSCALE(I) = 1.0 for i = 1,...,N.
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit,  A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On entry, the input matrix B.
!&gt;          On exit,  B is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If P(j) is the index of the
!&gt;          row interchanged with row j, and D(j)
!&gt;          is the scaling factor applied to row j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If P(j) is the index of the
!&gt;          column interchanged with column j, and D(j)
!&gt;          is the scaling factor applied to column j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (lwork)
!&gt;          lwork must be at least max(1,6*N) when JOB = 'S' or 'B', and
!&gt;          at least 1 when JOB = 'N' or 'P'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. WARD, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine zggbal (character job, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, double precision, dimension( * ) work, integer info)</h3>
<p><b>ZGGBAL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGBAL balances a pair of general complex matrices (A,B).  This
!&gt; involves, first, permuting A and B by similarity transformations to
!&gt; isolate eigenvalues in the first 1 to ILO$-$1 and last IHI+1 to N
!&gt; elements on the diagonal; and second, applying a diagonal similarity
!&gt; transformation to rows and columns ILO to IHI to make the rows
!&gt; and columns as close in norm as possible. Both steps are optional.
!&gt;
!&gt; Balancing may reduce the 1-norm of the matrices, and improve the
!&gt; accuracy of the computed eigenvalues and/or eigenvectors in the
!&gt; generalized eigenvalue problem A*x = lambda*B*x.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the operations to be performed on A and B:
!&gt;          = 'N':  none:  simply set ILO = 1, IHI = N, LSCALE(I) = 1.0
!&gt;                  and RSCALE(I) = 1.0 for i=1,...,N;
!&gt;          = 'P':  permute only;
!&gt;          = 'S':  scale only;
!&gt;          = 'B':  both permute and scale.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the input matrix A.
!&gt;          On exit, A is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On entry, the input matrix B.
!&gt;          On exit, B is overwritten by the balanced matrix.
!&gt;          If JOB = 'N', B is not referenced.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          ILO and IHI are set to integers such that on exit
!&gt;          A(i,j) = 0 and B(i,j) = 0 if i &gt; j and
!&gt;          j = 1,...,ILO-1 or i = IHI+1,...,N.
!&gt;          If JOB = 'N' or 'S', ILO = 1 and IHI = N.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the left side of A and B.  If P(j) is the index of the
!&gt;          row interchanged with row j, and D(j) is the scaling factor
!&gt;          applied to row j, then
!&gt;            LSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and scaling factors applied
!&gt;          to the right side of A and B.  If P(j) is the index of the
!&gt;          column interchanged with column j, and D(j) is the scaling
!&gt;          factor applied to column j, then
!&gt;            RSCALE(j) = P(j)    for J = 1,...,ILO-1
!&gt;                      = D(j)    for J = ILO,...,IHI
!&gt;                      = P(j)    for J = IHI+1,...,N.
!&gt;          The order in which the interchanges are made is N to IHI+1,
!&gt;          then 1 to ILO-1.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (lwork)
!&gt;          lwork must be at least max(1,6*N) when JOB = 'S' or 'B', and
!&gt;          at least 1 when JOB = 'N' or 'P'.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. WARD, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
