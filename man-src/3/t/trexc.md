---
title: "trexc(3)"
name: "trexc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trexc/"
description: "trexc – trexc: reorder Schur form"
---

<p>trexc – trexc: reorder Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrexc (compq, n, t, ldt, q, ldq, ifst, ilst, info) CTREXC subroutine dtrexc (compq, n, t, ldt, q, ldq, ifst, ilst, work, info) DTREXC subroutine strexc (compq, n, t, ldt, q, ldq, ifst, ilst, work, info) STREXC subroutine ztrexc (compq, n, t, ldt, q, ldq, ifst, ilst, info) ZTREXC</p> <h2>Function Documentation</h2> <h3>subroutine ctrexc (character compq, integer n, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldq, * ) q, integer ldq, integer ifst, integer ilst, integer info)</h3>
<p><b>CTREXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTREXC reorders the Schur factorization of a complex matrix
!&gt; A = Q*T*Q**H, so that the diagonal element of T with row index IFST
!&gt; is moved to row ILST.
!&gt;
!&gt; The Schur form T is reordered by a unitary similarity transformation
!&gt; Z**H*T*Z, and optionally the matrix Q of Schur vectors is updated by
!&gt; postmultiplying it with Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V':  update the matrix Q of Schur vectors;
!&gt;          = 'N':  do not update Q.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt;          If N == 0 arguments ILST and IFST may be any value.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          On entry, the upper triangular matrix T.
!&gt;          On exit, the reordered upper triangular matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          unitary transformation matrix Z which reorders T.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1, and if
!&gt;          COMPQ = 'V', LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;
!&gt;          Specify the reordering of the diagonal elements of T:
!&gt;          The element with row index IFST is moved to row ILST by a
!&gt;          sequence of transpositions between adjacent elements.
!&gt;          1 &lt;= IFST &lt;= N; 1 &lt;= ILST &lt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtrexc (character compq, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldq, * ) q, integer ldq, integer ifst, integer ilst, double precision, dimension( * ) work, integer info)</h3>
<p><b>DTREXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTREXC reorders the real Schur factorization of a real matrix
!&gt; A = Q*T*Q**T, so that the diagonal block of T with row index IFST is
!&gt; moved to row ILST.
!&gt;
!&gt; The real Schur form T is reordered by an orthogonal similarity
!&gt; transformation Z**T*T*Z, and optionally the matrix Q of Schur vectors
!&gt; is updated by postmultiplying it with Z.
!&gt;
!&gt; T must be in Schur canonical form (as returned by DHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V':  update the matrix Q of Schur vectors;
!&gt;          = 'N':  do not update Q.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt;          If N == 0 arguments ILST and IFST may be any value.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          Schur canonical form.
!&gt;          On exit, the reordered upper quasi-triangular matrix, again
!&gt;          in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          orthogonal transformation matrix Z which reorders T.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1, and if
!&gt;          COMPQ = 'V', LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;
!&gt;          Specify the reordering of the diagonal blocks of T.
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of transpositions between adjacent blocks.
!&gt;          On exit, if IFST pointed on entry to the second row of a
!&gt;          2-by-2 block, it is changed to point to the first row; ILST
!&gt;          always points to the first row of the block in its final
!&gt;          position (which may differ from its input value by +1 or -1).
!&gt;          1 &lt;= IFST &lt;= N; 1 &lt;= ILST &lt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1:  two adjacent blocks were too close to swap (the problem
!&gt;                is very ill-conditioned); T may have been partially
!&gt;                reordered, and ILST points to the first row of the
!&gt;                current position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strexc (character compq, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldq, * ) q, integer ldq, integer ifst, integer ilst, real, dimension( * ) work, integer info)</h3>
<p><b>STREXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STREXC reorders the real Schur factorization of a real matrix
!&gt; A = Q*T*Q**T, so that the diagonal block of T with row index IFST is
!&gt; moved to row ILST.
!&gt;
!&gt; The real Schur form T is reordered by an orthogonal similarity
!&gt; transformation Z**T*T*Z, and optionally the matrix Q of Schur vectors
!&gt; is updated by postmultiplying it with Z.
!&gt;
!&gt; T must be in Schur canonical form (as returned by SHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V':  update the matrix Q of Schur vectors;
!&gt;          = 'N':  do not update Q.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt;          If N == 0 arguments ILST and IFST may be any value.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          Schur canonical form.
!&gt;          On exit, the reordered upper quasi-triangular matrix, again
!&gt;          in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          orthogonal transformation matrix Z which reorders T.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1, and if
!&gt;          COMPQ = 'V', LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;
!&gt;          Specify the reordering of the diagonal blocks of T.
!&gt;          The block with row index IFST is moved to row ILST, by a
!&gt;          sequence of transpositions between adjacent blocks.
!&gt;          On exit, if IFST pointed on entry to the second row of a
!&gt;          2-by-2 block, it is changed to point to the first row; ILST
!&gt;          always points to the first row of the block in its final
!&gt;          position (which may differ from its input value by +1 or -1).
!&gt;          1 &lt;= IFST &lt;= N; 1 &lt;= ILST &lt;= N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1:  two adjacent blocks were too close to swap (the problem
!&gt;                is very ill-conditioned); T may have been partially
!&gt;                reordered, and ILST points to the first row of the
!&gt;                current position of the block being moved.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztrexc (character compq, integer n, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldq, * ) q, integer ldq, integer ifst, integer ilst, integer info)</h3>
<p><b>ZTREXC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTREXC reorders the Schur factorization of a complex matrix
!&gt; A = Q*T*Q**H, so that the diagonal element of T with row index IFST
!&gt; is moved to row ILST.
!&gt;
!&gt; The Schur form T is reordered by a unitary similarity transformation
!&gt; Z**H*T*Z, and optionally the matrix Q of Schur vectors is updated by
!&gt; postmultiplying it with Z.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>COMPQ</i></p>
<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V':  update the matrix Q of Schur vectors;
!&gt;          = 'N':  do not update Q.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt;          If N == 0 arguments ILST and IFST may be any value.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          On entry, the upper triangular matrix T.
!&gt;          On exit, the reordered upper triangular matrix.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          unitary transformation matrix Z which reorders T.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.  LDQ &gt;= 1, and if
!&gt;          COMPQ = 'V', LDQ &gt;= max(1,N).
!&gt; </pre>
<p><i>IFST</i></p>

<pre>!&gt;          IFST is INTEGER
!&gt; </pre>
<p><i>ILST</i></p>

<pre>!&gt;          ILST is INTEGER
!&gt;
!&gt;          Specify the reordering of the diagonal elements of T:
!&gt;          The element with row index IFST is moved to row ILST by a
!&gt;          sequence of transpositions between adjacent elements.
!&gt;          1 &lt;= IFST &lt;= N; 1 &lt;= ILST &lt;= N.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
